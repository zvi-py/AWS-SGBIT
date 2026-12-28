"""Consistent backups of the live database plus uploaded files, and a checked restore."""
import shutil, sqlite3, tempfile, zipfile
from datetime import datetime
from pathlib import Path


def backup(data, dest, keep=14):
    data, dest = Path(data), Path(dest)
    dest.mkdir(parents=True, exist_ok=True)
    out = dest / f"club-{datetime.now():%Y%m%d-%H%M%S-%f}.zip"
    with tempfile.TemporaryDirectory() as t:
        snap = Path(t, "club.db")
        src, dst = sqlite3.connect(data / "club.db"), sqlite3.connect(snap)
        src.backup(dst)
        dst.close(); src.close()
        part = out.with_suffix(".part")
        with zipfile.ZipFile(part, "w", zipfile.ZIP_DEFLATED) as z:
            z.write(snap, "club.db")
            for f in sorted((data / "uploads").glob("*.jpg")):
                z.write(f, "uploads/" + f.name)
        part.replace(out)
    for old in sorted(dest.glob("club-*.zip"))[:-keep]:
        old.unlink()
    return out


def restore(archive, data):
    """Stop the server first. The current data folder is kept beside the restored one."""
    data = Path(data)
    new = data.with_name(data.name + ".restoring")
    shutil.rmtree(new, ignore_errors=True)
    (new / "uploads").mkdir(parents=True)
    with zipfile.ZipFile(archive) as z:
        for n in z.namelist():
            name = Path(n).name
            if n == "club.db" or n == "uploads/" + name:
                (new / n).write_bytes(z.read(n))
    c = sqlite3.connect(new / "club.db")
    ok = c.execute("PRAGMA integrity_check").fetchone()[0] == "ok" and not c.execute("PRAGMA foreign_key_check").fetchall()
    c.close()
    if not ok:
        raise SystemExit("This backup failed its integrity check. Nothing was changed.")
    old = None
    if data.exists():
        old = data.with_name(f"{data.name}.before-restore-{datetime.now():%Y%m%d-%H%M%S}")
        data.rename(old)
    new.rename(data)
    return old
