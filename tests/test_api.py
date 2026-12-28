import re, threading, time

import pytest

from club.backup import backup, restore
from club.points import clear_cache
from club.util import YEARS
from conftest import H, PW, image


# --- Joining -----------------------------------------------------------------
def test_nothing_is_invented(w):
    d = w.client().get("/api/public/overview")[1]
    assert not any(v for k, v in d["stats"].items() if k != "activities") and not d["leaders"] and not d["events"] and not d["highlights"]
    assert [t["name"] for t in d["team"]] == ["Zaveriya Mulla", "Ayman Dehalvi", "Amol Kumbhar"]


def test_registration_and_approval(w):
    email, pid, ref = w.apply()
    c = w.client()
    assert c.ok("/api/public/status", {"email": email, "reference": ref})["status"] == "Pending"
    assert c.ok("/api/auth/login", {"email": email, "password": PW})["redirect"] == "/status"
    assert c.get("/api/member/dashboard")[0] == 403
    assert w.ops.post(f"/api/admin/applications/{pid}/review", {"status": "Approved"})[0] == 400  # identity must be checked
    w.approve(pid)
    m = c.get("/api/member/dashboard")[1]["member"]
    assert re.fullmatch(r"SGBIT-AWS-2027-[A-Z0-9]{6}", m["membership_id"])
    assert w.ops.post(f"/api/admin/applications/{pid}/review", {"status": "Approved", "identity_checked": 1})[0] == 409


def test_more_information_loop(w):
    email, pid, _ = w.apply(); c = w.client(); c.ok("/api/auth/login", {"email": email, "password": PW})
    assert w.ops.post(f"/api/admin/applications/{pid}/review", {"status": "More Information Required"})[0] == 400
    w.ops.ok(f"/api/admin/applications/{pid}/review", {"status": "More Information Required", "message": "Clear photo please", "note": "secret note"})
    d = c.get("/api/application")[1]
    assert "secret note" not in str(d) and d["application"]["applicant_message"] == "Clear photo please"
    f = {**d["member"], "full_name": "Fixed Name", "reply": "Done"}; f.pop("photo_id")
    c.ok("/api/application", form=f)
    assert c.get("/api/application")[1]["application"]["status"] == "Pending" and c.post("/api/application", form=f)[0] == 409


@pytest.mark.parametrize("bad", [dict(email="nope"), dict(password="short"), dict(privacy="0"), dict(department="X"), dict(photo=(image(), "")), dict(referral="NOPE12"), dict(full_name="")])
def test_registration_rejects(w, bad):
    assert w.client().post("/api/public/register", form=w.form(**bad))[0] in (400, 413)


@pytest.mark.parametrize("field", ["email", "usn", "alias", "aws_email"])
def test_no_duplicate_identity(w, field):
    f = w.form(); keep = f[field]; w.client().ok("/api/public/register", form=f)
    assert w.client().post("/api/public/register", form=w.form(**{field: keep.upper()}))[0] == 409


# --- Referrals ---------------------------------------------------------------
def test_referrals_and_one_time_milestone(w):
    a = w.member(); code = a.get("/api/member/referrals")[1]["member"]["referral_code"]
    pids = [w.apply(referral=code)[1] for _ in range(6)]
    assert w.points(a) == 0  # nothing until approval
    for i, p in enumerate(pids, 1):
        w.approve(p); assert w.points(a) == 50 * i + (150 if i >= 5 else 0)
    d = a.get("/api/member/referrals")[1]
    assert (d["successful"], d["pending"], d["milestone"]) == (6, 0, 150)
    email = w.sql("SELECT email FROM members WHERE id=?", a.id)[0]["email"]
    assert w.client().post("/api/public/register", form=w.form(aws_email=email, referral=code))[0] == 400  # self-referral


def test_rejected_referral_gives_nothing(w):
    a = w.member(); code = a.get("/api/member/referrals")[1]["member"]["referral_code"]; pid = w.apply(referral=code)[1]
    w.ops.ok(f"/api/admin/applications/{pid}/review", {"status": "Rejected", "message": "Not a student"})
    assert w.points(a) == 0 and a.get("/api/member/referrals")[1]["history"][0]["status"] == "Rejected"


# --- Points ------------------------------------------------------------------
def test_submission_points_once(w):
    c = w.member(); a = w.activity("Follow official Instagram%"); s = w.submit(c, a)
    assert w.points(c) == 0
    assert c.post("/api/member/submissions", form={"activity_id": a["id"], "evidence": (image(), "x.png")})[0] == 409  # one follow only
    w.ops.ok(f"/api/admin/submissions/{s}/review", {"status": "Approved", "points": 9999})
    assert w.points(c) == 50  # the reviewer cannot raise a fixed value
    assert w.ops.post(f"/api/admin/submissions/{s}/review", {"status": "Approved"})[0] == 409 and w.points(c) == 50
    assert c.get("/api/member/dashboard")[1]["rank"] == 1


def test_simultaneous_reviews_credit_once(w):
    c = w.member(); s = w.submit(c, w.activity("Follow official LinkedIn%")); out = []
    clients = [w.sign_in("ops@test.in") for _ in range(6)]
    ts = [threading.Thread(target=lambda k=k: out.append(k.post(f"/api/admin/submissions/{s}/review", {"status": "Approved"})[0])) for k in clients]
    [t.start() for t in ts]; [t.join() for t in ts]
    assert sorted(out) == [200] + [409] * 5 and w.points(c) == 50


def test_resubmission_and_reused_image(w):
    c = w.member(); a = w.activity("Comment on five%"); s = w.submit(c, a, evidence=(image(5), "a.png"))
    assert w.ops.post(f"/api/admin/submissions/{s}/review", {"status": "Rejected"})[0] == 400  # feedback needed
    assert c.post("/api/member/submissions", form={"activity_id": w.activity("Like an official%")["id"], "evidence": (image(5), "a.png")})[0] == 409
    w.ops.ok(f"/api/admin/submissions/{s}/review", {"status": "Resubmission Required", "feedback": "Blurry"})
    w.submit(c, a); other = w.member(); w.submit(other, a, evidence=(image(5), "a.png"))
    assert any(x["duplicates"] for x in w.ops.get("/api/admin/submissions?status=Pending+Review")[1]["items"])


def test_volunteering_points_set_by_reviewer(w):
    c = w.member(); s = w.submit(c, w.activity("Volunteer for AWS SGAT"), notes="4 hours")
    w.ops.ok(f"/api/admin/submissions/{s}/review", {"status": "Approved", "points": 180}); d = c.get("/api/member/dashboard")[1]
    assert d["total"] == 180 and any(a["created_at"] for a in d["achievements"])


def test_studio_activity_needs_a_design(w):
    c = w.member(); a = w.activity("Share your membership announcement%"); f = {"activity_id": a["id"], "proof_url": "https://instagram.com/p/1"}
    assert c.post("/api/member/submissions", form=f)[0] == 400
    x = c.ok("/api/member/studio/creations", {"template": "proud", "platform": "Instagram", "format": "1080x1920", "background": "aws", "output": "PNG"})["id"]
    assert w.member().post("/api/member/submissions", form={**f, "creation_id": x})[0] == 404  # somebody else's design
    assert c.post("/api/member/submissions", form={**f, "creation_id": x})[0] == 201
    assert c.post("/api/member/studio/creations", {"template": "rank", "platform": "Instagram", "format": "1080x1920", "background": "aws", "output": "PNG"})[0] == 403


def test_leaderboard_ties_and_admin_changes_apply_at_once(w):
    a, b = w.member(), w.member(); act = w.activity("Repost an official club post")
    w.sup.ok("/api/admin/activities", {**act, "points": 45, "eligible_years": ""})
    for c in (b, a):
        w.ops.ok(f"/api/admin/submissions/{w.submit(c, act)}/review", {"status": "Approved"}); time.sleep(1.05)
    clear_cache(); d = w.client().get("/api/public/leaderboard?board=instagram")[1]["items"]
    assert [x["points"] for x in d] == [45, 45] and d[0]["full_name"] == w.sql("SELECT full_name n FROM members WHERE id=?", b.id)[0]["n"]
    assert "email" not in str(d) and w.client().get("/api/public/leaderboard?board=linkedin")[1]["items"] == []


# --- Events ------------------------------------------------------------------
def event(w, **k):
    t = time.time() + 19800; f = lambda x: time.strftime("%Y-%m-%dT%H:%M", time.gmtime(t + x))
    return w.sup.ok("/api/admin/events", form={**dict(title="Cloud 101", type="Technical Workshop", description="Build", starts_at=f(-60), ends_at=f(7200), venue="Lab 1", points="80", status="Published", meeting_link="https://meet.example.com/x"), **k})["id"]


def test_event_check_in(w):
    c, d = w.member(), w.member(); e = event(w, capacity="1")
    c.ok(f"/api/member/events/{e}/register", {}); assert d.post(f"/api/member/events/{e}/register", {})[0] == 409
    assert "meet.example" not in str(w.client().get("/api/public/events")[1]) and "meet.example" in str(c.get("/api/public/events")[1])
    tok = lambda: w.sql("SELECT checkin_token t FROM events WHERE id=?", e)[0]["t"]
    assert c.post("/api/member/checkin", {"token": tok()})[0] == 409
    old = tok(); w.ops.ok(f"/api/admin/events/{e}/checkin", {"open": True}); assert tok() != old
    assert "checkin_token" not in str(w.ops.get("/api/admin/events")[1]) + str(c.get("/api/public/events")[1])
    assert d.post("/api/member/checkin", {"token": tok()})[0] == 409 and c.post("/api/member/checkin", {"token": "bad"})[0] == 404
    assert c.ok("/api/member/checkin", {"token": tok()})["points"] == 80 and c.ok("/api/member/checkin", {"token": tok()})["points"] == 0
    assert w.points(c) == 80 and w.ops.post(f"/api/admin/events/{e}/attendance", {"member_id": c.id})[0] == 409


# --- Rewards -----------------------------------------------------------------
def test_rewards(w):
    a, b = w.member(), w.member()
    w.sup.ok("/api/admin/rewards", {"title": "Sticker", "category": "AWS merchandise and swag", "description": "One", "points_required": 100, "quantity": 1, "is_active": 1})
    assert a.post("/api/member/rewards/1/claim")[0] == 403
    for c in (a, b): w.sup.ok(f"/api/admin/members/{c.id}/adjust", {"points": 120, "reason": "Test", "category": "Community Engagement"})
    out = []; ts = [threading.Thread(target=lambda c=c: out.append(c.post("/api/member/rewards/1/claim")[0])) for c in (a, b)]; [t.start() for t in ts]; [t.join() for t in ts]
    assert sorted(out) == [201, 409]
    assert w.ops.post("/api/admin/claims/1/review", {"status": "Approved"})[0] == 403  # only the Super Admin approves
    i = w.sql("SELECT id FROM reward_claims")[0]["id"]; w.sup.ok(f"/api/admin/claims/{i}/review", {"status": "Approved"}); w.ops.ok(f"/api/admin/claims/{i}/review", {"status": "Distributed"})


# --- Security and privacy ----------------------------------------------------
SUPER = ["/members", "/activities", "/campaigns", "/templates", "/team", "/settings", "/calendar", "/audit", "/admins"]
SHARED = ["/applications", "/submissions", "/events", "/rewards", "/claims", "/announcements", "/messages", "/referrals", "/analytics"]


def test_roles_are_enforced_by_the_server(w):
    m = w.member()
    for u in SUPER + SHARED:
        u = "/api/admin" + u
        assert w.client().get(u)[0] == 401 and m.get(u)[0] == 401 and w.sup.get(u)[0] == 200, u
        assert w.ops.get(u)[0] == (403 if u[10:] in SUPER else 200), u
    i = w.sql("SELECT id FROM admins WHERE role='operational_admin'")[0]["id"]; w.sup.ok(f"/api/admin/admins/{i}", {"permissions": ["audit.view"]})
    ops = w.sign_in("ops@test.in"); assert ops.get("/api/admin/audit")[0] == 200 and ops.get("/api/admin/submissions")[0] == 403


def test_every_admin_route_refuses_strangers(w):
    c = w.client(); n = 0
    for r in w.app.url_map.iter_rules():
        if r.rule.startswith(("/api/admin/", "/api/member/")) and r.endpoint != "admin.login":
            u = re.sub(r"<[^>]+>", "1", r.rule)
            for m in r.methods & {"GET", "POST", "DELETE"}:
                assert c._do(m.lower(), u, {} if m == "POST" else None)[0] == 401, (m, u); n += 1
    assert n > 50


def test_csrf(w):
    c = w.member()
    assert c.post("/api/member/notifications/read", {}, headers={})[0] == 403
    assert c.post("/api/member/notifications/read", {}, headers={**H, "Origin": "https://evil.example"})[0] == 403


def test_uploads_are_checked_and_private(w):
    c, d = w.member(), w.member(); a = w.activity("Like an official%"); f = lambda b, n: c.post("/api/member/submissions", form={"activity_id": a["id"], "evidence": (b, n)})[0]
    import io
    assert f(io.BytesIO(b"<script>alert(1)</script>"), "x.png") == 400 and f(io.BytesIO(b"\x89PNG" + b"0" * (5 * 1024 * 1024 + 9)), "x.png") == 413
    w.submit(c, a); u = "/media/" + w.sql("SELECT evidence_id e FROM submissions")[0]["e"]
    assert c.raw(u).status_code == 200 and w.ops.raw(u).status_code == 200 and d.raw(u).status_code == 404 and w.client().raw(u).status_code == 404
    pid = w.apply()[1]; p = w.sql("SELECT m.photo_id p FROM applications a JOIN members m ON m.id=a.member_id WHERE a.id=?", pid)[0]["p"]; assert w.client().raw("/media/" + p).status_code == 404


def test_verification_shows_no_private_data(w):
    c = w.member(); m = c.get("/api/member/dashboard")[1]["member"]; tok = m["verify_url"].split("q=")[1]; v = w.client()
    d = v.get("/api/public/verify?q=" + tok)[1]
    assert d["valid"] and not {"email", "phone", "usn", "aws_email", "alias"} & set(d) and c.email not in str(d)
    w.sup.ok(f"/api/admin/members/{c.id}/card", {"action": "revoke"}); assert v.get("/api/public/verify?q=" + tok)[1] == {"valid": False, "membership_id": m["membership_id"]}
    w.sup.ok(f"/api/admin/members/{c.id}/card", {"action": "reissue"}); assert v.get("/api/public/verify?q=" + tok)[0] == 404
    assert v.get("/api/public/verify?q=" + m["membership_id"])[1]["valid"]


def test_suspension_and_logout(w):
    c = w.member(); w.sup.ok(f"/api/admin/members/{c.id}/state", {"state": "suspended"})
    assert c.get("/api/member/dashboard")[0] == 401 and w.client().post("/api/auth/login", {"email": c.email, "password": PW})[0] == 403
    d = w.member(); d.ok("/api/auth/logout", {}); assert d.get("/api/member/dashboard")[0] == 401


def test_password_guessing_is_limited(w):
    c = w.member(); g = w.client(); codes = [g.post("/api/auth/login", {"email": c.email, "password": "wrong-wrong-1"})[0] for _ in range(10)]
    assert codes[0] == 401 and codes[-1] == 429 and "$argon2id$" in w.sql("SELECT password_hash h FROM members WHERE id=?", c.id)[0]["h"]


def test_two_step_sign_in(w):
    import base64, hashlib, hmac, struct
    def code(s, t):
        d = hmac.new(base64.b32decode(s + "=" * (-len(s) % 8)), struct.pack(">Q", t), hashlib.sha1).digest(); o = d[-1] & 15; return f"{(struct.unpack('>I', d[o:o + 4])[0] & 0x7fffffff) % 10**6:06}"
    s = w.sup.ok("/api/admin/mfa/start", {})["secret"]; now = int(time.time()) // 30
    assert w.sup.post("/api/admin/mfa/confirm", {"code": "000000"})[0] == 400; w.sup.ok("/api/admin/mfa/confirm", {"code": code(s, now)})
    login = lambda **k: w.client().post("/api/admin/login", {"email": "super@test.in", "password": PW, **k})
    assert login()[1]["code"] == "mfa" and login(code=code(s, now))[0] == 401 and login(code=code(s, now + 1))[0] == 200  # each code works once


def test_one_time_admin_password(w):
    p = w.sup.ok("/api/admin/admins", {"name": "New", "email": "new@test.in"})["password"]; c = w.client(); c.ok("/api/admin/login", {"email": "new@test.in", "password": p})
    assert c.get("/api/admin/submissions")[1]["code"] == "password_change"; c.ok("/api/auth/password", {"current": p, "new": "another-pass-22"}); assert c.get("/api/admin/submissions")[0] == 200


def test_pages_and_private_files(w):
    c = w.client()
    for u in ["/", "/about", "/team", "/join", "/login", "/events", "/resources", "/leaderboard", "/social", "/contact", "/verify", "/status", "/dashboard", "/earn", "/studio", "/referrals", "/rewards", "/card", "/checkin", "/admin", "/teams-archive/"]: assert c.raw(u).status_code == 200, u
    for u in ["/README.md", "/club/db.py", "/data/club.db", "/manage.py", "/_next/../serve.py", "/static/../db.py", "/nope"]: assert c.raw(u).status_code == 404, u
    assert "unsafe-inline" not in c.raw("/login").headers["Content-Security-Policy"].split("script-src")[1].split(";")[0]


def test_admin_content(w):
    s = w.sup; c = w.member()
    s.ok("/api/admin/announcements", {"title": "Hello", "content": "<b>x</b>", "category": "General", "pinned": 1}); s.ok("/api/admin/campaigns", {"title": "Launch", "description": "Post", "platform": "Any", "is_active": 1})
    assert w.client().get("/api/public/overview")[1]["announcements"][0]["title"] == "Hello" and c.get("/api/member/activities")[1]["campaigns"]
    s.ok("/api/admin/settings", {"settings": {"tagline": "New line"}}); assert w.client().get("/api/public/overview")[1]["settings"]["tagline"] == "New line"
    assert s.post("/api/admin/settings", {"settings": {"aws_invite_url": "https://evil.example"}})[0] == 400
    t = s.get("/api/admin/team")[1]["items"][0]; s.ok("/api/admin/team", form={k: v or "" for k, v in {**t, "badge": "Lead", "photo": None}.items()}); assert w.client().get("/s3-assets/data/prod/teams.json")[0] == 200
    e = s.get("/api/admin/calendar")[1]["items"][0]; s.ok("/api/admin/calendar", e); w.client().ok("/api/public/contact", {"name": "A", "email": "a@b.in", "topic": "Hi", "message": "Text"})
    assert s.get("/api/admin/messages")[1]["total"] == 1 and s.get("/api/admin/analytics")[1]["membership"]["active"] == 1 and s.get("/api/admin/audit")[1]["total"] > 5


def test_backup_and_restore(w, tmp_path):
    c = w.member(); f = backup(w.path.parent, tmp_path / "b"); name = w.sql("SELECT full_name n FROM members WHERE id=?", c.id)[0]["n"]
    old = restore(f, tmp_path / "other"); assert old is None
    import sqlite3
    x = sqlite3.connect(tmp_path / "other" / "club.db"); assert x.execute("SELECT full_name FROM members").fetchone()[0] == name; x.close(); assert list((tmp_path / "other" / "uploads").glob("*.jpg"))
    assert restore(f, tmp_path / "other").exists()


def test_600_members(w):
    c = w.member(); t = w.sql("SELECT password_hash h FROM members")[0]["h"]
    from club import db
    k = db.connect(w.path)
    with db.tx(k):
        for i in range(600):
            m = k.execute("INSERT INTO members(full_name,email,password_hash,department,academic_year,usn,phone,referral_code,state,created_at,approved_at) VALUES(?,?,?,?,?,?,'',?,'active',?,?)", (f"Load {i}", f"l{i}@t.in", t, "Computer Science & Engineering", YEARS[0], f"LOAD{i}", f"LOAD{i}", db.now(), db.now())).lastrowid
            k.execute("INSERT INTO aws_identities(member_id,alias,email) VALUES(?,?,?)", (m, f"load{i}", f"la{i}@t.in"))
            for j in range(10): k.execute("INSERT INTO points_transactions(member_id,category,points,description,source,source_id,created_by,created_at) VALUES(?,'Instagram',?,'Load','load',?,'t',?)", (m, 10 + i % 90, j, db.now()))
    k.close(); clear_cache()
    for u in ["/api/public/leaderboard?board=overall", "/api/public/overview", "/api/member/dashboard"]:
        s = time.perf_counter(); assert c.get(u)[0] == 200; assert time.perf_counter() - s < 1, u
    d = c.get("/api/public/leaderboard?board=overall&page=3")[1]; assert d["total"] == 600 and d["items"][0]["rank"] == (d["page"] - 1) * len(d["items"]) + 1
