"""Public website, registration, login and card verification."""
import secrets, sqlite3
from datetime import datetime, timedelta, timezone

from flask import Blueprint, current_app, g, jsonify, make_response, request, send_file

from .db import now, one, rows, scalar, tx
from .points import BOARDS, cached, cached_board
from .security import ApiError, check_password, end_all_sessions, end_session, hash_password, limit, start_session, valid_password
from .util import (DEPARTMENTS, YEARS, base_url, body, boolean, choice, email, paged, paging, qr_png, remove_upload, save_image, settings, text)

bp = Blueprint("public", __name__)
IST = timezone(timedelta(hours=5, minutes=30))
EVENT_COLS = """e.id,e.title,e.type,e.description,e.starts_at,e.ends_at,e.registration_info,e.capacity,e.points,e.cover_id,e.status,e.checkin_open,
  CASE WHEN e.venue='' THEN 'Online' ELSE e.venue END venue,(SELECT COUNT(*) FROM event_registrations r WHERE r.event_id=e.id) registered"""


def ist_now():
    return datetime.now(IST).strftime("%Y-%m-%dT%H:%M")


def stats(c):
    return {"members": scalar(c, "SELECT COUNT(*) FROM members WHERE state='active'"),
            "points": scalar(c, "SELECT COALESCE(SUM(points),0) FROM points_transactions"),
            "events": scalar(c, "SELECT COUNT(*) FROM events WHERE status='Published' AND ends_at<?", ist_now()),
            "workshops": scalar(c, "SELECT COUNT(*) FROM events WHERE status='Published' AND type='Technical Workshop' AND ends_at<?", ist_now()),
            "activities": scalar(c, "SELECT COUNT(*) FROM activities WHERE is_active=1 AND is_deleted=0")}


def team_card_id(tid):
    return f"SGBIT-AWS-TEAM-{tid:02d}"


def team(c):
    res = rows(c, "SELECT * FROM team_members WHERE is_active=1 ORDER BY sort,id")
    for r in res:
        cid = team_card_id(r["id"])
        r["membership_id"] = cid
        r["qr_url"] = f"/qr/team/{r['id']}.png"
        r["verify_url"] = f"/verify?q={cid}"
    return res


def public_row(r):
    return {k: r[k] for k in ("rank", "full_name", "department", "points", "photo_id")}


def badges(c, ids):
    if not ids:
        return {}
    out = {i: [] for i in ids}
    for r in c.execute(f"SELECT x.member_id, a.name FROM member_achievements x JOIN achievements a USING(key) WHERE x.member_id IN({','.join('?' * len(ids))}) ORDER BY x.created_at", ids):
        out[r[0]].append(r[1])
    return out


@bp.get("/api/public/overview")
def overview():
    c = g.db

    def build():
        t = ist_now()
        return {"settings": settings(c), "social": {r["platform"]: r for r in rows(c, "SELECT platform,handle,url FROM social_accounts")},
                "stats": stats(c), "team": team(c), "departments": DEPARTMENTS, "years": YEARS,
                "events": rows(c, f"SELECT {EVENT_COLS} FROM events e WHERE e.status='Published' AND e.ends_at>=? ORDER BY e.starts_at LIMIT 3", t),
                "announcements": rows(c, "SELECT id,title,content,category,pinned,published_by,created_at FROM announcements ORDER BY pinned DESC,id DESC LIMIT 5"),
                "highlights": rows(c, """SELECT m.full_name, a.name achievement, x.created_at FROM member_achievements x JOIN members m ON m.id=x.member_id
                    JOIN achievements a USING(key) WHERE m.state='active' ORDER BY x.created_at DESC LIMIT 4"""),
                "leaders": [public_row(r) for r in cached_board(c, "overall")[:5]]}
    return jsonify(cached("overview", 10, build))


@bp.get("/api/public/announcements")
def announcements():
    return jsonify(paged(g.db, "id,title,content,category,pinned,published_by,created_at", "announcements", (), "pinned DESC,id DESC", 10))


@bp.get("/api/public/leaderboard")
def leaderboard():
    name = request.args.get("board", "overall")
    if name not in BOARDS:
        raise ApiError("Unknown leaderboard.", 404)
    full = cached_board(g.db, name)
    page, per, off = paging(10)
    part = full[off:off + per]
    b = badges(g.db, [r["id"] for r in part])
    me = next((r for r in full if g.member and r["id"] == g.member["id"]), None)
    return jsonify(items=[{**public_row(r), "badges": b[r["id"]], "me": bool(me and me["id"] == r["id"])} for r in part], total=len(full), page=page,
                   pages=max(1, -(-len(full) // per)), me=public_row(me) if me else None, signed_in=bool(g.member))


@bp.get("/api/public/events")
def events():
    past = request.args.get("when") == "past"
    kind = request.args.get("type", "")
    where, args = f"e.status='Published' AND e.ends_at{'<' if past else '>='}?", [ist_now()]
    if kind:
        where += " AND e.type=?"
        args.append(kind)
    res = paged(g.db, EVENT_COLS, f"events e WHERE {where}", args, "e.starts_at " + ("DESC" if past else "ASC"), 12)
    if g.member and g.member["state"] == "active":
        for e in res["items"]:
            e["my_registration"] = bool(one(g.db, "SELECT 1 FROM event_registrations WHERE event_id=? AND member_id=?", e["id"], g.member["id"]))
            e["my_attendance"] = bool(one(g.db, "SELECT 1 FROM attendance WHERE event_id=? AND member_id=?", e["id"], g.member["id"]))
            if e["my_registration"]:
                e["meeting_link"] = scalar(g.db, "SELECT meeting_link FROM events WHERE id=?", e["id"])
    return jsonify(res)


@bp.get("/api/public/verify")
def verify():
    limit("verify", 120, 60)
    q = request.args.get("q", "").strip()[:80]
    uq = q.upper()
    if uq.startswith("SGBIT-AWS-TEAM-") and uq[15:].isdigit():
        t = one(g.db, "SELECT id,name,designation,badge,photo,is_active FROM team_members WHERE id=?", int(uq[15:]))
        if not t:
            raise ApiError("No membership card matches this code.", 404)
        cid = team_card_id(t["id"])
        if not t["is_active"]:
            return jsonify(valid=False, membership_id=cid)
        return jsonify(valid=True, full_name=t["name"], membership_id=cid, department=t["designation"],
                       academic_year=t["badge"], status="Active", issued_at="2027-01-01T00:00:00+05:30",
                       photo_id=t["photo"] or None, is_team=True)
    m = one(g.db, """SELECT m.full_name, m.department, m.academic_year, m.photo_id, m.state, c.membership_id, c.status, c.issued_at
        FROM membership_cards c JOIN members m ON m.id=c.member_id WHERE c.token=? OR c.membership_id=?""", q, uq) if q else None
    if not m:
        raise ApiError("No membership card matches this code.", 404)
    valid = m.pop("state") == "active" and m["status"] == "Active"
    if not valid:
        return jsonify(valid=False, membership_id=m["membership_id"])
    return jsonify(valid=True, **m)


@bp.post("/api/public/contact")
def contact():
    limit("contact", 40, 3600)
    d = body()
    name = text(d, "name", max=120)
    g.db.execute("INSERT INTO contact_messages(name,email,topic,message,created_at) VALUES(?,?,?,?,?)",
                 (name, email(d), text(d, "topic", max=80), text(d, "message", max=4000, multiline=True), now()))
    return jsonify(message="Thanks! Your message has reached the club team."), 201


@bp.get("/api/public/me")
def me():
    if g.admin:
        return jsonify(kind="admin", name=g.admin["name"])
    if g.member:
        return jsonify(kind="member", name=g.member["full_name"], state=g.member["state"],
                       unread=scalar(g.db, "SELECT COUNT(*) FROM notifications WHERE member_id=? AND is_read=0", g.member["id"]))
    return jsonify(kind=None)


# --- Registration ------------------------------------------------------------
def member_fields(d):
    return dict(full_name=text(d, "full_name", "Full name", max=100), email=email(d), department=choice(d, "department", DEPARTMENTS),
                academic_year=choice(d, "academic_year", YEARS), usn=text(d, "usn", "USN", max=20).upper(), phone=text(d, "phone", "Phone", False, 20),
                alias=text(d, "alias", "AWS Builder alias", max=60).lstrip("@"), aws_email=email(d, "aws_email", "AWS-registered email"))


DUP = "An application already exists with this email, USN or AWS Builder account. Log in to see it."


@bp.post("/api/public/register")
def register():
    limit("register", 300, 3600)  # a whole campus can share one address during a membership drive
    d = request.form
    f = member_fields(d)
    flow = choice(d, "flow", ("new", "existing"), "registration path")
    pw = hash_password(valid_password(d.get("password")))
    if not boolean(d, "privacy"):
        raise ApiError("Please agree to how your details are used.")
    if not request.files.get("photo"):
        raise ApiError("Profile photograph is required for your membership card.")
    code = text(d, "referral", "Referral code", False, 20).upper()
    ref = one(g.db, "SELECT m.id, m.email, a.email aws_email FROM members m JOIN aws_identities a ON a.member_id=m.id WHERE m.referral_code=? AND m.state='active'", code) if code else None
    if code and not ref:
        raise ApiError("That referral code was not found. Check it, or leave it empty.")
    if ref and {f["email"], f["aws_email"]} & {ref["email"].lower(), ref["aws_email"].lower()}:
        raise ApiError("You cannot refer yourself.")
    photo, _ = save_image(request.files["photo"], "profile")
    t, reference = now(), "APP-" + secrets.token_hex(4).upper()
    try:
        with tx(g.db) as c:
            mid = c.execute("""INSERT INTO members(full_name,email,password_hash,department,academic_year,usn,phone,photo_id,referral_code,referred_by,email_consent,created_at)
                VALUES(?,?,?,?,?,?,?,?,?,?,?,?)""", (f["full_name"], f["email"], pw, f["department"], f["academic_year"], f["usn"], f["phone"], photo,
                "SGBIT" + secrets.token_hex(3).upper(), ref and ref["id"], boolean(d, "email_consent"), t)).lastrowid
            c.execute("UPDATE uploads SET member_id=? WHERE id=?", (mid, photo))
            c.execute("INSERT INTO aws_identities(member_id,alias,email) VALUES(?,?,?)", (mid, f["alias"], f["aws_email"]))
            app = c.execute("INSERT INTO applications(member_id,reference,flow,created_at,updated_at) VALUES(?,?,?,?,?)", (mid, reference, flow, t, t)).lastrowid
            c.execute("INSERT INTO application_events(application_id,action,actor,created_at) VALUES(?,'Submitted','Applicant',?)", (app, t))
            if ref:
                c.execute("INSERT INTO referrals(referrer_id,referred_id,created_at) VALUES(?,?,?)", (ref["id"], mid, t))
    except sqlite3.IntegrityError:
        remove_upload(photo)
        raise ApiError(DUP, 409)
    return jsonify(message="Application received.", reference=reference), 201


@bp.post("/api/public/status")
def status():
    limit("status", 60, 600)
    d = body()
    a = one(g.db, """SELECT p.status, p.applicant_message, p.created_at, p.updated_at FROM applications p JOIN members m ON m.id=p.member_id
        WHERE m.email=? AND p.reference=?""", email(d), text(d, "reference", max=20).upper())
    if not a:
        raise ApiError("No application matches that email and reference.", 404)
    return jsonify(a)


@bp.post("/api/auth/login")
def login():
    d = body()
    addr = email(d)
    limit("login", 300, 300)
    limit("login-account", 8, 900, addr)
    m = one(g.db, "SELECT id,password_hash,state FROM members WHERE email=?", addr)
    if not check_password(str(d.get("password") or ""), m and m["password_hash"]):
        raise ApiError("Email or password is incorrect.", 401)
    if m["state"] == "suspended":
        raise ApiError("This membership is suspended. Contact the club team.", 403)
    return start_session(g.db, jsonify(redirect="/dashboard" if m["state"] == "active" else "/status"), "member", m["id"])


@bp.post("/api/auth/logout")
def logout():
    return end_session(g.db, jsonify(ok=True))


@bp.get("/api/application")
def my_application():
    if not g.member:
        raise ApiError("Please log in to continue.", 401)
    a = one(g.db, "SELECT id,reference,flow,status,applicant_message,created_at,updated_at FROM applications WHERE member_id=?", g.member["id"])
    hist = rows(g.db, "SELECT action,message,created_at FROM application_events WHERE application_id=? ORDER BY id DESC", a.pop("id"))
    keys = ("full_name", "email", "department", "academic_year", "usn", "phone", "alias", "aws_email", "photo_id")
    return jsonify(application=a, history=hist, member={k: g.member[k] for k in keys}, departments=DEPARTMENTS, years=YEARS)


@bp.post("/api/application")
def update_application():
    if not g.member:
        raise ApiError("Please log in to continue.", 401)
    limit("app-update", 10, 3600, g.member["id"])
    mid, d = g.member["id"], request.form
    f = member_fields({**d.to_dict(), "email": g.member["email"]})
    photo = save_image(request.files["photo"], "profile", mid)[0] if request.files.get("photo") else None
    try:
        with tx(g.db) as c:
            a = one(c, "SELECT id,status FROM applications WHERE member_id=?", mid)
            if a["status"] != "More Information Required":
                raise ApiError("Your application cannot be changed right now.", 409)
            c.execute("UPDATE members SET full_name=?,department=?,academic_year=?,usn=?,phone=?,photo_id=COALESCE(?,photo_id) WHERE id=?",
                      (f["full_name"], f["department"], f["academic_year"], f["usn"], f["phone"], photo, mid))
            c.execute("UPDATE aws_identities SET alias=?,email=? WHERE member_id=?", (f["alias"], f["aws_email"], mid))
            c.execute("UPDATE applications SET status='Pending',updated_at=? WHERE id=?", (now(), a["id"]))
            c.execute("INSERT INTO application_events(application_id,action,message,actor,created_at) VALUES(?,'Resubmitted',?,'Applicant',?)",
                      (a["id"], text(d, "reply", "Reply", False, 1000, True), now()))
    except sqlite3.IntegrityError:
        raise ApiError(DUP, 409)
    return jsonify(message="Thanks! Your application is back in the review queue.")


@bp.post("/api/auth/password")
def change_password():
    kind = "admin" if g.admin else "member" if g.member else None
    if not kind:
        raise ApiError("Please log in to continue.", 401)
    user, table = (g.admin, "admins") if kind == "admin" else (g.member, "members")
    limit("password", 8, 900, f"{kind}{user['id']}")
    d = body()
    if not check_password(str(d.get("current") or ""), user["password_hash"]):
        raise ApiError("Your current password is incorrect.", 403)
    if d.get("new") == d.get("current"):
        raise ApiError("Choose a password you have not used here before.")
    extra = ",must_change_password=0" if kind == "admin" else ""
    g.db.execute(f"UPDATE {table} SET password_hash=?{extra} WHERE id=?", (hash_password(valid_password(d.get("new"))), user["id"]))
    end_all_sessions(g.db, kind, user["id"], keep_current=True)
    return jsonify(message="Password changed. Other devices have been signed out.")


# --- Files and QR codes ------------------------------------------------------
@bp.get("/media/<uid>")
def media(uid):
    u = one(g.db, "SELECT * FROM uploads WHERE id=?", uid)
    if not u:
        raise ApiError("Not found.", 404)
    mine = g.member and u["member_id"] == g.member["id"]
    if u["kind"] == "evidence" and not (mine or (g.admin and "submissions.review" in g.admin["permissions"])):
        raise ApiError("Not found.", 404)
    if u["kind"] == "profile" and not (mine or (g.admin and g.admin["permissions"] & {"applications.review", "members.manage"})):
        if not one(g.db, "SELECT 1 FROM members WHERE photo_id=? AND state='active'", uid):
            raise ApiError("Not found.", 404)
    r = send_file(current_app.config["UPLOAD_DIR"] / u["filename"], mimetype=u["mime"])
    r.headers["Cache-Control"] = "private, max-age=3600" if u["kind"] in ("evidence", "profile") else "public, max-age=86400"
    r.headers["Content-Security-Policy"] = "default-src 'none'"
    return r


@bp.get("/qr/invite.png")
def qr_invite():
    return qr_png(scalar(g.db, "SELECT value FROM settings WHERE key='aws_invite_url'"))


@bp.get("/qr/join.png")
def qr_join():
    return qr_png(base_url() + "/join")


@bp.get("/qr/team/<int:tid>.png")
def qr_team(tid):
    t = one(g.db, "SELECT id FROM team_members WHERE id=? AND is_active=1", tid)
    if not t:
        raise ApiError("Not found.", 404)
    return qr_png(f"{base_url()}/verify?q={team_card_id(tid)}")


# --- Live data for the original homepage bundle --------------------------------
@bp.get("/s3-assets/data/prod/<name>.json")
def homepage_data(name):
    c = g.db
    if name == "teams":
        slots = ["president", "vice-president", "secretary", "assistant-secretary", "treasurer", "public-relations-manager"]
        out = [{"year": "2027", "executives": {s: {"name": m["name"], "role": m["designation"], "image": m["photo"] or "/scd.jpg",
                "bio": f"{m['intro']} Responsibilities: {m['responsibilities']}", "linkedin": m["linkedin"] or None, "github": m["github"] or None}
                for s, m in zip(slots, team(c))}, "committee-members": {}}]
    elif name == "site-config":
        s, inv = stats(c), settings(c)["aws_invite_url"]
        card = lambda v, l: {"value": f"{v:,}" if isinstance(v, int) else v, "label": l}
        out = {"about": {"showcaseStats": [card(s["members"], "Active members"), card(s["points"], "Points awarded"), card(s["events"], "Events held"), card(s["activities"], "Ways to earn")],
               "metrics": [card("1 Jan 2027", "Established"), card(s["members"], "Members"), card(len(team(c)), "Core Leaders"), card("SGBIT", "Belagavi")]},
               "links": {"joinUsUrl": inv, "registrationUrl": inv}}
    elif name in ("events", "programs"):
        out = []
    else:
        raise ApiError("Not found.", 404)
    r = make_response(jsonify(out))
    r.headers["Cache-Control"] = "no-cache"
    return r
