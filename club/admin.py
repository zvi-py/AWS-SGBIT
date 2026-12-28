"""Administrator API. Each route names the permission it needs, and it is checked on the server."""
import secrets, sqlite3

from flask import Blueprint, g, jsonify, request

from .db import now, one, rows, scalar, tx
from .points import after_change, cached_board, clear_cache, credit, credit_referral, notify, notify_all, record_attendance, send_email
from .public import EVENT_COLS, ist_now
from .security import (ApiError, admin_required, audit, check_password, end_all_sessions, hash_password, limit, new_totp_secret, permissions_of, start_session, totp_match, totp_uri)
from .seed import CATEGORIES, OPERATIONAL, SETTINGS, SUPER_ONLY
from .util import (DEPARTMENTS, YEARS, base_url, body, boolean, choice, day, email, integer, link, moment, new_card, paged, qr_png, remove_upload, save_image, settings, text)

bp = Blueprint("admin", __name__, url_prefix="/api/admin")
EVENT_TYPES = ["Club Event", "Technical Workshop", "Community Session", "AWS SGAT Volunteering", "Club Campaign"]
REWARD_TYPES = ["AWS merchandise and swag", "Club appreciation", "Digital certificates", "Recognition posts", "Volunteering recognition", "Leadership opportunities",
                "Achievement badges", "Top contributor awards", "Special campaign awards"]


def like(q):
    return "%" + q.replace("\\", "\\\\").replace("%", "\\%").replace("_", "\\_") + "%"


# --- Sign-in and MFA ---------------------------------------------------------
@bp.post("/login")
def login():
    d = body()
    addr = email(d)
    limit("admin-login", 12, 300)
    limit("admin-account", 6, 900, addr)
    a = one(g.db, "SELECT * FROM admins WHERE email=? AND is_active=1", addr)
    if not check_password(str(d.get("password") or ""), a and a["password_hash"]):
        raise ApiError("Email or password is incorrect.", 401)
    if a["totp_enabled"]:
        if not d.get("code"):
            raise ApiError("Enter the 6-digit code from your authenticator app.", 401, code="mfa")
        step = totp_match(a["totp_secret"], d["code"], a["totp_last_step"])
        if not step or not g.db.execute("UPDATE admins SET totp_last_step=? WHERE id=? AND totp_last_step<?", (step, a["id"], step)).rowcount:
            raise ApiError("That code is not valid. Wait for the next one and try again.", 401, code="mfa")
    g.admin = a
    audit("Signed in")
    return start_session(g.db, jsonify(ok=True), "admin", a["id"])


@bp.get("/me")
def me():
    if not g.admin:
        raise ApiError("Administrator sign-in required.", 401)
    a = g.admin
    p = a["permissions"]
    c = g.db
    badge = {}
    if "applications.review" in p:
        badge["applications"] = scalar(c, "SELECT COUNT(*) FROM applications WHERE status='Pending'")
    if "submissions.review" in p:
        badge["submissions"] = scalar(c, "SELECT COUNT(*) FROM submissions WHERE status='Pending Review'")
    if "claims.assist" in p:
        badge["claims"] = scalar(c, "SELECT COUNT(*) FROM reward_claims WHERE status='Pending'")
    if "messages.view" in p:
        badge["messages"] = scalar(c, "SELECT COUNT(*) FROM contact_messages WHERE handled=0")
    return jsonify(id=a["id"], name=a["name"], email=a["email"], role=a["role"], permissions=sorted(p), mfa=bool(a["totp_enabled"]), must_change_password=bool(a["must_change_password"]), badges=badge,
                   options=dict(categories=CATEGORIES, event_types=EVENT_TYPES, reward_types=REWARD_TYPES, years=YEARS, departments=DEPARTMENTS))


@bp.post("/mfa/start")
@admin_required()
def mfa_start():
    if g.admin["totp_enabled"]:
        raise ApiError("Two-step sign-in is already on.", 409)
    s = new_totp_secret()
    g.db.execute("UPDATE admins SET totp_secret=? WHERE id=?", (s, g.admin["id"]))
    return jsonify(secret=s)


@bp.get("/mfa/qr.png")
@admin_required()
def mfa_qr():
    if g.admin["totp_enabled"] or not g.admin["totp_secret"]:
        raise ApiError("Not found.", 404)
    r = qr_png(totp_uri(g.admin["totp_secret"], g.admin["email"]))
    r.headers["Cache-Control"] = "no-store"
    return r


@bp.post("/mfa/confirm")
@admin_required()
def mfa_confirm():
    limit("mfa", 8, 600, g.admin["id"])
    step = g.admin["totp_secret"] and totp_match(g.admin["totp_secret"], body().get("code"))
    if not step:
        raise ApiError("That code is not valid.")
    g.db.execute("UPDATE admins SET totp_enabled=1,totp_last_step=? WHERE id=?", (step, g.admin["id"]))
    audit("Turned on two-step sign-in")
    return jsonify(message="Two-step sign-in is on.")


# --- Applications ------------------------------------------------------------
@bp.get("/applications")
@admin_required("applications.review")
def applications():
    st, q = request.args.get("status", ""), request.args.get("q", "").strip()
    w, a = "1=1", []
    if st:
        w += " AND p.status=?"; a.append(st)
    if q:
        w += " AND (m.full_name LIKE ? ESCAPE '\\' OR m.email LIKE ? ESCAPE '\\' OR i.alias LIKE ? ESCAPE '\\' OR p.reference=?)"; a += [like(q)] * 3 + [q.upper()]
    return jsonify(paged(g.db, """p.id,p.reference,p.flow,p.status,p.applicant_message,p.created_at,m.full_name,m.email,m.department,m.academic_year,m.usn,m.phone,m.photo_id,i.alias,i.email aws_email,i.verified_at,
        (SELECT full_name FROM members r WHERE r.id=m.referred_by) referrer""", f"applications p JOIN members m ON m.id=p.member_id JOIN aws_identities i ON i.member_id=m.id WHERE {w}", a,
        "CASE p.status WHEN 'Pending' THEN 0 WHEN 'More Information Required' THEN 1 ELSE 2 END, p.created_at", 15))


@bp.get("/applications/<int:pid>/history")
@admin_required("applications.review")
def application_history(pid):
    return jsonify(items=rows(g.db, "SELECT action,message,internal_note,actor,created_at FROM application_events WHERE application_id=? ORDER BY id DESC", pid))


@bp.post("/applications/<int:pid>/note")
@admin_required("applications.review")
def application_note(pid):
    note = text(body(), "note", "Note", max=1000, multiline=True)
    if not one(g.db, "SELECT 1 FROM applications WHERE id=?", pid):
        raise ApiError("Application not found.", 404)
    g.db.execute("INSERT INTO application_events(application_id,action,internal_note,actor,created_at) VALUES(?,'Note added',?,?,?)", (pid, note, g.admin["name"], now()))
    return jsonify(message="Note saved. Only administrators can see it.")


@bp.post("/applications/<int:pid>/review")
@admin_required("applications.review")
def review_application(pid):
    d = body()
    st = choice(d, "status", ("Approved", "Rejected", "More Information Required"), "decision")
    msg, note = text(d, "message", "Message", st != "Approved", 1000, True), text(d, "note", "Internal note", False, 1000, True)
    if st == "Approved" and not boolean(d, "identity_checked"):
        raise ApiError("Confirm that you checked the AWS Builder identity.")
    with tx(g.db) as c:
        p = one(c, "SELECT p.*, m.email FROM applications p JOIN members m ON m.id=p.member_id WHERE p.id=?", pid)
        if not p:
            raise ApiError("Application not found.", 404)
        if p["status"] == "Approved" or p["status"] == st:
            raise ApiError(f"This application is already {p['status'].lower()}.", 409)
        mid, t = p["member_id"], now()
        c.execute("UPDATE applications SET status=?,applicant_message=?,updated_at=? WHERE id=?", (st, msg, t, pid))
        c.execute("INSERT INTO application_events(application_id,action,message,internal_note,actor,created_at) VALUES(?,?,?,?,?,?)", (pid, st, msg, note, g.admin["name"], t))
        if st == "Approved":
            c.execute("UPDATE members SET state='active',approved_at=? WHERE id=?", (t, mid))
            c.execute("UPDATE aws_identities SET verified_by=?,verified_at=? WHERE member_id=?", (g.admin["id"], t, mid))
            new_card(c, mid)
            c.execute("UPDATE referrals SET status='Pending' WHERE referred_id=? AND status='Rejected'", (mid,))
            credit_referral(c, mid, g.admin["name"])
            notify(c, mid, "Welcome to the club!", "Your membership is approved and your digital membership card is ready.", "/card")
        else:
            if st == "Rejected":
                c.execute("UPDATE referrals SET status='Rejected' WHERE referred_id=? AND status='Pending'", (mid,))
            notify(c, mid, "Application update" if st == "Rejected" else "More information needed", msg, "/status")
        audit(f"Application: {st}", p["email"], note)
        clear_cache()
    return jsonify(message=f"Application marked {st.lower()}.")


# --- Members and cards -------------------------------------------------------
@bp.get("/members")
@admin_required("members.manage")
def members():
    q = request.args.get("q", "").strip()
    w, a = "m.state<>'applicant'", []
    if q:
        w += " AND (m.full_name LIKE ? ESCAPE '\\' OR m.email LIKE ? ESCAPE '\\' OR k.membership_id=?)"; a = [like(q), like(q), q.upper()]
    return jsonify(paged(g.db, "m.id,m.full_name,m.email,m.department,m.academic_year,m.state,m.photo_id,m.approved_at,k.membership_id,k.status card_status,(SELECT COALESCE(SUM(points),0) FROM points_transactions WHERE member_id=m.id) points",
                         f"members m LEFT JOIN membership_cards k ON k.member_id=m.id WHERE {w}", a, "m.full_name", 20))


@bp.post("/members/<int:mid>/state")
@admin_required("members.manage")
def member_state(mid):
    st = choice(body(), "state", ("active", "suspended"))
    with tx(g.db) as c:
        if not c.execute("UPDATE members SET state=? WHERE id=? AND state<>'applicant'", (st, mid)).rowcount:
            raise ApiError("Member not found.", 404)
        if st == "suspended":
            end_all_sessions(c, "member", mid)
        audit(f"Member {st}", scalar(c, "SELECT email FROM members WHERE id=?", mid))
        clear_cache()
    return jsonify(message=f"Member is now {st}.")


@bp.post("/members/<int:mid>/password")
@admin_required("members.manage")
def member_password(mid):
    m = one(g.db, "SELECT email FROM members WHERE id=?", mid)
    if not m:
        raise ApiError("Member not found.", 404)
    pw = secrets.token_urlsafe(12)
    with tx(g.db) as c:
        c.execute("UPDATE members SET password_hash=? WHERE id=?", (hash_password(pw), mid))
        end_all_sessions(c, "member", mid)
        audit("Member password reset", m["email"])
    return jsonify(message="Temporary password created.", password=pw)


@bp.post("/members/<int:mid>/adjust")
@admin_required("members.manage")
def adjust(mid):
    d = body()
    pts, why, cat = integer(d, "points", "Points", -10000, 10000), text(d, "reason", max=200), choice(d, "category", CATEGORIES)
    if not pts:
        raise ApiError("Enter a number other than zero.")
    with tx(g.db) as c:
        if not one(c, "SELECT 1 FROM members WHERE id=? AND state='active'", mid):
            raise ApiError("Member not found.", 404)
        audit("Points adjusted", scalar(c, "SELECT email FROM members WHERE id=?", mid), f"{pts:+} {cat}: {why}")
        credit(c, mid, cat, pts, why, "adjustment", scalar(c, "SELECT last_insert_rowid()"), g.admin["name"])
        after_change(c, mid)
    return jsonify(message=f"{pts:+} points recorded.")


@bp.post("/members/<int:mid>/card")
@admin_required("cards.manage")
def card(mid):
    act = choice(body(), "action", ("revoke", "restore", "reissue"))
    with tx(g.db) as c:
        if act == "reissue":  # a new token makes every older QR code stop working
            n = c.execute("UPDATE membership_cards SET token=?,status='Active',reissued_at=? WHERE member_id=?", (secrets.token_urlsafe(18), now(), mid)).rowcount
        else:
            n = c.execute("UPDATE membership_cards SET status=? WHERE member_id=?", ("Revoked" if act == "revoke" else "Active", mid)).rowcount
        if not n:
            raise ApiError("Card not found.", 404)
        audit(f"Card {act}", scalar(c, "SELECT email FROM members WHERE id=?", mid))
    return jsonify(message="Card updated.")


# --- Submissions -------------------------------------------------------------
@bp.get("/submissions")
@admin_required("submissions.review")
def submissions():
    st, cat = request.args.get("status", ""), request.args.get("category", "")
    w, a = "1=1", []
    if st:
        w += " AND s.status=?"; a.append(st)
    if cat:
        w += " AND a.category=?"; a.append(cat)
    return jsonify(paged(g.db, """s.*,m.full_name,k.membership_id,a.title,a.category,a.points default_points,a.variable_points,a.approval_rules,p.title campaign,t.name template,
        (SELECT COUNT(*) FROM uploads u JOIN uploads v ON v.sha256=u.sha256 AND v.id<>u.id AND v.kind='evidence' WHERE u.id=s.evidence_id) duplicates""",
        f"""submissions s JOIN members m ON m.id=s.member_id JOIN activities a ON a.id=s.activity_id LEFT JOIN membership_cards k ON k.member_id=m.id
        LEFT JOIN campaigns p ON p.id=s.campaign_id LEFT JOIN studio_templates t ON t.key=s.template_key WHERE {w}""", a, "CASE s.status WHEN 'Pending Review' THEN 0 ELSE 1 END,s.id", 15))


@bp.post("/submissions/<int:sid>/review")
@admin_required("submissions.review")
def review_submission(sid):
    d = body()
    st = choice(d, "status", ("Approved", "Rejected", "Resubmission Required"), "decision")
    fb = text(d, "feedback", "Feedback", st != "Approved", 1000, True)
    with tx(g.db) as c:
        s = one(c, "SELECT s.*,a.title,a.category,a.points base,a.variable_points,m.email FROM submissions s JOIN activities a ON a.id=s.activity_id JOIN members m ON m.id=s.member_id WHERE s.id=?", sid)
        if not s:
            raise ApiError("Submission not found.", 404)
        if s["status"] != "Pending Review":
            raise ApiError("This submission has already been reviewed.", 409)
        pts = 0
        if st == "Approved":  # only variable activities let the reviewer choose the amount
            pts = integer(d, "points", "Points", 0, 1000) if s["variable_points"] else s["base"]
        c.execute("UPDATE submissions SET status=?,points=?,feedback=?,reviewed_by=?,reviewed_at=? WHERE id=?", (st, pts, fb, g.admin["name"], now(), sid))
        if st == "Approved":
            notify(c, s["member_id"], "Submission approved", f"{s['title']} was approved.", "/dashboard")
            credit(c, s["member_id"], s["category"], pts, s["title"], "submission", sid, g.admin["name"])
            after_change(c, s["member_id"])
        else:
            notify(c, s["member_id"], "Submission not approved" if st == "Rejected" else "Please resubmit your proof", f"{s['title']}: {fb}", "/earn")
        audit(f"Submission: {st}", s["email"], f"{s['title']} ({pts} points)")
    return jsonify(message=f"Submission {st.lower()}." + (f" {pts} points added." if pts else ""))


# --- Simple managed records --------------------------------------------------
def save(table, d, rid, extra=None):
    """Insert or update from already validated values. Column names come only from this file."""
    if rid:
        n = g.db.execute(f"UPDATE {table} SET {','.join(k + '=?' for k in d)} WHERE id=?", (*d.values(), rid)).rowcount
        if not n:
            raise ApiError("Record not found.", 404)
        return rid
    d = {**d, **(extra or {})}
    return g.db.execute(f"INSERT INTO {table}({','.join(d)}) VALUES({','.join('?' * len(d))})", tuple(d.values())).lastrowid


def years(d):
    return ",".join(y for y in YEARS if y in (d.get("eligible_years") or "").split(","))


def rid(d):
    return integer(d, "id", "Record", 1, 10**12, 0) or None


def dates(d):
    a, b = day(d, "starts_on", "Start date"), day(d, "ends_on", "End date")
    if a and b and b < a:
        raise ApiError("The end date must be after the start date.")
    return a, b


@bp.get("/activities")
@admin_required("activities.manage")
def activities():
    return jsonify(items=rows(g.db, "SELECT a.*,(SELECT COUNT(*) FROM submissions s WHERE s.activity_id=a.id) used FROM activities a WHERE is_deleted=0 ORDER BY id"))


@bp.post("/activities")
@admin_required("activities.manage")
def save_activity():
    d = body()
    a, b = dates(d)
    v = dict(title=text(d, "title", max=140), category=choice(d, "category", CATEGORIES), description=text(d, "description", required=False, max=1000, multiline=True),
             instructions=text(d, "instructions", max=2000, multiline=True), points=integer(d, "points", "Points"), variable_points=boolean(d, "variable_points"),
             proof_requirement=text(d, "proof_requirement", "Proof requirement", max=300), approval_rules=text(d, "approval_rules", "Approval rules", False, 1000, True),
             starts_on=a, ends_on=b, max_submissions=integer(d, "max_submissions", "Submission limit", 1, 999, 1), min_points=integer(d, "min_points", "Minimum points", default=0),
             eligible_years=years(d), is_active=boolean(d, "is_active", 1))
    with tx(g.db):
        save("activities", v, rid(d), {"created_at": now()})
        audit("Activity saved", v["title"], f"{v['points']} points")
        clear_cache()
    return jsonify(message="Activity saved. Members see it now.")


@bp.delete("/activities/<int:aid>")
@admin_required("activities.manage")
def delete_activity(aid):
    with tx(g.db) as c:  # kept in the database so past submissions stay readable
        a = one(c, "SELECT title,verification FROM activities WHERE id=? AND is_deleted=0", aid)
        if not a:
            raise ApiError("Activity not found.", 404)
        if a["verification"] != "proof":
            raise ApiError("This activity runs automatically. Turn it off instead of deleting it.", 409)
        c.execute("UPDATE activities SET is_deleted=1,is_active=0 WHERE id=?", (aid,))
        audit("Activity deleted", a["title"])
    return jsonify(message="Activity deleted.")


@bp.get("/events")
@admin_required("events.manage")
def events():
    return jsonify(paged(g.db, EVENT_COLS + ",e.meeting_link,(SELECT COUNT(*) FROM attendance a WHERE a.event_id=e.id) attended", "events e", (), "e.starts_at DESC", 15))


@bp.post("/events")
@admin_required("events.manage")
def save_event():
    d = request.form
    v = dict(title=text(d, "title", max=140), type=choice(d, "type", EVENT_TYPES), description=text(d, "description", max=3000, multiline=True), starts_at=moment(d, "starts_at", "Start"),
             ends_at=moment(d, "ends_at", "End"), venue=text(d, "venue", max=200), meeting_link=link(d, "meeting_link", "Meeting link"),
             registration_info=text(d, "registration_info", "Registration details", False, 1000, True), capacity=integer(d, "capacity", "Capacity", 1, 100000, 0) or None,
             points=integer(d, "points", "Points", 0, 1000, 50), status=choice(d, "status", ("Draft", "Published", "Cancelled")))
    if v["ends_at"] <= v["starts_at"]:
        raise ApiError("The event must end after it starts.")
    eid = rid(d)
    # Only the Super Admin sets point values that differ from the configured defaults.
    if g.admin["role"] != "super_admin":
        key = {"Technical Workshop": "workshop", "Community Session": "session", "AWS SGAT Volunteering": "sgat"}.get(v["type"], "event")
        v["points"] = scalar(g.db, "SELECT points FROM events WHERE id=?", eid) if eid else scalar(g.db, "SELECT points FROM activities WHERE key=?", key)
    if request.files.get("cover"):
        v["cover_id"] = save_image(request.files["cover"], "cover", admin_id=g.admin["id"])[0]
    with tx(g.db) as c:
        old = one(c, "SELECT status,points FROM events WHERE id=?", eid) if eid else None
        if old and old["points"] != v["points"] and one(c, "SELECT 1 FROM attendance WHERE event_id=?", eid):
            raise ApiError("Points cannot change after people have checked in.", 409)
        eid = save("events", v, eid, {"checkin_token": secrets.token_urlsafe(18), "created_at": now()})
        if v["status"] == "Published" and (not old or old["status"] == "Draft") and v["ends_at"] >= ist_now():
            notify_all(c, "New event", f"{v['title']} on {v['starts_at'][:10]}. Register now.", "/events")
        if v["status"] == "Cancelled" and old and old["status"] == "Published":
            for r in rows(c, "SELECT member_id FROM event_registrations WHERE event_id=?", eid):
                notify(c, r["member_id"], "Event cancelled", f"{v['title']} has been cancelled.", "/events")
        audit("Event saved", v["title"], v["status"])
        clear_cache()
    return jsonify(message="Event saved.", id=eid)


@bp.get("/events/<int:eid>/people")
@admin_required("events.manage")
def event_people(eid):
    return jsonify(items=rows(g.db, """SELECT m.id,m.full_name,m.department,a.method,a.created_at attended_at FROM event_registrations r JOIN members m ON m.id=r.member_id
        LEFT JOIN attendance a ON a.event_id=r.event_id AND a.member_id=m.id WHERE r.event_id=? ORDER BY m.full_name""", eid))


@bp.post("/events/<int:eid>/checkin")
@admin_required("events.manage")
def toggle_checkin(eid):
    o = boolean(body(), "open")
    with tx(g.db) as c:
        # Opening gives a fresh code each time, so an old photo of the QR code is useless.
        if not c.execute("UPDATE events SET checkin_open=?,checkin_token=? WHERE id=? AND status='Published'", (o, secrets.token_urlsafe(18), eid)).rowcount:
            raise ApiError("Publish the event first.", 409)
        audit("Check-in " + ("opened" if o else "closed"), eid)
    return jsonify(message="Check-in is " + ("open. Show the QR code at the venue." if o else "closed."))


@bp.get("/events/<int:eid>/qr.png")
@admin_required("events.manage")
def event_qr(eid):
    t = scalar(g.db, "SELECT checkin_token FROM events WHERE id=? AND checkin_open=1", eid)
    if not t:
        raise ApiError("Open check-in first.", 409)
    r = qr_png(f"{base_url()}/checkin?code={t}")
    r.headers["Cache-Control"] = "no-store"
    return r


@bp.post("/events/<int:eid>/attendance")
@admin_required("events.manage")
def confirm_attendance(eid):
    mid = integer(body(), "member_id", "Member", 1, 10**12)
    with tx(g.db) as c:
        e = one(c, "SELECT * FROM events WHERE id=? AND status='Published'", eid)
        if not e or not one(c, "SELECT 1 FROM event_registrations WHERE event_id=? AND member_id=?", eid, mid):
            raise ApiError("This member is not registered for the event.", 409)
        if e["starts_at"][:10] > ist_now()[:10]:
            raise ApiError("Attendance can be confirmed from the day of the event.", 409)
        if not record_attendance(c, e, mid, "admin", g.admin["name"]):
            raise ApiError("Attendance is already confirmed.", 409)
        audit("Attendance confirmed", scalar(c, "SELECT email FROM members WHERE id=?", mid), e["title"])
    return jsonify(message="Attendance confirmed.")


@bp.get("/rewards")
@admin_required("claims.assist")
def rewards():
    return jsonify(items=rows(g.db, "SELECT * FROM rewards ORDER BY is_active DESC,points_required"))


@bp.post("/rewards")
@admin_required("rewards.manage")
def save_reward():
    d = body()
    v = dict(title=text(d, "title", max=140), category=choice(d, "category", REWARD_TYPES), description=text(d, "description", max=1000, multiline=True), points_required=integer(d, "points_required", "Points needed", hi=1000000),
             eligible_years=years(d), quantity=integer(d, "quantity", "Quantity", hi=100000), is_active=boolean(d, "is_active", 1))
    with tx(g.db) as c:
        i = rid(d)
        was = scalar(c, "SELECT is_active FROM rewards WHERE id=?", i) if i else 0
        save("rewards", v, i, {"created_at": now()})
        if v["is_active"] and not was:
            notify_all(c, "New reward", f"{v['title']} is available from {v['points_required']} points, subject to approval.", "/rewards")
        audit("Reward saved", v["title"])
    return jsonify(message="Reward saved.")


@bp.get("/claims")
@admin_required("claims.assist")
def claims():
    return jsonify(paged(g.db, "x.*,m.full_name,k.membership_id,w.title", "reward_claims x JOIN members m ON m.id=x.member_id JOIN rewards w ON w.id=x.reward_id LEFT JOIN membership_cards k ON k.member_id=m.id",
                         (), "CASE x.status WHEN 'Pending' THEN 0 WHEN 'Approved' THEN 1 ELSE 2 END,x.id", 15))


@bp.post("/claims/<int:cid>/review")
@admin_required("claims.assist")
def review_claim(cid):
    d = body()
    st = choice(d, "status", ("Approved", "Distributed", "Rejected"), "decision")
    if st != "Distributed" and "rewards.manage" not in g.admin["permissions"]:
        raise ApiError("The Super Admin approves claims. You can mark approved claims as distributed.", 403)
    note = text(d, "note", "Reason", st == "Rejected", 500)
    ok = {"Approved": ("Pending",), "Distributed": ("Approved",), "Rejected": ("Pending", "Approved")}[st]
    with tx(g.db) as c:
        x = one(c, "SELECT x.*,w.title FROM reward_claims x JOIN rewards w ON w.id=x.reward_id WHERE x.id=?", cid)
        if not x or x["status"] not in ok:
            raise ApiError("This claim cannot be changed to that status.", 409)
        c.execute("UPDATE reward_claims SET status=?,note=?,updated_at=? WHERE id=?", (st, note, now(), cid))
        if st == "Rejected":
            c.execute("UPDATE rewards SET quantity=quantity+1 WHERE id=?", (x["reward_id"],))
        notify(c, x["member_id"], f"Reward claim {st.lower()}", f"{x['title']}. {note}".strip(), "/rewards")
        audit(f"Claim: {st}", x["title"])
    return jsonify(message=f"Claim {st.lower()}.")


@bp.get("/announcements")
@admin_required("announcements.publish")
def announcements():
    return jsonify(paged(g.db, "*", "announcements", (), "pinned DESC,id DESC", 15))


@bp.post("/announcements")
@admin_required("announcements.publish")
def save_announcement():
    d = body()
    v = dict(title=text(d, "title", max=140), content=text(d, "content", max=5000, multiline=True), category=text(d, "category", max=40), pinned=boolean(d, "pinned"))
    with tx(g.db) as c:
        i = rid(d)
        save("announcements", v, i, {"published_by": g.admin["name"], "created_at": now()})
        if not i:
            notify_all(c, "Announcement", v["title"], "/contact")
        audit("Announcement saved", v["title"])
        clear_cache()
    return jsonify(message="Announcement published." if not i else "Announcement updated.")


@bp.delete("/announcements/<int:i>")
@admin_required("announcements.publish")
def delete_announcement(i):
    with tx(g.db) as c:
        t = scalar(c, "SELECT title FROM announcements WHERE id=?", i)
        c.execute("DELETE FROM announcements WHERE id=?", (i,))
        audit("Announcement deleted", t or i)
        clear_cache()
    return jsonify(message="Announcement deleted.")


@bp.get("/campaigns")
@admin_required("campaigns.manage")
def campaigns():
    return jsonify(items=rows(g.db, "SELECT p.*,(SELECT COUNT(*) FROM submissions s WHERE s.campaign_id=p.id) entries FROM campaigns p ORDER BY id DESC"))


@bp.post("/campaigns")
@admin_required("campaigns.manage")
def save_campaign():
    d = body()
    a, b = dates(d)
    v = dict(title=text(d, "title", max=140), description=text(d, "description", max=2000, multiline=True), platform=choice(d, "platform", ("Any", "Instagram", "LinkedIn")), starts_on=a, ends_on=b, is_active=boolean(d, "is_active", 1))
    with tx(g.db) as c:
        i = rid(d)
        save("campaigns", v, i, {"created_at": now()})
        if not i and v["is_active"]:
            notify_all(c, "New campaign", v["title"], "/earn")
        audit("Campaign saved", v["title"])
    return jsonify(message="Campaign saved.")


@bp.get("/templates")
@admin_required("templates.manage")
def templates():
    return jsonify(items=rows(g.db, "SELECT t.*,(SELECT COUNT(*) FROM studio_creations x WHERE x.template_key=t.key) uses FROM studio_templates t ORDER BY sort"))


@bp.post("/templates")
@admin_required("templates.manage")
def save_template():
    from .member import BACKGROUNDS
    import re
    d = body()
    if not re.fullmatch(r"#[0-9A-Fa-f]{6}", str(d.get("accent"))):
        raise ApiError("Accent must be a colour like #FF9900.")
    v = (text(d, "kicker", max=40), text(d, "headline", max=60), text(d, "subline", max=90), choice(d, "background", BACKGROUNDS), d["accent"], boolean(d, "is_active", 1), text(d, "key"))
    with tx(g.db) as c:
        if not c.execute("UPDATE studio_templates SET kicker=?,headline=?,subline=?,background=?,accent=?,is_active=? WHERE key=?", v).rowcount:
            raise ApiError("Template not found.", 404)
        audit("Template saved", d["key"])
    return jsonify(message="Template saved.")


@bp.get("/team")
@admin_required("team.manage")
def team():
    return jsonify(items=rows(g.db, "SELECT * FROM team_members ORDER BY sort,id"))


@bp.post("/team")
@admin_required("team.manage")
def save_team():
    d = request.form
    v = dict(name=text(d, "name", max=100), designation=text(d, "designation", max=100), badge=text(d, "badge", max=40), intro=text(d, "intro", "Introduction", max=1000, multiline=True), responsibilities=text(d, "responsibilities", max=1000, multiline=True),
             linkedin=link(d, "linkedin", "LinkedIn", hosts=["linkedin.com"]), instagram=link(d, "instagram", "Instagram", hosts=["instagram.com"]), github=link(d, "github", "GitHub", hosts=["github.com"]), sort=integer(d, "sort", "Order", 0, 999, 0), is_active=boolean(d, "is_active", 1))
    if request.files.get("photo"):
        v["photo"] = "/media/" + save_image(request.files["photo"], "team", admin_id=g.admin["id"])[0]
    with tx(g.db):
        save("team_members", v, rid(d))
        audit("Team profile saved", v["name"])
        clear_cache()
    return jsonify(message="Profile saved. The website shows it now.")


@bp.get("/settings")
@admin_required("settings.manage")
def get_settings():
    return jsonify(settings=settings(g.db), social=rows(g.db, "SELECT platform,handle,url FROM social_accounts"))


@bp.post("/settings")
@admin_required("settings.manage")
def save_settings():
    d = body()
    s = d.get("settings") or {}
    if not isinstance(s, dict):
        raise ApiError("Invalid request.")
    with tx(g.db) as c:
        for k in s:
            if k not in SETTINGS:
                raise ApiError("Unknown setting.")
            v = email(s, k, "Contact email") if k == "contact_email" else link(s, k, "AWS invite link", True, ["aws.com", "amazon.com"]) if k == "aws_invite_url" else text(s, k, max=3000, multiline=True)
            c.execute("UPDATE settings SET value=?,updated_at=? WHERE key=?", (v, now(), k))
        for p, host in (("instagram", "instagram.com"), ("linkedin", "linkedin.com")):
            if d.get(p):
                c.execute("UPDATE social_accounts SET handle=?,url=?,updated_at=? WHERE platform=?", (text(d[p], "handle", max=60), link(d[p], "url", p.capitalize() + " link", True, [host]), now(), p))
        audit("Website settings saved", ", ".join(s))
        clear_cache()
    return jsonify(message="Settings saved.")


@bp.get("/calendar")
@admin_required("calendar.manage")
def calendar():
    return jsonify(items=rows(g.db, "SELECT * FROM content_calendar ORDER BY date,id"))


@bp.post("/calendar")
@admin_required("calendar.manage")
def save_calendar():
    d = body()
    v = dict(date=day(d, "date", "Date", True), topic=text(d, "topic", max=140), platform=text(d, "platform", max=60), post_format=text(d, "post_format", "Post format", max=100), caption=text(d, "caption", max=3000, multiline=True),
             hashtags=text(d, "hashtags", required=False, max=500), creative=text(d, "creative", "Creative requirements", False, 1000, True), cta=text(d, "cta", "Call to action", False, 200), status=choice(d, "status", ("Planned", "Ready", "Published", "Skipped")))
    with tx(g.db):
        save("content_calendar", v, rid(d))
        audit("Calendar saved", v["topic"])
    return jsonify(message="Calendar saved.")


@bp.delete("/calendar/<int:i>")
@admin_required("calendar.manage")
def delete_calendar(i):
    with tx(g.db) as c:
        audit("Calendar entry deleted", scalar(c, "SELECT topic FROM content_calendar WHERE id=?", i) or i)
        c.execute("DELETE FROM content_calendar WHERE id=?", (i,))
    return jsonify(message="Entry deleted.")


@bp.get("/messages")
@admin_required("messages.view")
def messages():
    return jsonify(paged(g.db, "*", "contact_messages", (), "handled,id DESC", 15))


@bp.post("/messages/<int:i>")
@admin_required("messages.view")
def handle_message(i):
    g.db.execute("UPDATE contact_messages SET handled=? WHERE id=?", (boolean(body(), "handled"), i))
    return jsonify(message="Updated.")


@bp.get("/referrals")
@admin_required("referrals.view")
def referrals():
    return jsonify(paged(g.db, "r.id,r.status,r.created_at,r.credited_at,a.full_name referrer,b.full_name referred", "referrals r JOIN members a ON a.id=r.referrer_id JOIN members b ON b.id=r.referred_id", (), "r.id DESC", 20))


@bp.get("/analytics")
@admin_required("analytics.view")
def analytics():
    c = g.db
    n = lambda q, *a: scalar(c, q, *a) or 0
    group = lambda q: rows(c, q)
    sub = "SELECT COUNT(*) FROM submissions s JOIN activities a ON a.id=s.activity_id WHERE "
    return jsonify(
        membership=dict(registrations=n("SELECT COUNT(*) FROM members"), active=n("SELECT COUNT(*) FROM members WHERE state='active'"), pending=n("SELECT COUNT(*) FROM applications WHERE status='Pending'"),
                        by_department=group("SELECT department label,COUNT(*) value FROM members WHERE state='active' GROUP BY 1 ORDER BY 2 DESC"), by_year=group("SELECT academic_year label,COUNT(*) value FROM members WHERE state='active' GROUP BY 1 ORDER BY 1")),
        social=dict(instagram=n(sub + "a.category='Instagram'"), linkedin=n(sub + "a.category='LinkedIn'"), follows=n(sub + "a.title LIKE 'Follow official%'"), approved=n(sub + "a.category IN('Instagram','LinkedIn') AND s.status='Approved'"), campaign=n("SELECT COUNT(*) FROM submissions WHERE campaign_id IS NOT NULL")),
        points=dict(total=n("SELECT SUM(points) FROM points_transactions"), pending=n("SELECT COUNT(*) FROM submissions WHERE status='Pending Review'"), by_category=group("SELECT category label,SUM(points) value FROM points_transactions GROUP BY 1 ORDER BY 2 DESC"),
                    monthly=group("SELECT * FROM(SELECT substr(created_at,1,7) label,SUM(points) value FROM points_transactions GROUP BY 1 ORDER BY 1 DESC LIMIT 12) ORDER BY label"), top=[{"label": r["full_name"], "value": r["points"]} for r in cached_board(c, "overall")[:5]]),
        referrals=dict(total=n("SELECT COUNT(*) FROM referrals"), successful=n("SELECT COUNT(*) FROM referrals WHERE status='Successful'"), monthly=group("SELECT * FROM(SELECT substr(created_at,1,7) label,COUNT(*) value FROM referrals GROUP BY 1 ORDER BY 1 DESC LIMIT 12) ORDER BY label")),
        events=dict(registrations=n("SELECT COUNT(*) FROM event_registrations"), attendance=n("SELECT COUNT(*) FROM attendance"), workshops=n("SELECT COUNT(*) FROM attendance a JOIN events e ON e.id=a.event_id WHERE e.type='Technical Workshop'"),
                    sgat=n(sub + "a.key='sgat' AND s.status='Approved'") + n("SELECT COUNT(*) FROM attendance a JOIN events e ON e.id=a.event_id WHERE e.type='AWS SGAT Volunteering'"), volunteering=n(sub + "a.category='Volunteering' AND a.key IS NOT 'sgat' AND s.status='Approved'")))


@bp.get("/audit")
@admin_required("audit.view")
def audit_log():
    return jsonify(paged(g.db, "*", "audit_logs", (), "id DESC", 30))


# --- Administrators (Super Admin only) ---------------------------------------
@bp.get("/admins")
@admin_required(super_only=True)
def admins():
    out = rows(g.db, "SELECT id,name,email,role,is_active,totp_enabled FROM admins ORDER BY role DESC,id")
    for a in out:
        a["permissions"] = sorted(permissions_of(g.db, a))
    return jsonify(items=out, grantable=OPERATIONAL + SUPER_ONLY)


@bp.post("/admins")
@admin_required(super_only=True)
def create_admin():
    d = body()
    pw = secrets.token_urlsafe(12)
    try:
        with tx(g.db) as c:
            c.execute("INSERT INTO admins(name,email,password_hash,role,created_at) VALUES(?,?,?,'operational_admin',?)", (text(d, "name", max=100), email(d), hash_password(pw), now()))
            audit("Administrator created", d["email"])
    except sqlite3.IntegrityError:
        raise ApiError("An administrator with this email already exists.", 409)
    return jsonify(message="Administrator created.", password=pw), 201


@bp.post("/admins/<int:aid>")
@admin_required(super_only=True)
def update_admin(aid):
    d, out = body(), {}
    with tx(g.db) as c:
        a = one(c, "SELECT * FROM admins WHERE id=?", aid)
        if not a:
            raise ApiError("Administrator not found.", 404)
        if a["role"] == "super_admin":
            raise ApiError("The Super Admin account cannot be changed here.", 403)
        if "permissions" in d:
            want = {p for p in d["permissions"] if p in OPERATIONAL + SUPER_ONLY}
            c.execute("DELETE FROM admin_permissions WHERE admin_id=?", (aid,))
            for p in set(OPERATIONAL) ^ want:
                c.execute("INSERT INTO admin_permissions VALUES(?,?,?)", (aid, p, int(p in want)))
            audit("Permissions changed", a["email"], ", ".join(sorted(want)))
        if "is_active" in d:
            c.execute("UPDATE admins SET is_active=? WHERE id=?", (boolean(d, "is_active"), aid))
            audit("Administrator " + ("enabled" if boolean(d, "is_active") else "disabled"), a["email"])
        if d.get("reset"):
            out["password"] = secrets.token_urlsafe(12)
            c.execute("UPDATE admins SET password_hash=?,must_change_password=1,totp_enabled=0,totp_secret=NULL WHERE id=?", (hash_password(out["password"]), aid))
            audit("Administrator sign-in reset", a["email"])
        end_all_sessions(c, "admin", aid)
    return jsonify(message="Administrator updated.", **out)
