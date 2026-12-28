"""Points ledger. Totals are always the sum of approved transactions, never a stored counter."""
import logging, os, smtplib, threading, time
from email.message import EmailMessage

from .db import now, one, rows, scalar
from .seed import CATEGORIES

BOARDS = {"overall": None, "monthly": None, "instagram": "Instagram", "linkedin": "LinkedIn", "referrals": "Referrals",
          "volunteering": "Volunteering", "events": "Events & Workshops"}
_cache, _lock = {}, threading.Lock()


def cached(key, ttl, fn):
    with _lock:
        hit = _cache.get(key)
    if hit and hit[0] > time.time():
        return hit[1]
    val = fn()
    with _lock:
        _cache[key] = (time.time() + ttl, val)
    return val


def clear_cache():
    with _lock:
        _cache.clear()


def send_email(to, subject, body):
    host = os.environ.get("SMTP_HOST")
    if not host:
        return

    def run():
        try:
            m = EmailMessage()
            m["From"], m["To"], m["Subject"] = os.environ.get("SMTP_FROM", os.environ.get("SMTP_USER", "")), to, subject
            m.set_content(body)
            with smtplib.SMTP(host, int(os.environ.get("SMTP_PORT", "587")), timeout=15) as s:
                s.starttls()
                if os.environ.get("SMTP_USER"):
                    s.login(os.environ["SMTP_USER"], os.environ.get("SMTP_PASSWORD", ""))
                s.send_message(m)
        except Exception:
            logging.exception("Email could not be sent")
    threading.Thread(target=run, daemon=True).start()


def notify(c, member_id, title, message, link=""):
    c.execute("INSERT INTO notifications(member_id,title,message,link,created_at) VALUES(?,?,?,?,?)", (member_id, title, message, link, now()))
    m = one(c, "SELECT email FROM members WHERE id=? AND email_consent=1", member_id)
    if m:
        send_email(m["email"], title.replace("\n", " "), message)


def notify_all(c, title, message, link=""):
    c.execute("INSERT INTO notifications(member_id,title,message,link,created_at) SELECT id,?,?,?,? FROM members WHERE state='active'", (title, message, link, now()))


def total(c, member_id):
    return scalar(c, "SELECT COALESCE(SUM(points),0) FROM points_transactions WHERE member_id=?", member_id)


def board(c, name):
    """Ranked list. Ties go to whoever reached the score first, then the earlier member."""
    where, args = "", []
    if name == "monthly":
        where, args = " AND p.created_at>=?", [now()[:7]]
    elif BOARDS[name]:
        where, args = " AND p.category=?", [BOARDS[name]]
    res = rows(c, f"""SELECT m.id, m.full_name, m.department, m.photo_id, SUM(p.points) points, MAX(p.created_at) reached
        FROM members m JOIN points_transactions p ON p.member_id=m.id{where} WHERE m.state='active'
        GROUP BY m.id HAVING SUM(p.points)>0 ORDER BY points DESC, reached, m.id""", *args)
    for i, r in enumerate(res):
        r["rank"] = i + 1
    return res


def cached_board(c, name):
    return cached(("board", name), 15, lambda: board(c, name))


def rank_of(c, member_id):
    return next((r["rank"] for r in board(c, "overall") if r["id"] == member_id), None)


def _metric(c, mid, metric):
    q = {"points": "SELECT COALESCE(SUM(points),0) FROM points_transactions WHERE member_id=?",
         "referrals": "SELECT COUNT(*) FROM referrals WHERE referrer_id=? AND status='Successful'",
         "events": "SELECT COUNT(*) FROM attendance WHERE member_id=?",
         "volunteering": "SELECT COUNT(*) FROM points_transactions WHERE member_id=? AND category='Volunteering' AND points>0",
         "content": "SELECT COUNT(*) FROM points_transactions WHERE member_id=? AND category='Content Creation' AND points>0"}[metric]
    return scalar(c, q, mid)


def after_change(c, mid):
    """Unlock achievements and announce a new best rank. Runs inside the caller's transaction."""
    for a in rows(c, "SELECT * FROM achievements WHERE key NOT IN(SELECT key FROM member_achievements WHERE member_id=?)", mid):
        if _metric(c, mid, a["metric"]) >= a["threshold"]:
            c.execute("INSERT INTO member_achievements VALUES(?,?,?)", (mid, a["key"], now()))
            notify(c, mid, "Achievement unlocked", f"{a['name']}: {a['description']}.", "/dashboard")
    r, best = rank_of(c, mid), scalar(c, "SELECT best_rank FROM members WHERE id=?", mid)
    if r and (best is None or r < best):
        c.execute("UPDATE members SET best_rank=? WHERE id=?", (r, mid))
        notify(c, mid, "New best rank", f"You are now #{r} on the overall leaderboard.", "/leaderboard")
    clear_cache()


def credit(c, mid, category, pts, description, source, source_id, by):
    """Idempotent: the UNIQUE(source, source_id, member_id) index makes a second credit impossible."""
    assert category in CATEGORIES
    if not pts:
        return False
    cur = c.execute("""INSERT OR IGNORE INTO points_transactions(member_id,category,points,description,source,source_id,created_by,created_at)
        VALUES(?,?,?,?,?,?,?,?)""", (mid, category, pts, description, source, source_id, by, now()))
    if not cur.rowcount:
        return False
    if pts > 0:
        notify(c, mid, "Points credited", f"+{pts} points for {description}.", "/dashboard")
    return True


def credit_referral(c, referred_id, by):
    ref = one(c, "SELECT r.*, m.full_name FROM referrals r JOIN members m ON m.id=r.referred_id WHERE r.referred_id=? AND r.status='Pending'", referred_id)
    if not ref:
        return
    mid = ref["referrer_id"]
    c.execute("UPDATE referrals SET status='Successful', credited_at=? WHERE id=?", (now(), ref["id"]))
    a = {r["key"]: r for r in rows(c, "SELECT * FROM activities WHERE key IN('referral','referral_milestone') AND is_active=1 AND is_deleted=0")}
    if "referral" in a:
        credit(c, mid, "Referrals", a["referral"]["points"], f"referring {ref['full_name']}", "referral", ref["id"], by)
    if "referral_milestone" in a and scalar(c, "SELECT COUNT(*) FROM referrals WHERE referrer_id=? AND status='Successful'", mid) >= 5:
        credit(c, mid, "Referrals", a["referral_milestone"]["points"], "bringing in five members", "referral_milestone", mid, by)
    after_change(c, mid)


def record_attendance(c, ev, mid, method, by):
    cur = c.execute("INSERT OR IGNORE INTO attendance VALUES(?,?,?,?,?)", (ev["id"], mid, method, by, now()))
    if not cur.rowcount:
        return False
    cat = "Volunteering" if ev["type"] == "AWS SGAT Volunteering" else "Events & Workshops"
    credit(c, mid, cat, ev["points"], f"attending {ev['title']}", "event", ev["id"], by)
    after_change(c, mid)
    return True
