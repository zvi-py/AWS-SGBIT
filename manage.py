"""Setup and maintenance commands. Run `python manage.py --help`."""
import argparse, os, secrets, sqlite3, sys
from pathlib import Path

from club import ROOT, db
from club.backup import backup, restore
from club.security import hash_password

DATA = Path(os.environ.get("DATA_DIR") or ROOT / "data")
BACKUPS = Path(os.environ.get("BACKUP_DIR") or ROOT / "backups")


def main():
    p = argparse.ArgumentParser(description="AWS Student Builder Club at SGBIT")
    s = p.add_subparsers(dest="cmd", required=True)
    a = s.add_parser("create-admin", help="create an administrator with a one-time password")
    a.add_argument("--name", required=True); a.add_argument("--email", required=True); a.add_argument("--super", action="store_true", help="the single Super Admin account")
    r = s.add_parser("reset-admin", help="new one-time password, and two-step sign-in turned off"); r.add_argument("--email", required=True)
    s.add_parser("backup"); x = s.add_parser("restore", help="stop the server first"); x.add_argument("file")
    o = p.parse_args()
    if o.cmd == "backup":
        return print("Backup saved:", backup(DATA, BACKUPS, int(os.environ.get("BACKUP_KEEP", "14"))))
    if o.cmd == "restore":
        old = restore(o.file, DATA)
        return print("Restored.", f"Previous data kept in {old}" if old else "")
    db.init(DATA / "club.db")
    c, pw = db.connect(DATA / "club.db"), secrets.token_urlsafe(12)
    if o.cmd == "create-admin":
        try:
            c.execute("INSERT INTO admins(name,email,password_hash,role,created_at) VALUES(?,?,?,?,?)", (o.name, o.email.lower(), hash_password(pw), "super_admin" if o.super else "operational_admin", db.now()))
        except sqlite3.IntegrityError:
            sys.exit("That email is already in use, or a Super Admin already exists.")
    else:
        n = c.execute("UPDATE admins SET password_hash=?,must_change_password=1,totp_enabled=0,totp_secret=NULL WHERE email=?", (hash_password(pw), o.email)).rowcount
        if not n:
            sys.exit("No administrator has that email.")
        c.execute("DELETE FROM sessions WHERE kind='admin' AND user_id=(SELECT id FROM admins WHERE email=?)", (o.email,))
    print(f"Email: {o.email}\nOne-time password: {pw}\nSign in at /admin. You will choose your own password there.")


if __name__ == "__main__":
    main()
