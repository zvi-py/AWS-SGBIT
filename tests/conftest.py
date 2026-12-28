import io, itertools, sys
from pathlib import Path

import pytest
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from club import create_app, db
from club.security import hash_password

H = {"X-Requested-With": "club"}
PW = "correct-horse-1"
HASH = hash_password(PW)
ids = itertools.count(1)


def image(seed=None, size=(60, 60), fmt="PNG"):
    n = seed if seed is not None else next(ids) * 7919
    b = io.BytesIO()
    im = Image.new("RGB", size, (n % 256, n // 256 % 256, n // 65536 % 256))
    im.save(b, fmt)
    b.seek(0)
    return b


class Client:
    """Test client that sends the header the website sends, and returns (status, json)."""
    def __init__(self, app):
        self.app, self.c = app, app.test_client()

    def _do(self, m, url, json=None, form=None, headers=H):
        k = dict(json=json) if json is not None else dict(data=form, content_type="multipart/form-data") if form is not None else {}
        r = getattr(self.c, m)(url, headers=headers, **k)
        return r.status_code, r.get_json(silent=True)

    def get(self, u): return self._do("get", u)
    def post(self, u, json=None, form=None, **k): return self._do("post", u, json, form, **k)
    def delete(self, u): return self._do("delete", u)
    def raw(self, u): return self.c.get(u)

    def ok(self, u, json=None, form=None):
        s, d = self.post(u, json, form)
        assert s in (200, 201), (u, s, d)
        return d


class World:
    def __init__(self, tmp):
        self.app = create_app(DATA_DIR=tmp / "data", TESTING=True)
        self.path = self.app.config["DB_PATH"]
        self.admin("super@test.in", "super_admin")
        self.admin("ops@test.in", "operational_admin")
        self.sup, self.ops = self.sign_in("super@test.in"), self.sign_in("ops@test.in")

    def sql(self, q, *a):
        c = db.connect(self.path)
        try:
            return db.rows(c, q, *a)
        finally:
            c.close()

    def admin(self, email, role):
        self.sql("INSERT INTO admins(name,email,password_hash,role,must_change_password,created_at) VALUES(?,?,?,?,0,?)", email.split("@")[0], email, HASH, role, db.now())

    def client(self): return Client(self.app)

    def sign_in(self, email):
        c = self.client(); c.ok("/api/admin/login", {"email": email, "password": PW}); return c

    def form(self, **k):
        n = next(ids)
        return {**dict(flow="existing", full_name=f"Student {n}", email=f"s{n}@test.in", password=PW, department="Computer Science & Engineering", academic_year=self.years[0], usn=f"2BU27CS{n:04}",
                       phone="9999999999", alias=f"builder{n}", aws_email=f"aws{n}@test.in", privacy="1", photo=(image(), "me.png")), **k}

    @property
    def years(self):
        from club.util import YEARS
        return YEARS

    def apply(self, **k):
        f = self.form(**k); c = self.client(); ref = c.ok("/api/public/register", form=f)["reference"]
        self.app.extensions["limiter"].hits.clear()
        return f["email"], self.sql("SELECT id FROM applications WHERE reference=?", ref)[0]["id"], ref

    def approve(self, pid): return self.ops.ok(f"/api/admin/applications/{pid}/review", {"status": "Approved", "identity_checked": True})

    def member(self, **k):
        email, pid, _ = self.apply(**k); self.approve(pid); c = self.client(); c.ok("/api/auth/login", {"email": email, "password": PW})
        c.id = self.sql("SELECT id FROM members WHERE email=?", email)[0]["id"]; c.email = email
        return c

    def points(self, c): return c.get("/api/member/dashboard")[1]["total"]
    def activity(self, like): return self.sql("SELECT * FROM activities WHERE title LIKE ?", like)[0]

    def submit(self, c, a, **k):
        s, d = c.post("/api/member/submissions", form={"activity_id": a["id"], "evidence": (image(), "x.png"), **k})
        assert s == 201, d
        return self.sql("SELECT MAX(id) i FROM submissions")[0]["i"]


@pytest.fixture
def w(tmp_path): return World(tmp_path)
