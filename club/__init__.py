"""Application factory."""
import os, secrets, threading, time
from pathlib import Path

from flask import Flask, g, jsonify, redirect, render_template, request, send_from_directory
from werkzeug.exceptions import HTTPException
from werkzeug.middleware.proxy_fix import ProxyFix

from . import db, util
from .security import ApiError, Limiter, check_origin, hash_password, load_session

ROOT = Path(__file__).resolve().parent.parent
PAGES = {"/about": ("about", "About Us"), "/team": ("team", "Our Team"), "/join": ("join", "Join the Community"), "/login": ("login", "Member Login"),
         "/events": ("events", "Events & Workshops"), "/resources": ("resources", "AWS Resources"), "/leaderboard": ("leaderboard", "Leaderboard"),
         "/social": ("social", "Social Media"), "/contact": ("contact", "Contact & Announcements"), "/verify": ("verify", "Verify a Membership Card"),
         "/status": ("status", "Application Status"), "/dashboard": ("dashboard", "Dashboard"), "/earn": ("earn", "Earn Points"),
         "/studio": ("studio", "Share & Earn Studio"), "/referrals": ("referrals", "Refer a Friend"), "/rewards": ("rewards", "Rewards"),
         "/card": ("card", "Membership Card"), "/checkin": ("checkin", "Event Check-in"), "/admin": ("admin", "Admin")}
PRIVATE = {"dashboard", "earn", "studio", "referrals", "rewards", "card", "checkin", "admin", "status"}
CSP = ("default-src 'self'; img-src 'self' data: blob: https://*.tile.openstreetmap.org; media-src 'self' blob:; style-src 'self' 'unsafe-inline'; "
       "script-src 'self'{}; connect-src 'self'; font-src 'self' data:; frame-ancestors 'self'; base-uri 'self'; form-action 'self' mailto:; object-src 'none'")


def flag(name, default="0"):
    return os.environ.get(name, default).lower() in ("1", "true", "yes")


def create_app(**config):
    app = Flask(__name__, static_folder="static", static_url_path="/static")
    on_vercel = flag("VERCEL")
    default_data = Path("/tmp/aws-sgbit-data") if on_vercel else ROOT / "data"
    data = Path(config.pop("DATA_DIR", None) or os.environ.get("DATA_DIR") or default_data)
    app.config.update(DATA_DIR=data, DB_PATH=data / "club.db", UPLOAD_DIR=data / "uploads", BASE_URL=os.environ.get("BASE_URL", "").rstrip("/"),
                      SECURE_COOKIES=flag("SECURE_COOKIES", "1" if on_vercel else "0"), MAX_CONTENT_LENGTH=6 * 1024 * 1024, JSON_SORT_KEYS=False, MAX_FORM_MEMORY_SIZE=2 * 1024 * 1024)
    app.config.update(config)
    app.config["UPLOAD_DIR"].mkdir(parents=True, exist_ok=True)
    db.init(app.config["DB_PATH"])
    # Optional env-var Super Admin bootstrap for read-only/ephemeral hosts like Vercel (only runs when 0 admins exist)
    sup_email = os.environ.get("SUPER_ADMIN_EMAIL", "").strip().lower()
    sup_pw = os.environ.get("SUPER_ADMIN_PASSWORD", "")
    if sup_email and sup_pw and not app.config.get("TESTING"):
        c = db.connect(app.config["DB_PATH"])
        try:
            if not db.scalar(c, "SELECT 1 FROM admins WHERE role='super_admin'"):
                c.execute(
                    "INSERT INTO admins(name,email,password_hash,role,must_change_password,created_at) VALUES(?,?,?,?,0,?)",
                    (os.environ.get("SUPER_ADMIN_NAME", "Zaveriya Mulla"), sup_email, hash_password(sup_pw), "super_admin", db.now()),
                )
        finally:
            c.close()
    app.extensions["limiter"] = Limiter()
    if flag("TRUST_PROXY", "1" if on_vercel else "0"):
        app.wsgi_app = ProxyFix(app.wsgi_app, x_for=1, x_proto=1, x_host=1)

    @app.before_request
    def open_request():
        g.db = None
        if request.path.startswith(("/static/", "/_next/", "/vendor/")):
            return
        g.db = db.connect(app.config["DB_PATH"])
        load_session()
        check_origin()

    @app.teardown_request
    def close(_):
        if g.get("db"):
            g.db.close()

    @app.after_request
    def headers(r):
        r.headers["X-Content-Type-Options"] = "nosniff"
        r.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        r.headers["X-Frame-Options"] = "SAMEORIGIN"
        r.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"
        # The original homepage bundle relies on inline scripts; every page added here does not.
        legacy = request.path == "/" or request.path.startswith("/teams-archive")
        r.headers.setdefault("Content-Security-Policy", CSP.format(" 'unsafe-inline'" if legacy else ""))
        if app.config["SECURE_COOKIES"]:
            r.headers["Strict-Transport-Security"] = "max-age=31536000"
        if request.path.startswith("/api/"):
            r.headers["Cache-Control"] = "no-store"
        return r

    @app.errorhandler(ApiError)
    def api_error(e):
        return jsonify(error=e.message, **e.extra), e.status

    @app.errorhandler(HTTPException)
    def http_error(e):
        msg = {404: "Not found.", 413: "That file is too large.", 405: "Method not allowed."}.get(e.code, e.description)
        if request.path.startswith("/api/"):
            return jsonify(error=msg), e.code
        return render_template("page.html", page="notfound", title="Page not found", private=True), e.code

    @app.errorhandler(Exception)
    def crash(e):
        app.logger.exception("Unhandled error on %s", request.path)
        return jsonify(error="Something went wrong on our side. Please try again."), 500

    # Only named files of the original site are public. Never serve the project folder itself.
    def folder(url, path):
        app.add_url_rule(f"{url}/<path:name>", f"site_{url}", lambda name: send_from_directory(path, name, max_age=86400))
    folder("/_next", ROOT / "_next"); folder("/vendor", ROOT / "vendor"); folder("/s3-assets/images", ROOT / "s3-assets" / "images"); folder("/assets", ROOT / "assets")
    for f in ("aws-logo.svg", "sbg-logo.svg"):
        app.add_url_rule("/" + f, f, lambda f=f: send_from_directory(ROOT, f, max_age=86400))
    app.add_url_rule("/favicon.ico", "favicon_ico", lambda: send_from_directory(ROOT / "assets", "favicon.ico", mimetype="image/x-icon", max_age=86400))
    app.add_url_rule("/apple-touch-icon.png", "apple_touch_icon", lambda: send_from_directory(ROOT / "assets", "apple-touch-icon.png", mimetype="image/png", max_age=86400))
    app.add_url_rule("/apple-icon", "apple_icon", lambda: send_from_directory(ROOT / "assets", "apple-touch-icon.png", mimetype="image/png", max_age=86400))
    app.add_url_rule("/scd.jpg", "cover", lambda: send_from_directory(app.static_folder, "cover.svg", mimetype="image/svg+xml"))

    def original(path):
        html = (ROOT / path).read_text(encoding="utf-8")
        tag = '<link rel="stylesheet" href="/static/home.css"><script src="/static/home.js" defer></script></body>'
        html = html.replace('content="/assets/logo.png"', f'content="{util.base_url()}/assets/logo.png"')  # link previews need full addresses
        return html.replace("</body>", tag, 1), 200, {"Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-cache"}
    app.add_url_rule("/", "home", lambda: original("index.html"))
    app.add_url_rule("/teams-archive/", "archive", lambda: original("teams-archive/index.html"))
    # The original page queried another club's certificate service.
    app.add_url_rule("/certificate-verification/", "certs", lambda: redirect("/verify"))
    app.add_url_rule("/healthz", "health", lambda: {"ok": db.scalar(g.db, "SELECT 1") == 1})

    def page(name, title):
        return lambda: render_template("page.html", page=name, title=title, private=name in PRIVATE)
    for url, (name, title) in PAGES.items():
        app.add_url_rule(url, "page_" + name, page(name, title))

    from . import admin, member, public
    for m in (public, member, admin):
        app.register_blueprint(m.bp)

    if flag("AUTO_BACKUP") and not on_vercel and not app.config.get("TESTING"):
        def daily():
            from .backup import backup
            while True:
                try:
                    backup(app.config["DATA_DIR"], Path(os.environ.get("BACKUP_DIR", ROOT / "backups")), int(os.environ.get("BACKUP_KEEP", "14")))
                except Exception:
                    app.logger.exception("Backup failed")
                time.sleep(86400)
        threading.Thread(target=daily, daemon=True).start()
    return app
