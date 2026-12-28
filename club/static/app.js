// Shared helpers and page shell. Values placed in html`...` are always escaped.
const ESC = { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" };
class Raw { constructor(s) { this.s = s } toString() { return this.s } }
const put = v => v == null || v === false ? "" : v instanceof Raw ? v.s : Array.isArray(v) ? v.map(put).join("") : String(v).replace(/[&<>"']/g, c => ESC[c]);
export const html = (s, ...v) => new Raw(s.reduce((o, x, i) => o + x + (i < v.length ? put(v[i]) : ""), ""));
export const $ = (q, r = document) => r.querySelector(q);
export const $$ = (q, r = document) => [...r.querySelectorAll(q)];
export const main = $("#main");
export const show = (el, h) => { el.innerHTML = put(h); return el };
export const num = n => Number(n || 0).toLocaleString("en-IN");
export const plural = (n, w, p = w + "s") => `${num(n)} ${n === 1 ? w : p}`;
export const date = s => s ? new Date(s.length === 10 ? s + "T00:00" : s).toLocaleDateString("en-IN", { day: "numeric", month: "short", year: "numeric" }) : "";
export const when = s => new Date(s).toLocaleString("en-IN", { weekday: "short", day: "numeric", month: "short", hour: "numeric", minute: "2-digit" });
export const lines = s => String(s || "").split("\n").map((x, i) => html`${i ? new Raw("<br>") : ""}${x}`);

export async function api(url, o = {}) {
  const opt = { method: o.method || (o.body ? "POST" : "GET"), headers: { "X-Requested-With": "club" }, credentials: "same-origin" };
  if (o.body instanceof FormData) opt.body = o.body;
  else if (o.body) { opt.body = JSON.stringify(o.body); opt.headers["Content-Type"] = "application/json" }
  let r; try { r = await fetch(url, opt) } catch { throw Object.assign(new Error("No connection. Check your internet and try again."), { status: 0 }) }
  if (o.blob && r.ok) return r.blob();
  const d = await r.json().catch(() => ({}));
  if (!r.ok) throw Object.assign(new Error(d.error || "Something went wrong. Please try again."), { status: r.status, code: d.code });
  return d;
}
export function toast(msg, bad) {
  const t = document.createElement("div"); t.className = "toast" + (bad ? " bad" : ""); t.textContent = msg; if (bad) t.setAttribute("role", "alert");
  $("#toasts").append(t); setTimeout(() => t.remove(), 5200);
}
export async function copy(t, msg = "Copied") {
  try { await navigator.clipboard.writeText(t) } catch {
    const a = document.createElement("textarea"); a.value = t; document.body.append(a); a.select(); document.execCommand("copy"); a.remove()
  } toast(msg);
}
export async function busy(btn, fn) {
  if (btn?.disabled) return; if (btn) { btn.disabled = true; btn.setAttribute("aria-busy", "true") }
  try { return await fn() } catch (e) { toast(e.message, true); if (e.status === 401 && document.body.dataset.page !== "admin" && document.body.dataset.page !== "login") location.href = "/login?next=" + encodeURIComponent(location.pathname + location.search) }
  finally { if (btn) { btn.disabled = false; btn.removeAttribute("aria-busy") } }
}
export const onSubmit = (form, fn) => form.addEventListener("submit", e => { e.preventDefault(); busy(e.submitter || $("button[type=submit],button:not([type])", form), () => fn(formData(form), form)) });
// Checkboxes have a hidden "0" before them: keep only the last value of each name.
function formData(form) {
  $$("[data-multi]", form).forEach(b => $("input[type=hidden]", b).value = $$("input:checked", b).map(i => i.value).join(","));
  const fd = new FormData(form); for (const k of new Set(fd.keys())) { const v = fd.getAll(k); if (v.length > 1) fd.set(k, v.at(-1)) } return fd;
}
export const plain = fd => Object.fromEntries([...fd].filter(([, v]) => typeof v === "string"));

export const badge = (t, c = "") => html`<span class="badge ${c}">${t}</span>`;
export const TONE = { "Pending": "amber", "Pending Review": "amber", "Approved": "green", "Active": "green", "active": "green", "Successful": "green", "Distributed": "green", "Published": "green", "Rejected": "red", "suspended": "red", "Revoked": "red", "Cancelled": "red", "More Information Required": "violet", "Resubmission Required": "violet" };
export const status = s => badge(s, TONE[s]);
export const head = (eyebrow, a, b, text, right = "") => html`<div class="head"><div><p class="eyebrow">${eyebrow}</p><h1>${a} <em>${b}</em></h1>${text ? html`<p class="lead">${text}</p>` : ""}</div>${right}</div>`;
export const empty = (t, s = "") => html`<div class="empty"><strong>${t}</strong><span>${s}</span></div>`;
export const avatar = (id, name, cls = "") => id ? html`<img class="avatar ${cls}" src="${String(id).startsWith("/") ? id : "/media/" + id}" alt="" loading="lazy" width="44" height="44">` : html`<span class="avatar ${cls}" aria-hidden="true">${String(name || "?").split(" ").map(x => x[0]).slice(0, 2).join("")}</span>`;
export const pager = d => d.pages > 1 ? html`<nav class="pager" aria-label="Pages"><button class="btn small" data-goto="${d.page - 1}" ${d.page <= 1 ? "disabled" : ""}>Previous</button><span>Page ${d.page} of ${d.pages}</span><button class="btn small" data-goto="${d.page + 1}" ${d.page >= d.pages ? "disabled" : ""}>Next</button></nav>` : "";
/** A list that loads itself, with paging, empty and error states. */
export async function list(el, url, row, none) {
  const load = async page => {
    el.setAttribute("aria-busy", "true");
    try {
      const d = await api(url + (url.includes("?") ? "&" : "?") + "page=" + page);
      if (!d.items.length && page > 1) return load(page - 1);
      show(el, d.items.length ? html`${row(d.items, d)}${pager(d)}` : none);
      $$("[data-goto]", el).forEach(b => b.onclick = () => load(+b.dataset.goto)); el.reload = () => load(page);
    } catch (e) { show(el, html`<div class="empty"><strong>${e.message}</strong><button class="btn small">Try again</button></div>`); $("button", el).onclick = () => load(page) }
    el.removeAttribute("aria-busy");
  }; await load(1);
}
export function dialog(title, content, cls = "") {
  const d = document.createElement("dialog"); d.className = cls; d.setAttribute("aria-label", title);
  show(d, html`<div class="dlg-head"><h2>${title}</h2><button class="x" type="button" aria-label="Close">×</button></div><div class="dlg-body">${content}</div>`);
  document.body.append(d); $(".x", d).onclick = () => d.close(); d.onclick = e => { if (e.target === d) d.close() }; d.onclose = () => d.remove(); d.showModal(); return d;
}
export function field(f, i = "f") {
  const id = i + "-" + f.name, req = f.required ? "required" : "", v = f.value ?? "";
  const control = f.type === "select" ? html`<select id="${id}" name="${f.name}" ${req}>${f.placeholder ? html`<option value="">${f.placeholder}</option>` : ""}${f.options.map(o => { const [a, b] = Array.isArray(o) ? o : [o, o]; return html`<option value="${a}" ${String(a) === String(v) ? "selected" : ""}>${b}</option>` })}</select>`
    : f.type === "textarea" ? html`<textarea id="${id}" name="${f.name}" rows="${f.rows || 3}" maxlength="${f.max || 3000}" ${req}>${v}</textarea>`
    : f.type === "check" ? html`<label class="check"><input type="hidden" name="${f.name}" value="0"><input type="checkbox" id="${id}" name="${f.name}" value="1" ${v ? "checked" : ""}> <span>${f.label}</span></label>`
    : f.type === "multi" ? html`<div class="row" data-multi><input type="hidden" name="${f.name}">${f.options.map(o => html`<label class="check"><input type="checkbox" value="${o}" ${String(v).split(",").includes(o) ? "checked" : ""}> <span>${o}</span></label>`)}</div>`
    : html`<input id="${id}" name="${f.name}" type="${f.type || "text"}" value="${f.type === "file" || f.type === "password" ? "" : v}" ${req} ${f.type === "file" ? new Raw('accept="image/png,image/jpeg,image/webp"') : ""} ${f.min != null ? new Raw(`min="${+f.min}"`) : ""} ${f.max && f.type !== "number" ? new Raw(`maxlength="${+f.max}"`) : ""} ${f.auto ? new Raw(`autocomplete="${put(f.auto)}"`) : ""} ${f.minlength ? new Raw(`minlength="${+f.minlength}"`) : ""} placeholder="${f.placeholder || ""}">`;
  return html`<div class="field ${f.wide ? "wide" : ""}">${f.type === "check" ? "" : html`<label for="${id}">${f.label}${f.required ? html`<i aria-hidden="true"> *</i>` : ""}</label>`}${control}${f.help ? html`<small>${f.help}</small>` : ""}</div>`;
}
export const fields = (fs, id) => html`<div class="fields">${fs.map(f => field(f, id))}</div>`;
export function formDialog(title, fs, send, { button = "Save", intro = "" } = {}) {
  const d = dialog(title, html`${intro ? html`<p class="muted">${intro}</p>` : ""}<form>${fields(fs, "dlg")}<div class="row end"><button class="btn" type="button" data-x>Cancel</button><button class="btn primary" type="submit">${button}</button></div></form>`);
  $("[data-x]", d).onclick = () => d.close(); onSubmit($("form", d), async fd => { if (await send(fd) !== false) d.close() }); return d;
}
export const confirmBox = (title, text, button = "Confirm") => new Promise(res => {
  const d = dialog(title, html`<p>${text}</p><div class="row end"><button class="btn" data-n>Cancel</button><button class="btn danger" data-y>${button}</button></div>`); let ok = false;
  $("[data-n]", d).onclick = () => d.close(); $("[data-y]", d).onclick = () => { ok = true; d.close() }; d.addEventListener("close", () => res(ok));
});
export const overview = () => overview.p ??= api("/api/public/overview");
export const go = url => location.href = url;

// --- Shell -------------------------------------------------------------------
export let who = { kind: null };
const LINKS = [["/", "Home"], ["/about", "About"], ["/team", "Team"], ["/events", "Events"], ["/leaderboard", "Leaderboard"], ["/resources", "Resources"], ["/contact", "Contact"]];
const PORTAL = [["/dashboard", "Dashboard"], ["/earn", "Earn"], ["/studio", "Studio"], ["/referrals", "Referrals"], ["/rewards", "Rewards"], ["/card", "Card"], ["/events", "Events"], ["/leaderboard", "Leaderboard"]];
async function shell() {
  who = await api("/api/public/me").catch(() => who);
  const portal = who.kind === "member" && who.state === "active", links = portal ? PORTAL : LINKS, here = location.pathname.replace(/\/$/, "") || "/";
  show($("#nav"), html`<nav class="pill" aria-label="Main"><a class="brand" href="/" aria-label="AWS Student Builder Club at SGBIT, home"><img src="/sbg-logo.svg" alt="" width="28" height="28"></a>
    <div class="links" id="links">${links.map(([u, t]) => html`<a href="${u}" ${u === here ? new Raw('aria-current="page"') : ""}>${t}</a>`)}</div>
    <div class="cta">${who.kind === "admin" ? html`<a class="btn small primary" href="/admin">Admin</a>` : who.kind === "member" ? html`<a class="btn small" href="/dashboard#notifications" aria-label="${who.unread || 0} unread notifications">${who.unread ? html`<b class="dot">${who.unread}</b>` : ""}Alerts</a><button class="btn small" id="out">Log out</button>` : html`<a class="btn small" href="/login">Log in</a><a class="btn small primary" href="/join">Join Us</a>`}
    <button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="links"><i></i><i></i></button></div></nav>`);
  $(".burger").onclick = e => { const o = $("#links").classList.toggle("open"); e.currentTarget.setAttribute("aria-expanded", o) };
  $("#out")?.addEventListener("click", async () => { await api("/api/auth/logout", { method: "POST" }); go("/") });
  overview().then(o => show($("#foot"), html`<div class="wrap foot"><div><img src="/sbg-logo.svg" alt="" width="34" height="34"><p><strong>${o.settings.club_name}</strong><br>${o.settings.address}</p><p class="mono">${o.settings.tagline}</p></div>
    <div><h2>Club</h2><a href="/about">About Us</a><a href="/team">Our Team</a><a href="/events">Events &amp; Workshops</a><a href="/resources">AWS Resources</a></div>
    <div><h2>Community</h2><a href="/join">Join the Community</a><a href="/leaderboard">Leaderboard</a><a href="/social">Social Media</a><a href="/verify">Verify a card</a></div>
    <div><h2>Connect</h2><a href="${o.social.instagram.url}" target="_blank" rel="noopener">Instagram</a><a href="${o.social.linkedin.url}" target="_blank" rel="noopener">LinkedIn</a><a href="mailto:${o.settings.contact_email}">Email</a><a href="/admin">Admin</a></div></div>`)).catch(() => {});
}
const page = document.body.dataset.page, MOD = { dashboard: "member", earn: "member", referrals: "member", rewards: "member", card: "member", checkin: "member", studio: "studio", admin: "admin" };
(async () => {
  await shell();
  try {
    const m = await import(`/static/${MOD[page] || "public"}.js`);
    await (m[page] || m.notfound)();
  } catch (e) {
    if (e.status === 401) return go("/login?next=" + encodeURIComponent(location.pathname + location.search));
    if (e.status === 403 && who.kind === "member" && who.state !== "active") return go("/status");
    console.error(e); show(main, html`<div class="wrap">${empty(e.message, "Reload the page to try again.")}</div>`);
  }
  main.classList.add("ready");
})();
