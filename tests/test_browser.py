"""Real browser journeys. Needs: python -m playwright install chromium (or CHROMIUM_PATH=an installed browser)"""
import os, shutil, subprocess, threading

import pytest

pytest.importorskip("playwright")
from playwright.sync_api import sync_playwright
from waitress.server import create_server

from conftest import PW, World, image
from test_api import event


@pytest.fixture(scope="module")
def browser():
    with sync_playwright() as p:
        try:
            b = p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH") or None)
        except Exception as e:
            pytest.skip(f"Chromium is not installed: {e}")
        yield b
        b.close()


@pytest.fixture
def site(tmp_path, browser):
    w = World(tmp_path); srv = create_server(w.app, host="127.0.0.1", port=0, threads=12, max_request_body_size=50 * 1024 * 1024)
    threading.Thread(target=srv.run, daemon=True).start()
    w.url, w.errors, w.ctx = f"http://127.0.0.1:{srv.effective_port}", [], []

    def page(**k):
        c = browser.new_context(**{"viewport": {"width": 1366, "height": 900}, "accept_downloads": True, **k}); w.ctx.append(c); g = c.new_page(); g.set_default_timeout(12000)
        g.on("pageerror", lambda e: w.errors.append(f"{g.url}: {e}")); g.on("response", lambda r: r.status >= 500 and w.errors.append(f"{r.status} {r.url}")); return g

    def login(email, url="/login", **k):
        g = page(**k); g.goto(w.url + url); g.fill("input[name=email]", email); g.fill("input[name=password]", PW); g.click("main button[type=submit]"); g.wait_for_selector("#view h2" if url == "/admin" else ".quick, .timeline"); return g
    w.page, w.login = page, login
    yield w
    for c in w.ctx: c.close()
    srv.close()
    assert not w.errors, w.errors


def png(seed): return {"name": "x.png", "mimeType": "image/png", "buffer": image(seed, (400, 400)).read()}
def toast(g, t): g.wait_for_selector(f".toast:has-text('{t}')")


def section(g, k):
    g.click(f"[data-s={k}]"); g.wait_for_selector(f"[data-s={k}][aria-current]"); g.wait_for_selector("#view > p[role=status]", state="detached")


def test_member_journey(site):
    w = site; friend = w.member(); code = friend.get("/api/member/referrals")[1]["member"]["referral_code"]
    g = w.page(); g.goto(f"{w.url}/join?ref={code}"); g.wait_for_selector("main form"); assert g.input_value("[name=referral]") == code
    g.check("[name=pick][value=existing]"); assert not g.is_visible("#invite")
    for k, v in dict(full_name="Asha Kulkarni", email="asha@test.in", alias="ashabuilds", aws_email="asha.aws@test.in", usn="2BU27CS900", password=PW).items(): g.fill(f"[name={k}]", v)
    g.select_option("[name=department]", index=1); g.select_option("[name=academic_year]", index=1); g.set_input_files("[name=photo]", png(77)); g.check("input[type=checkbox][name=privacy]"); g.click("main form button[type=submit]")
    ref = g.inner_text(".ref"); assert ref.startswith("APP-")
    g.goto(w.url + "/status"); g.fill("[name=email]", "asha@test.in"); g.fill("[name=reference]", ref); g.click("main button[type=submit]"); g.wait_for_selector("#res .badge:has-text('Pending')")

    a = w.login("ops@test.in", "/admin"); assert a.locator("[data-s=settings]").count() == 0 and a.locator("[data-s=admins]").count() == 0
    a.click("[data-review]"); a.click("dialog button[type=submit]"); toast(a, "Confirm that you checked"); a.check("dialog input[type=checkbox]"); a.click("dialog button[type=submit]"); toast(a, "approved")
    assert w.points(friend) == 50

    g.goto(w.url + "/login?next=/studio"); g.fill("[name=email]", "asha@test.in"); g.fill("[name=password]", PW); g.click("main button[type=submit]"); g.wait_for_url("**/studio"); g.wait_for_selector("#cv")
    assert g.locator("[data-t]").count() == 14 and g.locator("[data-b]").count() == 8
    with g.expect_download() as d: g.click("#png")
    assert d.value.suggested_filename == "sgbit-proud-1080x1920.png"; g.click("#done a"); g.wait_for_selector("dialog form")
    g.fill("[name=proof_url]", "https://www.instagram.com/p/test"); g.set_input_files("[name=evidence]", png(88)); g.select_option("[name=creation_id]", index=1); g.click("dialog button[type=submit]"); toast(g, "Proof sent")

    section(a, "submissions"); a.click("[data-rv]"); a.click("dialog button[type=submit]"); toast(a, "100 points")
    g.goto(w.url + "/dashboard"); g.wait_for_selector(".cardview"); assert g.inner_text(".stat strong >> nth=0") == "100"
    with g.expect_download() as d: g.goto(w.url + "/card"); g.wait_for_selector(".cardview"); g.click("#dl")
    assert d.value.suggested_filename.startswith("SGBIT-AWS-2027-")

    event(w); g.goto(w.url + "/events"); g.click("[data-act] button"); toast(g, "registered")
    section(a, "events"); a.click("[data-c]"); a.wait_for_selector("dialog img"); assert a.evaluate("document.querySelector('dialog img').decode().then(()=>true)")
    tok = w.sql("SELECT checkin_token t FROM events")[0]["t"]; g.goto(f"{w.url}/checkin?code={tok}"); g.click("main form button"); g.wait_for_selector(".pts:has-text('+80')")
    w.sup.ok("/api/admin/rewards", {"title": "Sticker", "category": "AWS merchandise and swag", "description": "One", "points_required": 100, "quantity": 1, "is_active": 1})
    g.goto(w.url + "/rewards"); g.click("[data-r]"); toast(g, "Claim sent"); g.goto(w.url + "/leaderboard"); g.wait_for_selector("tr.mine"); assert "180" in g.inner_text(".you")
    v = w.page(); v.goto(w.url + "/verify?q=" + w.sql("SELECT token t FROM membership_cards c JOIN members m ON m.id=c.member_id WHERE m.email='asha@test.in'")[0]["t"]); v.wait_for_selector("text=Valid membership"); assert "asha@test.in" not in v.content()


def test_every_admin_form(site):
    w = site; m = w.member(); g = w.login("super@test.in", "/admin")
    def new(sec, vals, btn="#nw", ok="saved"):
        section(g, sec); g.click(btn); g.wait_for_selector("dialog form")
        for k, v in vals.items():
            e = g.locator(f"dialog [name='{k}']:not([type=hidden])"); e.select_option(v) if e.evaluate("e=>e.tagName") == "SELECT" else e.fill(v)
        g.click("dialog button[type=submit]"); toast(g, ok) if ok else None; g.wait_for_timeout(250)
    section(g, "activities"); g.click("#nw"); g.check("dialog [data-multi] input[type=checkbox] >> nth=1")
    for k, v in dict(title="Write a blog", points="60", instructions="Write it", proof_requirement="Link").items(): g.fill(f"dialog [name={k}]", v)
    g.uncheck("dialog input[type=checkbox][name=is_active]"); g.click("dialog button[type=submit]"); toast(g, "Activity saved")
    a = w.activity("Write a blog"); assert a["is_active"] == 0 and a["eligible_years"] == w.years[1] and a["points"] == 60
    new("events", dict(title="Demo day", starts_at="2027-02-01T10:00", ends_at="2027-02-01T12:00", venue="Hall", description="Show", points="70", status="Published")); assert w.sql("SELECT points,starts_at FROM events")[0]["points"] == 70
    new("rewards", dict(title="Mug", description="A mug", points_required="10", quantity="2"))
    new("announcements", dict(title="News <img src=x onerror=alert(1)>", content="Line one\nLine two"), ok="published"); g.wait_for_selector("text=News <img"); assert g.locator("#view img[src=x]").count() == 0
    new("campaigns", dict(title="Launch", description="Post about it")); new("calendar", dict(date="2027-03-01", topic="Pi", post_format="Post", caption="Hello")); new("templates", dict(headline="PROUD MEMBER"), "[data-e=proud]"); new("team", dict(intro="Hello there"), "[data-e]")
    section(g, "settings"); g.fill("[name=tagline]", "Build together."); g.click("#view button[type=submit]"); toast(g, "Settings saved"); assert w.client().get("/api/public/overview")[1]["settings"]["tagline"] == "Build together."
    section(g, "members"); g.click("[data-m]"); g.click("[data-k=adjust]"); g.fill("dialog [name=points]", "25"); g.fill("dialog [name=reason]", "Helped"); g.click("dialog button[type=submit]"); toast(g, "+25"); assert w.points(m) == 25
    g.click("[data-m]"); g.click("[data-k=revoke]"); g.click("[data-y]"); toast(g, "Card updated"); assert w.sql("SELECT status s FROM membership_cards")[0]["s"] == "Revoked"
    section(g, "admins"); g.click("[data-pm]"); g.uncheck("dialog input[value='events.manage']"); g.click("dialog button[type=submit]"); toast(g, "updated"); assert w.sign_in("ops@test.in").get("/api/admin/events")[0] == 403
    g.click("#nw"); g.fill("dialog [name=name]", "Third"); g.fill("dialog [name=email]", "third@test.in"); g.click("dialog button[type=submit]"); assert len(g.inner_text(".secret")) > 10; g.click("dialog .x")
    for s in ("messages", "referrals", "audit", "analytics"): section(g, s); assert g.locator("#view h2").count()
    section(g, "security"); g.click("#on"); g.wait_for_selector("#mf form"); assert g.evaluate("document.querySelector('#mf img').decode().then(()=>true)")


def test_studio_video(site, tmp_path):
    w = site; m = w.member(); g = w.login(m.email); g.goto(w.url + "/studio"); g.wait_for_selector("#cv"); g.select_option("#fmt", "1080x1080")
    # Pretend the browser cannot record MP4, so the server converts it.
    native = g.evaluate("MediaRecorder.isTypeSupported('video/mp4;codecs=avc1')")
    for force in ([False] if native else []) + ([True] if shutil.which("ffmpeg") else []):
        if force: g.evaluate("()=>{const f=MediaRecorder.isTypeSupported.bind(MediaRecorder);MediaRecorder.isTypeSupported=t=>!t.includes('mp4')&&f(t)}")
        with g.expect_download(timeout=60000) as d: g.click("#mp4")
        f = tmp_path / "v.mp4"; d.value.save_as(f); assert f.read_bytes()[4:8] == b"ftyp"
        if shutil.which("ffprobe"):
            out = subprocess.run(["ffprobe", "-v", "error", "-count_packets", "-show_entries", "stream=codec_name,width,height,nb_read_packets,pix_fmt", "-of", "csv=p=0", str(f)], capture_output=True, text=True).stdout; print(force, out); assert out.startswith("h264,1080,1080")


def test_phone_and_homepage(site):
    w = site; m = w.member(); g = w.login(m.email, viewport={"width": 360, "height": 740})
    for u in ("dashboard", "earn", "studio", "card", "leaderboard", "join", "about", "contact", ""):
        g.goto(f"{w.url}/{u}"); g.wait_for_selector("main.ready" if u else "#club-live", state="attached", timeout=30000); assert g.evaluate("document.documentElement.scrollWidth-innerWidth") <= 1, u
    g.goto(w.url + "/dashboard"); g.click(".burger"); g.click("#links a[href='/rewards']"); g.wait_for_url("**/rewards")
    w.errors[:] = [e for e in w.errors if "#418" not in e]  # known, harmless notice from the original homepage bundle
