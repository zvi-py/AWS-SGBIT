"""Password hashing, sessions, TOTP, rate limits and access checks. All enforced on the server."""
import base64, hashlib, hmac, secrets, struct, threading, time
from functools import wraps
from urllib.parse import quote, urlparse

from argon2 import PasswordHasher
from argon2.exceptions import Argon2Error, InvalidHashError
from flask import current_app, g, request

from .db import now, one, scalar

_ph = PasswordHasher()
_DUMMY = _ph.hash("not-a-real-password")
MEMBER_TTL, ADMIN_TTL = 7 * 86400, 8 * 3600


class ApiError(Exception):
    def __init__(self, message, status=400, **extra):
        self.message, self.status, self.extra = message, status, extra


def hash_password(p):
    return _ph.hash(p)


def check_password(p, stored):
    """Always does the same amount of work, so a missing account is not detectable by timing."""
    try:
        return _ph.verify(stored or _DUMMY, p) and stored is not None
    except (Argon2Error, InvalidHashError):
        return False


def valid_password(p):
    if not isinstance(p, str) or not 10 <= len(p) <= 128:
        raise ApiError("Use a password between 10 and 128 characters.")
    return p


# --- TOTP (RFC 6238) ---------------------------------------------------------
def new_totp_secret():
    return base64.b32encode(secrets.token_bytes(20)).decode()


def totp_at(secret, step):
    d = hmac.new(base64.b32decode(secret), struct.pack(">Q", step), hashlib.sha1).digest()
    o = d[-1] & 15
    return f"{(struct.unpack('>I', d[o:o + 4])[0] & 0x7FFFFFFF) % 1000000:06d}"


def totp_match(secret, code, last_step=0):
    """Returns the matched time step, or None. A step can only be used once."""
    step = int(time.time()) // 30
    for s in (step - 1, step, step + 1):
        if s > last_step and hmac.compare_digest(totp_at(secret, s), str(code or "").strip()):
            return s
    return None


def totp_uri(secret, email):
    issuer = quote("SGBIT AWS Club")
    return f"otpauth://totp/{issuer}:{quote(email)}?secret={secret}&issuer={issuer}"


# --- Sessions ----------------------------------------------------------------
def _h(token):
    return hashlib.sha256(token.encode()).hexdigest()


def cookie_name():
    return "__Host-club" if current_app.config["SECURE_COOKIES"] else "club"


def start_session(conn, resp, kind, user_id):
    token, ttl = secrets.token_urlsafe(32), MEMBER_TTL if kind == "member" else ADMIN_TTL
    conn.execute("DELETE FROM sessions WHERE expires_at<?", (time.time(),))
    conn.execute("INSERT INTO sessions VALUES(?,?,?,?,?)", (_h(token), kind, user_id, time.time() + ttl, now()))
    resp.set_cookie(cookie_name(), token, max_age=ttl, httponly=True, samesite="Lax", secure=current_app.config["SECURE_COOKIES"], path="/")
    return resp


def end_session(conn, resp):
    conn.execute("DELETE FROM sessions WHERE token_hash=?", (_h(request.cookies.get(cookie_name(), "")),))
    resp.delete_cookie(cookie_name(), path="/", secure=current_app.config["SECURE_COOKIES"], httponly=True, samesite="Lax")
    return resp


def end_all_sessions(conn, kind, user_id, keep_current=False):
    keep = _h(request.cookies.get(cookie_name(), "")) if keep_current else ""
    conn.execute("DELETE FROM sessions WHERE kind=? AND user_id=? AND token_hash<>?", (kind, user_id, keep))


def permissions_of(conn, admin):
    perms = {r[0] for r in conn.execute("SELECT permission FROM role_permissions WHERE role=?", (admin["role"],))}
    if admin["role"] != "super_admin":
        for p, allowed in conn.execute("SELECT permission, allowed FROM admin_permissions WHERE admin_id=?", (admin["id"],)):
            (perms.add if allowed else perms.discard)(p)
    return perms


def load_session():
    g.member = g.admin = None
    token = request.cookies.get(cookie_name())
    if not token:
        return
    s = one(g.db, "SELECT kind,user_id FROM sessions WHERE token_hash=? AND expires_at>?", _h(token), time.time())
    if not s:
        return
    if s["kind"] == "member":
        g.member = one(g.db, """SELECT m.*, a.alias, a.email aws_email, c.membership_id, c.token card_token, c.status card_status, c.issued_at
            FROM members m JOIN aws_identities a ON a.member_id=m.id LEFT JOIN membership_cards c ON c.member_id=m.id WHERE m.id=?""", s["user_id"])
    else:
        a = one(g.db, "SELECT * FROM admins WHERE id=? AND is_active=1", s["user_id"])
        if a:
            a["permissions"] = permissions_of(g.db, a)
            g.admin = a


def member_required(f):
    @wraps(f)
    def w(*a, **k):
        if not g.member:
            raise ApiError("Please log in to continue.", 401)
        if g.member["state"] != "active":
            raise ApiError("This is available once your membership is active.", 403)
        return f(*a, **k)
    return w


def admin_required(perm=None, super_only=False):
    def deco(f):
        @wraps(f)
        def w(*a, **k):
            if not g.admin:
                raise ApiError("Administrator sign-in required.", 401)
            if g.admin["must_change_password"]:
                raise ApiError("Change your temporary password first.", 403, code="password_change")
            if super_only and g.admin["role"] != "super_admin":
                raise ApiError("Only the Super Admin can do this.", 403)
            if perm and not ({perm} if isinstance(perm, str) else set(perm)) & g.admin["permissions"]:
                raise ApiError("You do not have permission to do this.", 403)
            return f(*a, **k)
        return w
    return deco


def check_origin():
    """CSRF: state changes need our custom header (forces a CORS preflight) and a same-site Origin."""
    if request.method in ("GET", "HEAD", "OPTIONS"):
        return
    origin = request.headers.get("Origin")
    if request.headers.get("X-Requested-With") != "club" or (origin and urlparse(origin).netloc != request.host):
        raise ApiError("Request blocked. Reload the page and try again.", 403)


# --- Rate limits (one process; see docs/DEPLOYMENT.md) ------------------------
class Limiter:
    def __init__(self):
        self.hits, self.lock = {}, threading.Lock()

    def hit(self, key, limit, window):
        t = time.time()
        with self.lock:
            if len(self.hits) > 20000:
                self.hits = {k: v for k, v in self.hits.items() if v and v[-1] > t - 3600}
            h = [x for x in self.hits.get(key, []) if x > t - window]
            if len(h) >= limit:
                self.hits[key] = h
                raise ApiError("Too many attempts. Please wait and try again.", 429)
            self.hits[key] = h + [t]


def limit(name, count, window, extra=""):
    current_app.extensions["limiter"].hit(f"{name}:{extra or request.remote_addr}", count, window)


def audit(action, target="", details=""):
    actor = g.admin["email"] if g.get("admin") else "system"
    g.db.execute("INSERT INTO audit_logs(actor,action,target,details,ip,created_at) VALUES(?,?,?,?,?,?)",
                 (actor, action, str(target), str(details)[:1000], request.remote_addr or "", now()))
