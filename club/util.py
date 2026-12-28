"""Input validation, uploads and QR codes."""
import hashlib, io, re, secrets, warnings
from datetime import date, datetime
from urllib.parse import urlparse

import qrcode
from flask import current_app, g, request, send_file
from PIL import Image, ImageOps

from .db import now, one, scalar
from .security import ApiError

Image.MAX_IMAGE_PIXELS = 40_000_000
DEPARTMENTS = ["Computer Science & Engineering", "Artificial Intelligence & Machine Learning", "Information Science & Engineering", "Electronics & Communication",
               "Electrical & Electronics", "Mechanical Engineering", "Civil Engineering", "MBA", "MCA", "Other"]
YEARS = ["1st Year", "2nd Year", "3rd Year", "4th Year", "Postgraduate"]


def body():
    d = request.get_json(silent=True)
    if not isinstance(d, dict):
        raise ApiError("Invalid request.")
    return d


def text(d, key, label=None, required=True, max=200, multiline=False):
    v = d.get(key)
    v = "" if v is None else str(v)
    v = re.sub(r"[\x00-\x08\x0b-\x1f\x7f]" if multiline else r"[\x00-\x1f\x7f]", " ", v.replace("\r\n", "\n")).strip()
    label = label or key.replace("_", " ").capitalize()
    if required and not v:
        raise ApiError(f"{label} is required.")
    if len(v) > max:
        raise ApiError(f"{label} is too long (maximum {max} characters).")
    return v


def email(d, key="email", label="Email"):
    v = text(d, key, label, max=254).lower()
    if not re.fullmatch(r"[^@\s<>\"',;]+@[^@\s<>\"',;]+\.[^@\s<>\"',;]{2,}", v):
        raise ApiError(f"{label} is not valid.")
    return v


def integer(d, key, label=None, lo=0, hi=10000, default=None):
    v = d.get(key)
    if v in (None, "") and default is not None:
        return default
    try:
        v = int(v)
    except (TypeError, ValueError):
        raise ApiError(f"{label or key} must be a number.")
    if not lo <= v <= hi:
        raise ApiError(f"{label or key} must be between {lo} and {hi}.")
    return v


def boolean(d, key, default=0):
    return int(str(d.get(key, default)).lower() in ("1", "true", "on", "yes"))


def choice(d, key, options, label=None, required=True):
    v = str(d.get(key) or "")
    if not v and not required:
        return ""
    if v not in options:
        raise ApiError(f"Choose a valid {label or key.replace('_', ' ')}.")
    return v


def day(d, key, label=None, required=False):
    v = text(d, key, label, required, 10)
    if not v:
        return None
    try:
        return date.fromisoformat(v).isoformat()
    except ValueError:
        raise ApiError(f"{label or key} is not a valid date.")


def moment(d, key, label):
    """Local campus time, stored as YYYY-MM-DDTHH:MM (IST)."""
    try:
        return datetime.fromisoformat(text(d, key, label, True, 16)).strftime("%Y-%m-%dT%H:%M")
    except ValueError:
        raise ApiError(f"{label} is not a valid date and time.")


def link(d, key, label=None, required=False, hosts=None):
    v = text(d, key, label, required, 500)
    if not v:
        return ""
    u = urlparse(v)
    if u.scheme != "https" or not u.hostname or u.username:
        raise ApiError(f"{label or key} must be a full https:// link.")
    if hosts and not any(u.hostname == h or u.hostname.endswith("." + h) for h in hosts):
        raise ApiError(f"{label or key} must be a link to {' or '.join(hosts)}.")
    return v


def paging(per=25):
    def num(k, d, hi):
        try:
            return min(max(int(request.args.get(k, d)), 1), hi)
        except ValueError:
            return d
    page, per = num("page", 1, 100000), num("per", per, 100)
    return page, per, (page - 1) * per


def paged(conn, select, frm, args=(), order="", per=25):
    page, per, off = paging(per)
    n = conn.execute(f"SELECT COUNT(*) FROM {frm}", args).fetchone()[0]
    items = [dict(r) for r in conn.execute(f"SELECT {select} FROM {frm} ORDER BY {order} LIMIT ? OFFSET ?", (*args, per, off))]
    return {"items": items, "total": n, "page": page, "pages": max(1, -(-n // per))}


def base_url():
    return current_app.config["BASE_URL"] or request.host_url.rstrip("/")


def save_image(file, kind, member_id=None, admin_id=None):
    """Checks the real file content, then re-encodes it: this drops metadata and anything hidden in the file."""
    raw = file.read(5 * 1024 * 1024 + 1) if file else b""
    if not raw:
        raise ApiError("Choose an image to upload.")
    if len(raw) > 5 * 1024 * 1024:
        raise ApiError("Images must be 5 MB or smaller.", 413)
    sha = hashlib.sha256(raw).hexdigest()
    try:
        with warnings.catch_warnings():
            warnings.simplefilter("error", Image.DecompressionBombWarning)
            img = Image.open(io.BytesIO(raw), formats=("JPEG", "PNG", "WEBP"))
            img.load()
            img = ImageOps.exif_transpose(img)
    except Exception:
        raise ApiError("Upload a JPG, PNG or WebP image.")
    rgba = img.convert("RGBA")
    flat = Image.new("RGB", rgba.size, "#0a0a0a")
    flat.paste(rgba, mask=rgba.getchannel("A"))
    if kind in ("profile", "team"):
        flat = ImageOps.fit(flat, (640, 640))
    else:
        flat.thumbnail((1800, 1800))
    uid = secrets.token_urlsafe(16)
    name = uid + ".jpg"
    path = current_app.config["UPLOAD_DIR"] / name
    flat.save(path, "JPEG", quality=88, optimize=True)
    g.db.execute("INSERT INTO uploads VALUES(?,?,?,?,?,?,?,?,?)", (uid, kind, name, "image/jpeg", path.stat().st_size, sha, member_id, admin_id, now()))
    return uid, sha


def remove_upload(uid):
    u = one(g.db, "SELECT filename FROM uploads WHERE id=?", uid)
    if u:
        g.db.execute("DELETE FROM uploads WHERE id=?", (uid,))
        (current_app.config["UPLOAD_DIR"] / u["filename"]).unlink(missing_ok=True)


def qr_png(data):
    buf = io.BytesIO()
    q = qrcode.QRCode(box_size=10, border=3, error_correction=qrcode.constants.ERROR_CORRECT_M)
    q.add_data(data)
    q.make(fit=True)
    q.make_image(fill_color="black", back_color="white").save(buf, format="PNG")
    buf.seek(0)
    return send_file(buf, mimetype="image/png")


def new_card(c, member_id):
    """IDs carry a random part, so the member list cannot be walked by counting upwards."""
    if one(c, "SELECT 1 FROM membership_cards WHERE member_id=?", member_id):
        return
    alphabet = "23456789ABCDEFGHJKLMNPQRSTUVWXYZ"
    while True:
        mid = f"SGBIT-AWS-2027-{''.join(secrets.choice(alphabet) for _ in range(6))}"
        if not one(c, "SELECT 1 FROM membership_cards WHERE membership_id=?", mid):
            break
    c.execute("INSERT INTO membership_cards(member_id,membership_id,token,issued_at) VALUES(?,?,?,?)", (member_id, mid, secrets.token_urlsafe(18), now()))


def settings(c):
    return {r["key"]: r["value"] for r in c.execute("SELECT key,value FROM settings WHERE key NOT LIKE '\\_%' ESCAPE '\\'")}
