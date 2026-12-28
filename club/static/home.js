// Adds live club sections and working links to the original homepage, after its own scripts have finished starting.
(() => {
  const $ = (q, r = document) => r.querySelector(q), esc = v => String(v ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" })[c]);
  const n = v => Number(v || 0).toLocaleString("en-IN"), day = s => new Date(s).toLocaleString("en-IN", { day: "numeric", month: "short", hour: "numeric", minute: "2-digit" });
  const get = u => fetch(u, { credentials: "same-origin" }).then(r => r.ok ? r.json() : Promise.reject(new Error(r.status)));
  const make = (id, h) => { const e = document.createElement("section"); e.id = id; e.className = "sg"; e.innerHTML = `<div class="sg-w">${h}</div>`; return e };
  let hero, live, who = {}, o;
  const portal = () => who.kind === "admin" ? ["/admin", "Admin"] : who.kind === "member" ? ["/dashboard", "Dashboard"] : ["/login", "Log in"];
  const build = () => {
    const s = o.settings, t = o.stats, words = s.hero_headline.split(" ");
    hero = make("club-intro", `<p class="sg-tag">${esc(s.club_name)}</p><h2>${words.map((w, i) => i === words.length - 1 ? `<em>${esc(w)}</em>` : esc(w)).join(" ")}</h2><p class="sg-lead">${esc(s.hero_copy)}</p><p class="sg-tag">${esc(s.tagline)}</p>
      <div class="sg-row"><a class="sg-btn p" href="/join">Join the Community</a><a class="sg-btn" href="/about">Explore the Club</a><a class="sg-btn" href="${portal()[0]}">${who.kind ? esc(portal()[1]) : "Member Login"}</a></div>
      <div class="sg-stats">${[[t.members, "Active members"], [t.events, "Events conducted"], [t.points, "Points awarded"], [t.workshops, "Workshops held"]].map(([v, l]) => `<div class="sg-card"><b>${n(v)}</b><span>${l}</span></div>`).join("")}</div>`);
    const li = (a, none, f) => a.length ? a.map(f).join("") : `<p class="sg-small">${none}</p>`;
    live = make("club-live", `<h2>Happening <em>now</em></h2><div class="sg-grid">
      <div class="sg-card"><h3>Upcoming events</h3>${li(o.events, "No events scheduled yet.", e => `<div class="sg-li"><strong>${esc(e.title)}</strong><span class="sg-small">${day(e.starts_at)}</span></div>`)}<div class="sg-row"><a class="sg-more" href="/events">Events and workshops →</a></div></div>
      <div class="sg-card"><h3>Leaderboard</h3>${li(o.leaders, "The first approved points will appear here.", (m, i) => `<div class="sg-li"><strong>${m.rank || i + 1}. ${esc(m.full_name)}</strong><span>${n(m.points)}</span></div>`)}<div class="sg-row"><a class="sg-more" href="/leaderboard">Full leaderboard →</a></div></div>
      <div class="sg-card"><h3>Community highlights</h3>${li(o.highlights, "Member achievements will appear here.", h => `<div class="sg-li"><strong>${esc(h.full_name)}</strong><span class="sg-small">${esc(h.achievement)}</span></div>`)}${o.announcements.slice(0, 2).map(a => `<div class="sg-li"><strong>${esc(a.title)}</strong><span class="sg-small">${esc(a.category)}</span></div>`).join("")}<div class="sg-row"><a class="sg-more" href="/contact">Announcements →</a></div></div></div>`);
  };
  const link = (a, url) => { if (a && a.getAttribute("href") !== url) { a.setAttribute("href", url); a.removeAttribute("target") } };
  const apply = () => {
    const nav = $(".nuAbfa_desktopNav"), team = $("#team"), about = $("#about");
    if (about && !hero.isConnected) about.before(hero); if (team && !live.isConnected) team.after(live);
    if (nav && !$(".sg-login", nav)) { const a = document.createElement("a"); a.className = "nuAbfa_navLink sg-login"; [a.href, a.textContent] = portal(); nav.append(a) }
    document.querySelectorAll('a[href*="inviteId="]').forEach(a => link(a, "/join"));
    document.querySelectorAll('a[href="/certificate-verification"],a[href="/certificate-verification/"]').forEach(a => { link(a, "/verify"); const s = [...a.childNodes].find(x => x.nodeType === 3 && x.data.trim()) || $("span", a)?.firstChild; if (s && /certificate/i.test(s.data)) s.data = "VERIFY MEMBERSHIP" });
    document.querySelectorAll('a[href*="instagram.com/"]').forEach(a => { if (/aws\.sgbit/.test(a.href)) a.href = o.social.instagram.url });
    document.querySelectorAll('a[href*="linkedin.com/company/"]').forEach(a => { if (a.href !== o.social.linkedin.url) a.href = o.social.linkedin.url });
  };
  // The original contact form opened the visitor's email app. Send the message to the club instead.
  document.addEventListener("submit", async e => {
    const f = e.target, v = id => $("#contact-" + id, f)?.value.trim() || ""; if (!$("#contact-first-name", f)) return;
    e.preventDefault(); e.stopImmediatePropagation();
    const b = $("button[type=submit]", f), m = $(".sg-msg", f) || f.appendChild(Object.assign(document.createElement("p"), { className: "sg-msg" })); m.setAttribute("role", "status"); m.className = "sg-msg";
    const topic = $('[aria-checked="true"],[aria-pressed="true"]', f)?.textContent.trim() || "General Inquiry";
    b.disabled = true; m.textContent = "Sending…";
    try { const r = await fetch("/api/public/contact", { method: "POST", credentials: "same-origin", headers: { "Content-Type": "application/json", "X-Requested-With": "club" }, body: JSON.stringify({ name: `${v("first-name")} ${v("last-name")}`.trim(), email: v("email"), topic, message: v("message") }) }), d = await r.json(); if (!r.ok) throw new Error(d.error); m.textContent = d.message; $("#contact-message", f).value = "" }
    catch (x) { m.classList.add("bad"); m.textContent = x.message || "The message was not sent. Please try again." } finally { b.disabled = false }
  }, true);
  const home = location.pathname === "/";
  Promise.all([get("/api/public/overview"), get("/api/public/me").catch(() => ({}))]).then(([a, b]) => {
    o = a; who = b; build(); if (!home) { hero = live = document.body }
    // Wait until the original page has started; adding elements earlier would break it.
    const ready = () => { const el = $("header.nuAbfa_navWrapper a"); return el && Object.keys(el).some(k => k.startsWith("__react")) };
    let tries = 0; const start = () => { if (!ready() && ++tries < 60) return setTimeout(start, 200); setTimeout(() => { apply(); setInterval(apply, 1000) }, 400) }; start();
  }).catch(() => {});
})();
