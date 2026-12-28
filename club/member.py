"""Member portal API. Every query is scoped to the signed-in member."""
import os, shutil, sqlite3, subprocess, tempfile, threading
from pathlib import Path

from flask import Blueprint, current_app, g, jsonify, request, send_file

from .db import now, one, rows, scalar, tx
from .points import cached_board, notify, rank_of, record_attendance, total
from .public import EVENT_COLS, ist_now
from .security import ApiError, limit, member_required
from .seed import CATEGORIES
from .util import base_url, body, boolean, choice, integer, link, paged, qr_png, remove_upload, save_image, settings, text

bp = Blueprint("member", __name__, url_prefix="/api/member")
FORMATS = ["1080x1920", "1080x1080", "1200x627", "1080x1350"]
BACKGROUNDS = ["aws", "dark", "neon", "gradient", "abstract", "minimal", "particles", "geometric"]
_encoder = threading.BoundedSemaphore(1)  # one video at a time, so the rest of the site stays quick


def me():
    m = g.member
    return {k: m[k] for k in ("full_name", "email", "department", "academic_year", "photo_id", "alias", "membership_id", "card_status", "issued_at", "referral_code", "email_consent")} | {
        "verify_url": f"{base_url()}/verify?q={m['card_token']}", "referral_url": f"{base_url()}/join?ref={m['referral_code']}"}


def eligible(a, pts):
    if a["starts_on"] and ist_now()[:10] < a["starts_on"]:
        return f"Opens on {a['starts_on']}"
    if a["ends_on"] and ist_now()[:10] > a["ends_on"]:
        return "Deadline has passed"
    if pts < a["min_points"]:
        return f"Needs {a['min_points']} points"
    if a["eligible_years"] and g.member["academic_year"] not in a["eligible_years"].split(","):
        return "Open to " + a["eligible_years"].replace(",", ", ")
    return ""


@bp.get("/dashboard")
@member_required
def dashboard():
    c, mid = g.db, g.member["id"]
    b = {r["category"]: r["p"] for r in rows(c, "SELECT category,SUM(points) p FROM points_transactions WHERE member_id=? GROUP BY category", mid)}
    return jsonify(member=me(), total=total(c, mid), rank=rank_of(c, mid), ranked=len(cached_board(c, "overall")),
                   monthly=scalar(c, "SELECT COALESCE(SUM(points),0) FROM points_transactions WHERE member_id=? AND created_at>=?", mid, now()[:7]),
                   breakdown=[{"category": k, "points": b.get(k, 0)} for k in CATEGORIES],
                   counts={r["status"]: r["n"] for r in rows(c, "SELECT status,COUNT(*) n FROM submissions WHERE member_id=? GROUP BY status", mid)},
                   achievements=rows(c, "SELECT a.name,a.description,x.created_at FROM achievements a LEFT JOIN member_achievements x ON x.key=a.key AND x.member_id=? ORDER BY x.created_at IS NULL,a.threshold", mid))


@bp.get("/history")
@member_required
def history():
    return jsonify(paged(g.db, "category,points,description,created_at", "points_transactions WHERE member_id=?", [g.member["id"]], "id DESC", 10))


@bp.get("/submissions")
@member_required
def submissions():
    return jsonify(paged(g.db, "s.id,a.title,a.category,s.status,s.points,s.feedback,s.created_at,s.reviewed_at", "submissions s JOIN activities a ON a.id=s.activity_id WHERE s.member_id=?",
                         [g.member["id"]], "s.id DESC", 10))


@bp.get("/activities")
@member_required
def activities():
    c, mid = g.db, g.member["id"]
    pts = total(c, mid)
    subs = {}
    for s in rows(c, "SELECT activity_id,status,feedback FROM submissions WHERE member_id=? ORDER BY id DESC", mid):
        subs.setdefault(s["activity_id"], []).append(s)
    out = []
    for a in rows(c, "SELECT * FROM activities WHERE is_active=1 AND is_deleted=0 AND (ends_on IS NULL OR ends_on>=?) ORDER BY id", ist_now()[:10]):
        s = subs.get(a["id"], [])
        a["used"] = sum(x["status"] in ("Pending Review", "Approved") for x in s)
        a["latest"], a["feedback"] = (s[0]["status"], s[0]["feedback"]) if s else (None, "")
        a["blocked"] = eligible(a, pts) or ("Limit reached" if a["used"] >= a["max_submissions"] else "")
        out.append(a)
    camps = rows(c, "SELECT id,title,platform,description,ends_on FROM campaigns WHERE is_active=1 AND (starts_on IS NULL OR starts_on<=?) AND (ends_on IS NULL OR ends_on>=?)", ist_now()[:10], ist_now()[:10])
    return jsonify(items=out, campaigns=camps, categories=CATEGORIES,
                   creations=rows(c, "SELECT x.id,t.name,x.platform,x.created_at FROM studio_creations x JOIN studio_templates t ON t.key=x.template_key WHERE x.member_id=? ORDER BY x.id DESC LIMIT 15", mid))


@bp.post("/submissions")
@member_required
def submit():
    mid, d = g.member["id"], request.form
    limit("submit", 30, 3600, mid)
    aid = integer(d, "activity_id", "Activity", 1, 10**9)
    url = link(d, "proof_url", "Post link")
    notes = text(d, "notes", "Notes", False, 1000, True)
    camp = integer(d, "campaign_id", "Campaign", 1, 10**9, 0) or None
    creation = integer(d, "creation_id", "Studio design", 1, 10**9, 0) or None
    file = request.files.get("evidence")
    if not file and not url:
        raise ApiError("Add a screenshot or a link as proof.")
    ev = sha = None
    if file:
        ev, sha = save_image(file, "evidence", mid)
    try:
        with tx(g.db) as c:
            a = one(c, "SELECT * FROM activities WHERE id=? AND is_active=1 AND is_deleted=0", aid)
            if not a:
                raise ApiError("This activity is not available.", 404)
            if a["verification"] != "proof":
                raise ApiError("This activity is verified automatically, so no proof is needed.")
            why = eligible(a, total(c, mid))
            if why:
                raise ApiError(why + ".", 403)
            if scalar(c, "SELECT COUNT(*) FROM submissions WHERE member_id=? AND activity_id=? AND status IN('Pending Review','Approved')", mid, aid) >= a["max_submissions"]:
                raise ApiError("You have reached the limit for this activity.", 409)
            if sha and one(c, "SELECT 1 FROM submissions s JOIN uploads u ON u.id=s.evidence_id WHERE u.sha256=? AND s.member_id=? AND s.status IN('Pending Review','Approved')", sha, mid):
                raise ApiError("You have already used this screenshot for another submission.", 409)
            if camp and not one(c, "SELECT 1 FROM campaigns WHERE id=? AND is_active=1", camp):
                raise ApiError("Choose a current campaign.")
            made = one(c, "SELECT template_key FROM studio_creations WHERE id=? AND member_id=?", creation, mid) if creation else None
            if creation and not made:
                raise ApiError("That studio design was not found.", 404)
            if a["needs_studio"] and not made:
                raise ApiError("Create your announcement in Share & Earn Studio first, then choose it here.")
            # A corrected submission replaces the one that was sent back.
            c.execute("UPDATE submissions SET status='Rejected',feedback=feedback||' (Replaced by a new submission)' WHERE member_id=? AND activity_id=? AND status='Resubmission Required' AND campaign_id IS ?", (mid, aid, camp))
            c.execute("""INSERT INTO submissions(member_id,activity_id,platform,campaign_id,template_key,creation_id,proof_url,evidence_id,notes,created_at) VALUES(?,?,?,?,?,?,?,?,?,?)""",
                      (mid, aid, a["category"], camp, made["template_key"] if made else "", creation, url, ev, notes, now()))
    except BaseException as e:
        if ev:
            remove_upload(ev)
        if isinstance(e, sqlite3.IntegrityError):
            raise ApiError("This proof or campaign has already been submitted.", 409)
        raise
    return jsonify(message="Proof sent. An administrator will review it before points are added."), 201


@bp.get("/referrals")
@member_required
def referrals():
    c, mid = g.db, g.member["id"]
    n = {r["status"]: r["n"] for r in rows(c, "SELECT status,COUNT(*) n FROM referrals WHERE referrer_id=? GROUP BY status", mid)}
    earned = lambda s: scalar(c, "SELECT COALESCE(SUM(points),0) FROM points_transactions WHERE member_id=? AND source=?", mid, s)
    return jsonify(member=me(), total=sum(n.values()), successful=n.get("Successful", 0), pending=n.get("Pending", 0), points=earned("referral"), milestone=earned("referral_milestone"),
                   rules={r["key"]: r["points"] for r in rows(c, "SELECT key,points FROM activities WHERE key IN('referral','referral_milestone')")},
                   history=rows(c, "SELECT m.full_name,r.status,r.created_at,r.credited_at FROM referrals r JOIN members m ON m.id=r.referred_id WHERE r.referrer_id=? ORDER BY r.id DESC LIMIT 100", mid))


@bp.post("/events/<int:eid>/register")
@member_required
def join_event(eid):
    limit("event", 40, 600, g.member["id"])
    with tx(g.db) as c:
        e = one(c, "SELECT * FROM events WHERE id=? AND status='Published'", eid)
        if not e or e["ends_at"] < ist_now():
            raise ApiError("Registration for this event is closed.", 409)
        if e["capacity"] and scalar(c, "SELECT COUNT(*) FROM event_registrations WHERE event_id=?", eid) >= e["capacity"] and not one(c, "SELECT 1 FROM event_registrations WHERE event_id=? AND member_id=?", eid, g.member["id"]):
            raise ApiError("This event is full.", 409)
        c.execute("INSERT OR IGNORE INTO event_registrations VALUES(?,?,?)", (eid, g.member["id"], now()))
    return jsonify(message=f"You are registered for {e['title']}.")


@bp.delete("/events/<int:eid>/register")
@member_required
def leave_event(eid):
    with tx(g.db) as c:
        if one(c, "SELECT 1 FROM attendance WHERE event_id=? AND member_id=?", eid, g.member["id"]):
            raise ApiError("You have already attended this event.", 409)
        c.execute("DELETE FROM event_registrations WHERE event_id=? AND member_id=?", (eid, g.member["id"]))
    return jsonify(message="Registration cancelled.")


@bp.post("/checkin")
@member_required
def checkin():
    limit("checkin", 15, 600, g.member["id"])
    token = text(body(), "token", "Check-in code", max=80)
    with tx(g.db) as c:
        e = one(c, "SELECT * FROM events WHERE checkin_token=? AND status='Published'", token)
        if not e:
            raise ApiError("This check-in code is not valid.", 404)
        if not e["checkin_open"]:
            raise ApiError("Check-in is not open for this event.", 409)
        if not one(c, "SELECT 1 FROM event_registrations WHERE event_id=? AND member_id=?", e["id"], g.member["id"]):
            raise ApiError("Register for this event before checking in.", 409)
        new = record_attendance(c, e, g.member["id"], "qr", "QR check-in")
    return jsonify(message=f"Checked in to {e['title']}." if new else "You had already checked in.", points=e["points"] if new else 0, title=e["title"])


@bp.get("/rewards")
@member_required
def rewards():
    c, mid = g.db, g.member["id"]
    pts, out = total(c, mid), []
    for r in rows(c, "SELECT * FROM rewards WHERE is_active=1 ORDER BY points_required,id"):
        cl = one(c, "SELECT status FROM reward_claims WHERE reward_id=? AND member_id=? ORDER BY id DESC", r["id"], mid)
        r["claim"] = cl and cl["status"]
        r["unlocked"] = pts >= r["points_required"] and (not r["eligible_years"] or g.member["academic_year"] in r["eligible_years"].split(","))
        out.append(r)
    return jsonify(points=pts, items=out, claims=rows(c, "SELECT w.title,x.status,x.note,x.created_at,x.updated_at FROM reward_claims x JOIN rewards w ON w.id=x.reward_id WHERE x.member_id=? ORDER BY x.id DESC", mid))


@bp.post("/rewards/<int:rid>/claim")
@member_required
def claim(rid):
    limit("claim", 20, 3600, g.member["id"])
    try:
        with tx(g.db) as c:
            r = one(c, "SELECT * FROM rewards WHERE id=? AND is_active=1", rid)
            if not r:
                raise ApiError("This reward is not available.", 404)
            if total(c, g.member["id"]) < r["points_required"]:
                raise ApiError(f"You need {r['points_required']} points to claim this.", 403)
            if r["eligible_years"] and g.member["academic_year"] not in r["eligible_years"].split(","):
                raise ApiError("This reward is not open to your year.", 403)
            c.execute("INSERT INTO reward_claims(reward_id,member_id,created_at,updated_at) VALUES(?,?,?,?)", (rid, g.member["id"], now(), now()))
            if not c.execute("UPDATE rewards SET quantity=quantity-1 WHERE id=? AND quantity>0", (rid,)).rowcount:
                raise ApiError("This reward is out of stock.", 409)
    except sqlite3.IntegrityError:
        raise ApiError("You have already claimed this reward.", 409)
    return jsonify(message="Claim sent. It is confirmed only once an administrator approves it."), 201


@bp.get("/notifications")
@member_required
def notifications():
    res = paged(g.db, "id,title,message,link,is_read,created_at", "notifications WHERE member_id=?", [g.member["id"]], "id DESC", 10)
    res["unread"] = scalar(g.db, "SELECT COUNT(*) FROM notifications WHERE member_id=? AND is_read=0", g.member["id"])
    return jsonify(res)


@bp.post("/notifications/read")
@member_required
def read():
    d = body()
    if d.get("id"):
        g.db.execute("UPDATE notifications SET is_read=? WHERE id=? AND member_id=?", (boolean(d, "read", 1), integer(d, "id", lo=1, hi=10**12), g.member["id"]))
    else:
        g.db.execute("UPDATE notifications SET is_read=1 WHERE member_id=?", (g.member["id"],))
    return jsonify(ok=True)


@bp.post("/preferences")
@member_required
def preferences():
    g.db.execute("UPDATE members SET email_consent=? WHERE id=?", (boolean(body(), "email_consent"), g.member["id"]))
    return jsonify(message="Preference saved.")


@bp.get("/card-qr.png")
@member_required
def card_qr():
    return qr_png(me()["verify_url"])


@bp.get("/referral-qr.png")
@member_required
def referral_qr():
    return qr_png(me()["referral_url"])


# --- Share & Earn Studio -----------------------------------------------------
def locked(c, t, mid):
    need = t["requires"]
    if need == "volunteering" and not scalar(c, "SELECT COUNT(*) FROM points_transactions WHERE member_id=? AND category='Volunteering' AND points>0", mid):
        return "Unlocks after your first approved volunteering activity"
    if need == "attended" and not scalar(c, "SELECT COUNT(*) FROM attendance WHERE member_id=?", mid):
        return "Unlocks after you attend a club event"
    if need in ("top10", "ranked"):
        r = rank_of(c, mid)
        if not r:
            return "Unlocks once you are on the leaderboard"
        if need == "top10" and r > 10:
            return "Unlocks when you reach the top 10"
    return ""


@bp.get("/studio")
@member_required
def studio():
    c, mid = g.db, g.member["id"]
    ts = rows(c, "SELECT * FROM studio_templates WHERE is_active=1 ORDER BY sort")
    for t in ts:
        t["locked"] = locked(c, t, mid)
    s = settings(c)
    return jsonify(member=me(), templates=ts, captions=[x for x in s["captions"].split("\n") if x.strip()], hashtags=s["hashtags"], rank=rank_of(c, mid), points=total(c, mid),
                   converter=bool(shutil.which(os.environ.get("FFMPEG", "ffmpeg"))),
                   recent=rows(c, "SELECT x.id,t.name,x.platform,x.format,x.output,x.created_at FROM studio_creations x JOIN studio_templates t ON t.key=x.template_key WHERE x.member_id=? ORDER BY x.id DESC LIMIT 6", mid))


@bp.post("/studio/creations")
@member_required
def save_creation():
    limit("creation", 60, 3600, g.member["id"])
    d, mid = body(), g.member["id"]
    t = one(g.db, "SELECT * FROM studio_templates WHERE key=? AND is_active=1", text(d, "template"))
    if not t:
        raise ApiError("This template is not available.", 404)
    why = locked(g.db, t, mid)
    if why:
        raise ApiError(why + ".", 403)
    cid = g.db.execute("INSERT INTO studio_creations(member_id,template_key,platform,format,background,caption,output,created_at) VALUES(?,?,?,?,?,?,?,?)",
                       (mid, t["key"], choice(d, "platform", ("Instagram", "LinkedIn")), choice(d, "format", FORMATS), choice(d, "background", BACKGROUNDS),
                        text(d, "caption", required=False, max=3000, multiline=True), choice(d, "output", ("PNG", "MP4", "Share")), now())).lastrowid
    return jsonify(id=cid), 201


@bp.post("/studio/convert")
@member_required
def convert():
    """Browsers that can only record WebM send it here to become a widely supported MP4."""
    limit("convert", 12, 3600, g.member["id"])
    request.max_content_length = 45 * 1024 * 1024
    exe = shutil.which(os.environ.get("FFMPEG", "ffmpeg"))
    if not exe:
        raise ApiError("MP4 conversion is not set up on this server.", 501)
    f = request.files.get("video")
    if not f or f.stream.read(4) != b"\x1aE\xdf\xa3":
        raise ApiError("Invalid recording.")
    f.stream.seek(0)
    if not _encoder.acquire(timeout=20):
        raise ApiError("Another video is being prepared. Try again in a moment.", 503)
    tmp = tempfile.mkdtemp(prefix="club-")
    try:
        src, dst = Path(tmp, "in.webm"), Path(tmp, "out.mp4")
        f.save(src)
        p = subprocess.run([exe, "-nostdin", "-v", "error", "-protocol_whitelist", "file", "-f", "matroska", "-t", "15", "-i", str(src), "-an", "-vf", "scale=trunc(iw/2)*2:trunc(ih/2)*2,fps=30",
                            "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-threads", "2", "-movflags", "+faststart", str(dst)], capture_output=True, timeout=90)
        if p.returncode or not dst.exists():
            current_app.logger.error("ffmpeg: %s", p.stderr[-500:])
            raise ApiError("The video could not be converted. Try again.", 500)
        import io
        return send_file(io.BytesIO(dst.read_bytes()), mimetype="video/mp4", download_name="club.mp4")
    except subprocess.TimeoutExpired:
        raise ApiError("The video took too long to convert.", 504)
    finally:
        _encoder.release()
        shutil.rmtree(tmp, ignore_errors=True)
