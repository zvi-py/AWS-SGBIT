import { $, $$, api, avatar, badge, busy, copy, date, dialog, empty, field, fields, go, head, html, lines, list, main, num, onSubmit, overview, plain, plural, show, status, toast, when, who } from "./app.js";
import { builderHubHtml } from "./builder_hub.js";
import { blob, download } from "./draw.js";
import { cyberMembershipCard, mountAnimatedCyberCard, teamToCardMember } from "./hitech_id.js";
const ext = 'target="_blank" rel="noopener"';

export const teamCard = t => html`<article class="card person"><div class="photo">${t.photo ? html`<img src="${t.photo}" alt="${t.name}" loading="lazy">` : avatar(null, t.name, "big")}<span class="tag">${t.badge}</span></div><div class="in"><h3>${t.name}</h3><p class="mono">${t.designation}</p><p>${lines(t.intro)}</p><p class="muted small">${lines(t.responsibilities)}</p>
  <div class="row">${[["linkedin", "LinkedIn"], ["instagram", "Instagram"], ["github", "GitHub"]].filter(([k]) => t[k]).map(([k, n]) => html`<a class="btn small" href="${t[k]}" target="_blank" rel="noopener" aria-label="${t.name} on ${n}">${n}</a>`)}<button type="button" class="btn small primary" data-tid="${t.id}">Digital ID</button></div></div></article>`;

function openTeamCard(t) {
  const m = teamToCardMember(t);
  const d = dialog(`${t.name} — Digital Builder Pass`, html`<div class="dlg-pass"><div id="tm-dlg-cv"></div><div class="row center"><button type="button" class="btn primary" id="tm-dl">Download card</button><button type="button" class="btn" id="tm-cp">Copy verification link</button><a class="btn" href="/verify?q=${m.membership_id}">Verify ID</a></div></div>`);
  mountAnimatedCyberCard($("#tm-dlg-cv", d), m, { interactive: true });
  $("#tm-dl", d).onclick = e => busy(e.target, async () => download(await blob(await cyberMembershipCard(m, 1.5)), `${m.membership_id}.png`));
  $("#tm-cp", d).onclick = () => copy(m.verify_url, "Verification link copied");
}

function wireTeamCards(items, root = main) {
  $$("[data-tid]", root).forEach(b => {
    const t = items.find(x => x.id === +b.dataset.tid);
    if (t) b.onclick = () => openTeamCard(t);
  });
}
export const annCard = a => html`<article class="card in"><div class="row">${a.pinned ? badge("Pinned", "amber") : ""}${badge(a.category)}<span class="muted small">${date(a.created_at)}</span></div><h3>${a.title}</h3><p>${lines(a.content)}</p><p class="muted small">${a.published_by}</p></article>`;
export const eventCard = e => html`<article class="card event"><img src="${e.cover_id ? "/media/" + e.cover_id : "/static/cover.svg"}" alt="" loading="lazy"><div class="in"><div class="row">${badge(e.type)}${e.points ? badge(`+${e.points} points`, "green") : ""}</div><h3>${e.title}</h3><p class="mono">${when(e.starts_at)}<br>${e.venue}</p><p>${lines(e.description)}</p>${e.registration_info ? html`<p class="muted small">${lines(e.registration_info)}</p>` : ""}
  <p class="muted small">${num(e.registered)}${e.capacity ? ` of ${num(e.capacity)} places taken` : " registered"}</p>${e.meeting_link ? html`<p><a class="link" href="${e.meeting_link}" target="_blank" rel="noopener">Open meeting link</a></p>` : ""}<div class="row" data-act="${e.id}"></div></div></article>`;

export async function about() {
  const o = await overview(), s = o.settings;
  show(main, html`<div class="wrap">${head("Who are we", "ABOUT", "US", s.about_intro)}
   <div class="grid four"><div class="card in"><h2 class="h3">Our mission</h2><p>${s.mission}</p></div><div class="card in"><h2 class="h3">Our vision</h2><p>${s.vision}</p></div><div class="card in"><h2 class="h3">Our objectives</h2><ul>${s.objectives.split("\n").map(x => html`<li>${x}</li>`)}</ul></div><div class="card in"><h2 class="h3">Established</h2><p><strong class="big">${s.established}</strong><br>${s.institution}</p></div></div>
   <section><h2>What we <em>do</em></h2><div class="grid three">${[["Workshops and events", "Learn by building, with check-in at every session.", "/events"], ["Share & Earn Studio", "Create your own club posts and Stories.", "/studio"], ["Volunteering", "Help at club activities, including AWS SGAT.", "/events"]].map(([a, b, u]) => html`<a class="card in hover" href="${u}"><h3>${a}</h3><p>${b}</p></a>`)}</div></section>
   <section><h2>Core <em>team</em></h2><div class="grid three">${o.team.map(teamCard)}</div></section></div>`);
  wireTeamCards(o.team, main);
}
export async function team() {
  const o = await overview();
  show(main, html`<div class="wrap">${head("Leadership", "OUR", "TEAM", "Meet the students who run the AWS Student Builder Club at SGBIT.")}
    <div class="grid three">${o.team.map(teamCard)}</div>
    <section class="team-id-sec">
      <div class="row between"><div><p class="eyebrow">Digital Builder Passes</p><h2>Core Team <em>ID Cards</em></h2></div><p class="muted small">Interactive 3D Cyber Passes with QR verification.</p></div>
      <div class="grid three">${o.team.map(t => {
        const cid = t.membership_id || `SGBIT-AWS-TEAM-${String(t.id).padStart(2, "0")}`;
        return html`<article class="card team-pass-card"><div class="team-pass-canvas" id="team-pass-${t.id}"></div><div class="team-pass-foot"><span class="mono small">${cid}</span><div class="row"><button type="button" class="btn small primary" data-tdl="${t.id}">Download</button><a class="btn small" href="/verify?q=${cid}">Verify</a></div></div></article>`;
      })}</div>
    </section></div>`);
  wireTeamCards(o.team, main);
  o.team.forEach(t => {
    const m = teamToCardMember(t), slot = $(`#team-pass-${t.id}`, main);
    if (slot) mountAnimatedCyberCard(slot, m, { interactive: true });
    const dl = $(`[data-tdl="${t.id}"]`, main);
    if (dl) dl.onclick = e => busy(e.target, async () => download(await blob(await cyberMembershipCard(m, 1.5)), `${m.membership_id}.png`));
  });
}
export async function events() {
  show(main, html`<div class="wrap">${head("Community gatherings", "EVENTS &", "WORKSHOPS", "Register here, then check in at the venue. Points are added only after your attendance is verified.")}
   <div class="tabs" role="group" aria-label="Show">${[["", "Upcoming"], ["type=Technical+Workshop", "Workshops"], ["type=AWS+SGAT+Volunteering", "AWS SGAT"], ["type=Club+Campaign", "Campaigns"], ["when=past", "Past"]].map(([q, t], i) => html`<button data-q="${q}" aria-pressed="${!i}">${t}</button>`)}</div><div id="ev"></div></div>`);
  const el = $("#ev"), load = async q => {
    const past = q.includes("past");
    await list(el, "/api/public/events?" + q, items => { queueMicrotask(() => wire(items, past)); return html`<div class="grid three">${items.map(eventCard)}</div>` }, empty(past ? "No past events yet" : "Nothing scheduled here yet", past ? "" : "New events appear here as soon as they are published."));
  };
  const wire = (items, past) => items.forEach(e => {
    const box = $(`[data-act="${e.id}"]`, el); if (!box) return;
    const full = e.capacity && e.registered >= e.capacity;
    show(box, e.my_attendance ? badge("Attended", "green") : past ? badge("Finished") : who.kind !== "member" ? html`<a class="btn small primary" href="/login?next=/events">Log in to register</a>` : e.my_registration ? html`${badge("Registered", "green")}<button class="btn small">Cancel</button>` : full ? badge("Full", "red") : html`<button class="btn small primary">Register</button>`);
    const b = $("button", box); if (b) b.onclick = () => busy(b, async () => { toast((await api(`/api/member/events/${e.id}/register`, { method: e.my_registration ? "DELETE" : "POST" })).message); el.reload() });
  });
  $$(".tabs button").forEach(b => b.onclick = () => { $$(".tabs button").forEach(x => x.setAttribute("aria-pressed", x === b)); load(b.dataset.q) }); await load("");
}
export async function resources() {
  const s = (await overview()).settings;
  const R = [["AWS Builder Center", "Your builder profile, articles and community spaces.", "https://builder.aws.com/"], ["AWS Events", "Official events, online and in person.", "https://aws.amazon.com/events/"], ["AWS Workshops", "Guided, hands-on labs from AWS teams.", "https://workshops.aws/"], ["AWS Skill Builder", "Official training, with many free courses.", "https://skillbuilder.aws/"], ["AWS Documentation", "Guides and references for every service.", "https://docs.aws.amazon.com/"], ["AWS Architecture Center", "Reference designs and good practice.", "https://aws.amazon.com/architecture/"]];
  show(main, html`<div class="wrap">${head("Learn and build", "AWS", "RESOURCES", "Official AWS places to learn, practise and meet other builders.")}
  <div class="card in split"><div><h2 class="h3">New to AWS Builder Center?</h2><p>Use the club invitation to create your account, then register with the club.</p><div class="row"><a class="btn primary" href="${s.aws_invite_url}" target="_blank" rel="noopener">Open club invitation</a><a class="btn" href="/join">Join the club</a></div></div><img class="qr" src="/qr/invite.png" alt="QR code for the AWS Builder Center invitation" width="150" height="150"></div>
  <div class="grid three">${R.map(([a, b, u]) => html`<a class="card in hover" href="${u}" target="_blank" rel="noopener"><h3>${a} ↗</h3><p>${b}</p></a>`)}</div>${builderHubHtml()}<p class="muted">Club points are for activities that support the club. Finishing courses on other AWS sites does not add points.</p></div>`);
}
export async function leaderboard() {
  const B = [["overall", "Overall"], ["monthly", "This month"], ["instagram", "Instagram"], ["linkedin", "LinkedIn"], ["referrals", "Referrals"], ["volunteering", "Volunteering"], ["events", "Events"]];
  show(main, html`<div class="wrap">${head("Live rankings", "CLUB", "LEADERBOARD", "Ranked by approved points. In a tie, whoever reached the score first is placed higher.")}<div class="tabs" role="group" aria-label="Leaderboard">${B.map(([k, t], i) => html`<button data-b="${k}" aria-pressed="${!i}">${t}</button>`)}</div><div id="me"></div><div id="lb"></div></div>`);
  const load = b => list($("#lb"), "/api/public/leaderboard?board=" + b, (items, d) => {
    show($("#me"), d.me ? html`<div class="card in you"><span>Your rank</span><strong>#${d.me.rank}</strong><span>${plural(d.me.points, "point")}</span></div>` : "");
    return html`<div class="table"><table><thead><tr><th>Rank</th><th>Member</th><th class="opt">Department</th><th class="opt">Badges</th><th class="r">Points</th></tr></thead><tbody>${items.map(r => html`<tr class="${r.rank <= 10 ? "top" : ""} ${r.me ? "mine" : ""}"><td><b class="rank">${r.rank}</b></td><td><span class="name">${avatar(r.photo_id, r.full_name)}${r.full_name}${r.me ? " (you)" : ""}</span></td><td class="opt">${r.department}</td><td class="opt">${r.badges.slice(-3).map(x => badge(x))}</td><td class="r"><strong>${num(r.points)}</strong></td></tr>`)}</tbody></table></div>`
  }, empty("No points here yet", "Members appear once their first activity is approved."));
  $$(".tabs button").forEach(b => b.onclick = () => { $$(".tabs button").forEach(x => x.setAttribute("aria-pressed", x === b)); show($("#me"), ""); load(b.dataset.b) }); await load("overall");
}
export async function social() {
  const o = await overview();
  show(main, html`<div class="wrap">${head("Official channels", "SOCIAL", "MEDIA", "Follow the club and share what you are building.")}<div class="grid two">${[["Instagram", o.social.instagram, "Stories, campaigns and event highlights."], ["LinkedIn", o.social.linkedin, "Announcements and member achievements."]].map(([n, s, t]) => html`<article class="card in"><h2 class="h3">${n}</h2><p class="mono">${s.handle}</p><p>${t}</p><div class="row"><a class="btn primary" href="${s.url}" target="_blank" rel="noopener">Open ${n}</a><a class="btn" href="/earn">Submit follow proof</a></div></article>`)}</div>
  <div class="card in"><h2 class="h3">How follow points work</h2><p>Follow the page, then upload a screenshot in Earn Points. An administrator checks it by hand. Opening the page or uploading an image does not add points by itself, and each follow counts once.</p></div></div>`);
}
export async function contact() {
  const s = (await overview()).settings;
  show(main, html`<div class="wrap">${head("Get in touch", "CONTACT", "US", "Ask about membership, events or working with the club.")}<div class="grid two"><form class="card in">${fields([{ name: "name", label: "Your name", required: 1, max: 120, auto: "name" }, { name: "email", label: "Your email", type: "email", required: 1, auto: "email" }, { name: "topic", label: "Topic", type: "select", options: ["General Inquiry", "Membership & Join", "Events & Workshops", "Sponsorship"], wide: 1 }, { name: "message", label: "Message", type: "textarea", rows: 5, required: 1, wide: 1, max: 4000 }])}<button class="btn primary" type="submit">Send message</button></form>
  <div class="card in"><h2 class="h3">Find us</h2><p>${s.address}</p><p><a class="link" href="mailto:${s.contact_email}">${s.contact_email}</a></p><div class="row"><a class="btn small" href="https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(s.address)}" target="_blank" rel="noopener">Open in Google Maps</a><a class="btn small" href="/#contact">See the campus map</a></div></div></div><section><h2>Announcements</h2><div id="ann"></div></section></div>`);
  onSubmit($("form", main), async (fd, f) => { toast((await api("/api/public/contact", { body: plain(fd) })).message); f.reset() });
  await list($("#ann"), "/api/public/announcements", i => html`<div class="grid two">${i.map(annCard)}</div>`, empty("No announcements yet"));
}
export async function login() {
  const next = new URLSearchParams(location.search).get("next") || "", safe = /^\/(?![\/\\])/.test(next) ? next : "";
  if (who.kind === "member") return go(who.state === "active" ? safe || "/dashboard" : "/status");
  show(main, html`<div class="wrap narrow">${head("Member portal", "WELCOME", "BACK", "Use the password you made when you joined the club.")}<form class="card in">${fields([{ name: "email", label: "Email", type: "email", required: 1, auto: "username", wide: 1 }, { name: "password", label: "Club password", type: "password", required: 1, auto: "current-password", wide: 1 }])}<button class="btn primary block" type="submit">Log in</button><p class="muted small">New here? <a class="link" href="/join">Join the community</a>. Forgotten password? Ask the Super Admin to reset it. Never enter your AWS or social media password here.</p></form></div>`);
  onSubmit($("form", main), async fd => { const r = await api("/api/auth/login", { body: plain(fd) }); go(r.redirect === "/dashboard" && safe ? safe : r.redirect) });
}
const memberFields = (o, m = {}) => [{ name: "full_name", label: "Full name", required: 1, value: m.full_name, auto: "name", max: 100 }, ...(m.email ? [] : [{ name: "email", label: "Email for club login", type: "email", required: 1, auto: "email" }]),
  { name: "alias", label: "AWS Builder username or alias", required: 1, value: m.alias, max: 60 }, { name: "aws_email", label: "AWS-registered email", type: "email", required: 1, value: m.aws_email },
  { name: "department", label: "Department", type: "select", options: o.departments, placeholder: "Choose department", required: 1, value: m.department }, { name: "academic_year", label: "Academic year", type: "select", options: o.years, placeholder: "Choose year", required: 1, value: m.academic_year },
  { name: "usn", label: "USN", required: 1, value: m.usn, max: 20 }, { name: "phone", label: "Phone (optional)", type: "tel", value: m.phone, auto: "tel" }];
export async function join() {
  const o = await overview(), ref = new URLSearchParams(location.search).get("ref") || "";
  show(main, html`<div class="wrap mid">${head("Membership", "JOIN THE", "COMMUNITY", "Do you already have an AWS Builder account?")}
  <div class="grid two pick" role="radiogroup" aria-label="Do you have an AWS Builder account?"><label class="card in hover"><input type="radio" name="pick" value="new" checked><strong>No, I need one</strong><span>Create it with the club invitation first.</span></label><label class="card in hover"><input type="radio" name="pick" value="existing"><strong>Yes, I have one</strong><span>Go straight to the form.</span></label></div>
  <div class="card in split" id="invite"><div><h2 class="h3">1. Create your AWS Builder account</h2><p>Open the invitation or scan the code. When your account is ready, come back and fill in the form below.</p><a class="btn primary" href="${o.settings.aws_invite_url}" target="_blank" rel="noopener">Open AWS Builder invitation</a></div><img class="qr" src="/qr/invite.png" alt="QR code for the AWS Builder invitation" width="150" height="150"></div>
  <form class="card in"><h2 class="h3">Membership application</h2>${fields([...memberFields(o), { name: "password", label: "Create a club password", type: "password", required: 1, minlength: 10, auto: "new-password", help: "At least 10 characters. Do not use your AWS, Instagram or LinkedIn password." }, { name: "referral", label: "Referral code (optional)", value: ref, max: 20 }, { name: "photo", label: "Profile photograph", type: "file", required: 1, wide: 1, help: "JPG, PNG or WebP, up to 5 MB. This appears on your membership card." },
    { name: "privacy", type: "check", wide: 1, label: "I agree that the club may use these details to manage my membership. My name, photo and department may appear on the leaderboard and when my card is verified." }, { name: "email_consent", type: "check", wide: 1, label: "Email me club updates (optional)" }])}<button class="btn primary" type="submit">Submit application</button> <a class="link small" href="/status">Check an application</a></form></div>`);
  const flow = () => $("[name=pick]:checked").value, sync = () => $("#invite").hidden = flow() !== "new"; $$("[name=pick]").forEach(x => x.onchange = sync);
  onSubmit($("form", main), async fd => {
    fd.append("flow", flow()); const r = await api("/api/public/register", { body: fd });
    show(main, html`<div class="wrap narrow">${head("Application received", "YOU'RE", "IN THE QUEUE", "The club team will check your details and AWS Builder identity.")}<div class="card in"><p>Your reference</p><p class="ref">${r.reference}</p><p>Keep it. You need it, with your email, to check your status. You can also log in with your club password.</p><div class="row"><button class="btn primary" id="cp">Copy reference</button><a class="btn" href="/status">Check status</a></div></div></div>`);
    $("#cp").onclick = () => copy(r.reference); scrollTo(0, 0);
  });
}
export async function status_() {
  if (who.kind === "member") {
    const d = await api("/api/application"), a = d.application;
    show(main, html`<div class="wrap mid">${head("Membership", "APPLICATION", "STATUS", "")}<div class="card in"><div class="row">${status(a.status)}<span class="mono">${a.reference}</span></div><p>${a.applicant_message ? lines(a.applicant_message) : a.status === "Pending" ? "An administrator will review your application." : a.status === "Approved" ? "Your membership is active." : ""}</p>${a.status === "Approved" ? html`<a class="btn primary" href="/dashboard">Open dashboard</a>` : ""}</div>
    ${a.status === "More Information Required" ? html`<form class="card in"><h2 class="h3">Update your application</h2>${fields([...memberFields(d, d.member), { name: "photo", label: "New photograph (optional)", type: "file" }, { name: "reply", label: "Reply to the club team", type: "textarea", wide: 1, max: 1000 }])}<button class="btn primary" type="submit">Send again</button></form>` : ""}
    <div class="card in"><h2 class="h3">History</h2><ol class="timeline">${d.history.filter(x => x.action !== "Note added").map(x => html`<li><strong>${x.action}</strong> <span class="muted small">${date(x.created_at)}</span>${x.message ? html`<p>${lines(x.message)}</p>` : ""}</li>`)}</ol></div></div>`);
    const f = $("form", main); if (f) onSubmit(f, async fd => { toast((await api("/api/application", { body: fd })).message); setTimeout(() => location.reload(), 900) }); return;
  }
  show(main, html`<div class="wrap narrow">${head("Membership", "APPLICATION", "STATUS", "Use the email and reference from your application.")}<form class="card in">${fields([{ name: "email", label: "Email", type: "email", required: 1, wide: 1 }, { name: "reference", label: "Reference", placeholder: "APP-XXXXXXXX", required: 1, wide: 1, max: 20 }])}<button class="btn primary" type="submit">Check status</button></form><div id="res"></div></div>`);
  onSubmit($("form", main), async fd => { const a = await api("/api/public/status", { body: plain(fd) }); show($("#res"), html`<div class="card in">${status(a.status)}<p>${a.applicant_message ? lines(a.applicant_message) : ""}</p><p class="muted small">Updated ${date(a.updated_at)}</p>${a.status === "Approved" || a.status === "More Information Required" ? html`<a class="btn primary" href="/login">Log in to continue</a>` : ""}</div>`) });
}
export { status_ as status };
export async function verify() {
  const q = new URLSearchParams(location.search).get("q") || "";
  show(main, html`<div class="wrap narrow">${head("Membership card", "VERIFY A", "CARD", "Scan the QR code on a card, or type its membership ID.")}<form class="card in">${fields([{ name: "q", label: "Membership ID", placeholder: "SGBIT-AWS-2027-XXXXXX", required: 1, wide: 1, value: q.startsWith("SGBIT") ? q : "" }])}<button class="btn primary" type="submit">Verify</button></form><div id="res" aria-live="polite"></div></div>`);
  const run = async v => { try {
    const m = await api("/api/public/verify?q=" + encodeURIComponent(v));
    show($("#res"), m.valid ? html`<div class="card in good"><div class="row">${badge("Valid membership", "green")}${status(m.status)}</div><div class="row big-row">${avatar(m.photo_id, m.full_name, "big")}<div><h2 class="h3">${m.full_name}</h2><p class="mono">${m.membership_id}</p><p>${m.department}, ${m.academic_year}<br><span class="muted">Issued ${date(m.issued_at)}</span></p></div></div><p class="muted small">This is a club membership card. It is not an AWS certification or credential.</p></div>` : html`<div class="card in bad">${badge("Not valid", "red")}<p>Card ${m.membership_id} is no longer active.</p></div>`);
  } catch (e) { show($("#res"), html`<div class="card in bad">${badge("Not verified", "red")}<p>${e.message}</p></div>`) } };
  onSubmit($("form", main), fd => run(fd.get("q"))); if (q) await run(q);
}
export function notfound() { show(main, html`<div class="wrap narrow">${head("404", "PAGE NOT", "FOUND", "This page does not exist or has moved.")}<a class="btn primary" href="/">Go home</a></div>`) }
