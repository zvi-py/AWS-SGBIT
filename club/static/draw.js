// Canvas drawing shared by the membership card and the studio. Verified details are always drawn from the account.
export const F = "Grotesk", M = "JBMono";
const cache = {};
export const img = src => cache[src] ??= new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = () => { delete cache[src]; no(new Error("An image could not be loaded.")) }; i.src = src });
export const fonts = () => Promise.all([document.fonts.load(`700 40px ${F}`), document.fonts.load(`600 40px ${F}`), document.fonts.load(`500 30px ${M}`)]);
export function text(c, s, x, y, size, { font = F, weight = 700, color = "#fff", align = "left", max, spacing = 0, min = 12 } = {}) {
  c.letterSpacing = spacing + "px"; do { c.font = `${weight} ${size}px ${font}, sans-serif` } while (max && c.measureText(s).width > max && --size > min);
  c.fillStyle = color; c.textAlign = align; c.textBaseline = "alphabetic"; c.fillText(s, x, y, max); c.letterSpacing = "0px"; return size;
}
/** Same number of lines, but of similar length, so no word is left alone on the last line. */
function balance(c, s, max, best) {
  for (let m = max * .96; best.length > 1 && m > max * .4; m *= .96) {
    const out = [""]; for (const w of s.split(" ")) { const t = (out.at(-1) + " " + w).trim(); if (c.measureText(t).width <= m || !out.at(-1)) out[out.length - 1] = t; else out.push(w) }
    if (out.length > best.length || out.some(l => c.measureText(l).width > m)) break; best = out;
  } return best;
}
export function wrap(c, s, size, max, lines, weight = 700) {
  for (; size > 14; size -= 2) {
    c.font = `${weight} ${size}px ${F}, sans-serif`; const out = [""];
    for (const w of s.split(" ")) { const t = (out.at(-1) + " " + w).trim(); if (c.measureText(t).width <= max || !out.at(-1)) out[out.length - 1] = t; else out.push(w) }
    if (out.length <= lines && out.every(l => c.measureText(l).width <= max)) return [size, balance(c, s, max, out)];
  } return [14, [s]];
}
export const rr = (c, x, y, w, h, r) => { c.beginPath(); c.roundRect(x, y, w, h, r) };
export function cover(c, i, x, y, w, h) { const s = Math.max(w / i.width, h / i.height); c.drawImage(i, x + (w - i.width * s) / 2, y + (h - i.height * s) / 2, i.width * s, i.height * s) }
export async function membershipCard(m) {
  await fonts(); const c = Object.assign(document.createElement("canvas"), { width: 1600, height: 1000 }), x = c.getContext("2d");
  const [photo, logo, aws, qr] = await Promise.all([m.photo_id ? img("/media/" + m.photo_id) : null, img("/sbg-logo.svg"), img("/aws-logo.svg"), img("/api/member/card-qr.png")]);
  rr(x, 0, 0, 1600, 1000, 48); x.clip(); x.fillStyle = "#0a0a0a"; x.fillRect(0, 0, 1600, 1000);
  for (const [a, b, r, col] of [[0, 1000, 900, "rgba(0,230,118,.26)"], [1600, 0, 900, "rgba(255,153,0,.24)"]]) { const g = x.createRadialGradient(a, b, 0, a, b, r); g.addColorStop(0, col); g.addColorStop(1, "transparent"); x.fillStyle = g; x.fillRect(0, 0, 1600, 1000) }
  x.strokeStyle = "rgba(255,255,255,.05)"; for (let i = 0; i < 1600; i += 50) { x.beginPath(); x.moveTo(i, 0); x.lineTo(i, 1000); x.moveTo(0, i); x.lineTo(1600, i); x.stroke() }
  x.drawImage(logo, 70, 62, 84, 84); text(x, "AWS STUDENT BUILDER CLUB", 180, 100, 38); text(x, "S.G. Balekundri Institute of Technology (SGBIT)", 180, 142, 26, { weight: 500, color: "rgba(255,255,255,.75)" });
  x.drawImage(aws, 1400, 70, 126, 126 * aws.height / aws.width);
  x.save(); rr(x, 70, 230, 400, 480, 28); x.clip(); x.fillStyle = "#16201a"; x.fillRect(70, 230, 400, 480); if (photo) cover(x, photo, 70, 230, 400, 480); x.restore(); x.strokeStyle = "#00e676"; x.lineWidth = 4; rr(x, 70, 230, 400, 480, 28); x.stroke();
  text(x, "CLUB MEMBERSHIP CARD", 530, 270, 26, { font: M, color: "#00e676", weight: 600 }); text(x, m.full_name, 530, 350, 72, { max: 990 }); text(x, "@" + m.alias, 530, 402, 32, { font: M, weight: 500, color: "#ff9900", max: 640 });
  const f = (l, v, a, b, w) => { text(x, l, a, b, 22, { weight: 500, color: "rgba(255,255,255,.62)" }); text(x, v, a, b + 38, 32, { max: w, weight: 600 }) };
  f("Membership ID", m.membership_id, 530, 470, 640); f("Department", m.department, 530, 570, 640); f("Academic year", m.academic_year, 530, 670, 300); f("Status", m.card_status, 860, 670, 300);
  x.fillStyle = "#fff"; rr(x, 1230, 440, 290, 290, 22); x.fill(); x.drawImage(qr, 1240, 450, 270, 270); text(x, "Scan to verify", 1375, 770, 24, { align: "center", weight: 500, color: "rgba(255,255,255,.75)" });
  x.fillStyle = "rgba(0,0,0,.5)"; x.fillRect(0, 860, 1600, 140); text(x, "Learn. Build. Grow. Connect.", 70, 940, 32, { color: "#00e676" }); text(x, "Club membership card. Not an official AWS certification or credential.", 1530, 938, 24, { align: "right", weight: 500, color: "rgba(255,255,255,.8)" }); return c;
}
export const blob = (c, type = "image/png") => new Promise((ok, no) => c.toBlob(b => b ? ok(b) : no(new Error("The image could not be created.")), type));
export function download(b, name) { const a = document.createElement("a"); a.href = URL.createObjectURL(b); a.download = name; document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 30000) }
