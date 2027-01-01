import { $, $$, api, badge, busy, copy, date, dialog, empty, head, html, main, show, toast } from "./app.js";
import { F, M, blob, cover, download, fonts, img, membershipCard, rr, text, wrap } from "./draw.js";
import { drawCyberPass } from "./hitech_id.js";

// --- 8 backgrounds. t is seconds; every loop repeats after LOOP seconds. ------------------------
const LOOP = 6, TAU = Math.PI * 2, rnd = i => { const s = Math.sin(i * 127.1 + 311.7) * 43758.5453; return s - Math.floor(s) }, wave = (t, k = 1, p = 0) => Math.sin(TAU * (t / LOOP) * k + p);
const fill = (c, w, h, a) => { const g = c.createLinearGradient(0, 0, w, h); a.forEach((x, i) => g.addColorStop(i / (a.length - 1), x)); c.fillStyle = g; c.fillRect(0, 0, w, h) };
const glow = (c, w, h, x, y, r, col) => { const g = c.createRadialGradient(x, y, 0, x, y, r); g.addColorStop(0, col); g.addColorStop(1, "transparent"); c.fillStyle = g; c.fillRect(0, 0, w, h) };
const grid = (c, w, h, s, col, off = 0) => { c.strokeStyle = col; c.lineWidth = 1.5; c.beginPath(); for (let x = off % s; x < w; x += s) { c.moveTo(x, 0); c.lineTo(x, h) } for (let y = off % s; y < h; y += s) { c.moveTo(0, y); c.lineTo(w, y) } c.stroke() };
const cube = (c, x, y, s, a) => { const p = [[0, -1], [.87, -.5], [.87, .5], [0, 1], [-.87, .5], [-.87, -.5]].map(([i, j]) => [x + i * s, y + j * s]), f = (k, col) => { c.beginPath(); k.forEach((q, i) => c[i ? "lineTo" : "moveTo"](...(q < 0 ? [x, y] : p[q]))); c.closePath(); c.fillStyle = col; c.fill() }; f([0, 1, -1, 5], `rgba(255,190,80,${a})`); f([5, -1, 3, 4], `rgba(200,95,0,${a})`); f([1, 2, 3, -1], `rgba(120,52,0,${a})`) };
// Soft glows look the same when drawn small and enlarged, and are several times faster that way.
const soft = f => { const s = document.createElement("canvas"); return (c, w, h, t) => { s.width = w >> 3; s.height = h >> 3; f(s.getContext("2d"), s.width, s.height, t); c.imageSmoothingQuality = "medium"; c.drawImage(s, 0, 0, w, h) } };
const BG = {
  aws: ["Orange & black", soft((c, w, h, t) => { fill(c, w, h, ["#050505", "#150c02", "#050505"]); glow(c, w, h, w * (.8 + .06 * wave(t)), h * .1, h * .62, "rgba(255,153,0,.62)"); glow(c, w, h, 0, h * (.95 + .04 * wave(t)), h * .4, "rgba(255,90,0,.3)") })],
  dark: ["Dark digital", (c, w, h, t) => { fill(c, w, h, ["#05080c", "#0b1420", "#05080c"]); const s = Math.round(w / 18); grid(c, w, h, s, "rgba(90,170,255,.1)"); for (let i = 0; i < 34; i++) { const y = (rnd(i + 50) * h + t / LOOP * h * (1 + i % 2)) % (h + 120) - 120, x = Math.floor(rnd(i) * 18) * s, g = c.createLinearGradient(0, y, 0, y + 120); g.addColorStop(0, "transparent"); g.addColorStop(1, "rgba(0,230,118,.75)"); c.fillStyle = g; c.fillRect(x - 1, y, 3, 120) } }],
  neon: ["Neon tech", (c, w, h, t) => { fill(c, w, h, ["#0b0214", "#12031f", "#020d0d"]); c.save(); c.globalCompositeOperation = "lighter"; ["#fc4c88", "#b050fc", "#00e676"].forEach((col, i) => { c.strokeStyle = col; for (const [lw, a] of [[22, .12], [4, .85]]) { c.lineWidth = lw; c.globalAlpha = a; c.beginPath(); for (let x = -20; x <= w + 20; x += 20) { const y = h * (.2 + i * .3) + Math.sin(x / w * 6 + i * 2) * h * .06 + wave(t, 1, i + x / w * 3) * h * .025; c[x < 0 ? "moveTo" : "lineTo"](x, y) } c.stroke() } }); c.restore() }],
  gradient: ["Premium gradient", soft((c, w, h, t) => { fill(c, w, h, ["#190b2e", "#4a1636", "#8a3a08"]); glow(c, w, h, w * (.25 + .12 * wave(t)), h * .75, h * .5, "rgba(176,80,252,.5)"); glow(c, w, h, w * .9, h * (.25 + .08 * wave(t, 1, 2)), h * .5, "rgba(255,153,0,.55)"); c.fillStyle = "rgba(0,0,0,.28)"; c.fillRect(0, 0, w, h) })],
  abstract: ["Abstract 3D", (c, w, h, t) => { fill(c, w, h, ["#0a0a0a", "#1c1206"]); const m = Math.min(w, h); [[.88, .13, .2], [.08, .28, .11], [.95, .56, .12], [.1, .84, .2], [.72, .95, .13], [.42, .05, .08]].forEach(([x, y, s], i) => cube(c, x * w, y * h + wave(t, 1, i) * m * .02, s * m, .6)); c.fillStyle = "rgba(0,0,0,.3)"; c.fillRect(0, 0, w, h) }],
  minimal: ["Minimal", (c, w, h, t) => { c.fillStyle = "#0e0f11"; c.fillRect(0, 0, w, h); const p = w * .035; c.strokeStyle = "rgba(255,255,255,.2)"; c.lineWidth = 2; c.strokeRect(p, p, w - 2 * p, h - 2 * p); c.fillStyle = "#00e676"; c.fillRect(p, p, (w - 2 * p) * (.3 + .1 * wave(t)), 8) }],
  particles: ["Particles", (c, w, h, t) => { fill(c, w, h, ["#04100a", "#0a0a0a", "#160d02"]); const P = [...Array(64)].map((_, i) => [(rnd(i) + .05 * wave(t, 1, i)) * w, (rnd(i + 99) + .05 * wave(t, 1, i * 2)) * h]); c.lineWidth = 1.4; P.forEach((a, i) => P.slice(i + 1).forEach(b => { const d = Math.hypot(a[0] - b[0], a[1] - b[1]), m = w * .16; if (d < m) { c.strokeStyle = `rgba(0,230,118,${.32 * (1 - d / m)})`; c.beginPath(); c.moveTo(...a); c.lineTo(...b); c.stroke() } })); P.forEach((a, i) => { c.fillStyle = i % 4 ? "#00e676" : "#ff9900"; c.globalAlpha = .8; c.beginPath(); c.arc(...a, 3 + rnd(i + 7) * 5, 0, TAU); c.fill() }); c.globalAlpha = 1 }],
  geometric: ["Geometric", (c, w, h, t) => { c.fillStyle = "#0a0a0a"; c.fillRect(0, 0, w, h); const s = Math.max(w, h) / 10, C = ["#ff9900", "#00e676", "#b050fc", "#fc4c88", "#17181b"]; for (let y = 0, i = 0; y < h; y += s) for (let x = 0; x < w; x += s, i++) { const edge = Math.max(Math.abs(x + s / 2 - w / 2) / (w / 2), Math.abs(y + s / 2 - h / 2) / (h / 2)); if (edge < .72 || rnd(i) < .3) continue; c.globalAlpha = .3 + .12 * wave(t, 1, i); c.fillStyle = C[Math.floor(rnd(i + 5) * 5)]; c.beginPath(); rnd(i + 9) > .5 ? c.rect(x, y, s, s) : c.arc(x, y, s, 0, Math.PI / 2); c.lineTo(x, y); c.fill() } c.globalAlpha = 1 }],
};
// --- 14 designs: photo shape, side, and a motif drawn around the photo -----------------------------
const poly = (c, x, y, r, n, a = -Math.PI / 2) => { c.beginPath(); for (let i = 0; i < n; i++) c[i ? "lineTo" : "moveTo"](x + Math.cos(a + i * TAU / n) * r, y + Math.sin(a + i * TAU / n) * r); c.closePath() };
const SHAPE = { circle: (c, x, y, r) => { c.beginPath(); c.arc(x, y, r, 0, TAU) }, hex: (c, x, y, r) => poly(c, x, y, r * 1.08, 6), square: (c, x, y, r) => rr(c, x - r, y - r, 2 * r, 2 * r, r * .18), arch: (c, x, y, r) => rr(c, x - r * .85, y - r, r * 1.7, 2 * r, [r * .85, r * .85, r * .12, r * .12]), diamond: (c, x, y, r) => poly(c, x, y, r * 1.2, 4), oct: (c, x, y, r) => poly(c, x, y, r * 1.06, 8, Math.PI / 8) };
const star = (c, x, y, r) => { c.beginPath(); for (let i = 0; i < 10; i++) { const q = i % 2 ? r * .45 : r, a = -Math.PI / 2 + i * Math.PI / 5; c[i ? "lineTo" : "moveTo"](x + Math.cos(a) * q, y + Math.sin(a) * q) } c.closePath(); c.fill() };
const MOTIF = {
  rings: (c, x, y, r, t) => { for (let i = 1; i < 4; i++) { c.globalAlpha = .55 / i; c.lineWidth = r * .025; c.beginPath(); c.arc(x, y, r * (1.1 + i * .13), TAU * t / LOOP + i, TAU * t / LOOP + i + 4.6); c.stroke() } },
  seal: (c, x, y, r, t) => { c.lineWidth = r * .05; for (let i = 0; i < 48; i++) { const a = i * TAU / 48 + TAU * t / LOOP / 48; c.beginPath(); c.moveTo(x + Math.cos(a) * r * 1.12, y + Math.sin(a) * r * 1.12); c.lineTo(x + Math.cos(a) * r * 1.22, y + Math.sin(a) * r * 1.22); c.stroke() } },
  bubbles: (c, x, y, r, t) => { for (let i = 0; i < 9; i++) { const a = i * TAU / 9 + .3; c.globalAlpha = .35 + .3 * rnd(i); c.beginPath(); c.arc(x + Math.cos(a) * r * 1.35, y + Math.sin(a) * r * 1.35 + wave(t, 1, i) * r * .05, r * (.06 + .1 * rnd(i + 3)), 0, TAU); c.fill() } },
  beam: (c, x, y, r) => { const g = c.createLinearGradient(0, y - r * 2.2, 0, y + r * 1.3); g.addColorStop(0, "transparent"); g.addColorStop(1, c.fillStyle); c.globalAlpha = .32; c.fillStyle = g; c.beginPath(); c.moveTo(x - r * .2, y - r * 2.2); c.lineTo(x + r * .2, y - r * 2.2); c.lineTo(x + r * 1.7, y + r * 1.25); c.lineTo(x - r * 1.7, y + r * 1.25); c.fill() },
  arrows: (c, x, y, r, t) => { c.lineWidth = r * .07; for (const s of [-1, 1]) for (let i = 0; i < 3; i++) { c.globalAlpha = .3 + .35 * (1 + wave(t, 2, -i)) / 2; const q = x + s * r * (1.65 - i * .17); c.beginPath(); c.moveTo(q, y - r * .2); c.lineTo(q - s * r * .13, y); c.lineTo(q, y + r * .2); c.stroke() } },
  calendar: (c, x, y, r) => { c.lineWidth = r * .04; rr(c, x - r * 1.18, y - r * 1.18, r * 2.36, r * 2.36, r * .2); c.stroke(); for (const s of [-.6, .6]) { rr(c, x + s * r - r * .06, y - r * 1.36, r * .12, r * .34, r * .06); c.fill() } },
  heart: (c, x, y, r, t) => { const k = 1 + .02 * wave(t, 2); c.lineWidth = r * .05; c.beginPath(); for (let a = 0; a <= TAU + .05; a += .05) { const p = 16 * Math.sin(a) ** 3, q = -(13 * Math.cos(a) - 5 * Math.cos(2 * a) - 2 * Math.cos(3 * a) - Math.cos(4 * a)); c[a ? "lineTo" : "moveTo"](x + p * r * .1 * k, y + (q - 2.6) * r * .094 * k) } c.stroke() },
  burst: (c, x, y, r, t) => { for (let i = 0; i < 16; i++) { const a = i * TAU / 16; c.globalAlpha = .7; c.lineWidth = r * .035; c.beginPath(); c.moveTo(x + Math.cos(a) * r * 1.18, y + Math.sin(a) * r * 1.18); c.lineTo(x + Math.cos(a) * r * (1.34 + .08 * wave(t, 2, i)), y + Math.sin(a) * r * (1.34 + .08 * wave(t, 2, i))); c.stroke() } },
  crown: (c, x, y, r, t) => { const b = y - r * 1.08 + wave(t) * r * .02; c.beginPath(); [[-.55, 0], [-.62, -.42], [-.28, -.2], [0, -.55], [.28, -.2], [.62, -.42], [.55, 0]].forEach(([i, j], k) => c[k ? "lineTo" : "moveTo"](x + i * r, b + j * r)); c.fill() },
  podium: (c, x, y, r) => { [[-1.6, .5], [.9, .32], [-.75, .9]].forEach(([i, k], n) => { c.globalAlpha = n === 2 ? .3 : .18; c.fillRect(x + i * r, y + r * 1.25 - k * r, r * (n === 2 ? 1.5 : .72), k * r) }) },
  waves: (c, x, y, r, t) => { c.lineWidth = r * .04; for (const s of [0, Math.PI]) for (let i = 1; i < 4; i++) { c.globalAlpha = .25 + .5 * (1 + wave(t, 2, -i)) / 2; c.beginPath(); c.arc(x, y, r * (1.05 + i * .2), s - .5, s + .5); c.stroke() } },
  steps: (c, x, y, r, t) => { for (let i = 0; i < 6; i++) { c.globalAlpha = .3 + i * .1; const k = .2 + i * .18; c.fillRect(x - r * 1.65 + i * r * .56, y + r * 1.25 - k * r, r * .46, k * r) } },
  code: (c, x, y, r) => { text(c, "{", x - r * 1.45, y + r * .55, r * 1.5, { color: c.fillStyle, align: "center", weight: 500 }); text(c, "}", x + r * 1.45, y + r * .55, r * 1.5, { color: c.fillStyle, align: "center", weight: 500 }) },
  confetti: (c, x, y, r, t) => { const C = ["#ff9900", "#00e676", "#b050fc", "#fc4c88", "#fff"]; for (let i = 0; i < 46; i++) { c.save(); c.translate(x + (rnd(i) - .5) * r * 3.6, y + ((rnd(i + 20) + t / LOOP) % 1 - .5) * r * 3); c.rotate(rnd(i) * 6 + TAU * t / LOOP); c.fillStyle = C[i % 5]; c.fillRect(-r * .04, -r * .02, r * .08, r * .04); c.restore() } },
};
const LOOK = { proud: ["circle", "rings"], official: ["square", "seal"], welcome: ["circle", "bubbles"], spotlight: ["arch", "beam"], join: ["hex", "arrows"], event: ["square", "calendar"], sgat: ["circle", "heart"], achievement: ["oct", "burst"], top: ["circle", "crown"], rank: ["hex", "podium"], campaign: ["diamond", "waves"], milestone: ["arch", "steps"], workshop: ["oct", "code"], celebrate: ["circle", "confetti"] };
const FORMATS = [["1080x1920", "Instagram Story", "Instagram"], ["1080x1080", "Square post", "LinkedIn"], ["1200x627", "Landscape post", "LinkedIn"], ["1080x1350", "Portrait post", "LinkedIn"]];
const ease = x => 1 - (1 - Math.min(1, Math.max(0, x))) ** 3;

/** Draws one frame. still = finished layout; otherwise the entrance animation plays from t = 0. */
export function render(c, w, h, s, a, t, still) {
  const T = s.tpl, col = T.accent, land = w > h, m = s.member, pad = w * (land ? .05 : .08), fx = s.fx, tall = h / w > 1.5;
  const [shape, motif] = LOOK[T.key], step = i => still ? 1 : ease((t - i * .28) / .8);
  const at = (i, dy, f) => { const p = step(i); c.save(); c.globalAlpha = p; c.translate(0, (1 - p) * dy); f(); c.restore() };
  c.clearRect(0, 0, w, h); BG[s.bg][1](c, w, h, t);
  if (fx !== "none") { c.save(); if (fx !== "border") for (let i = 0; i < 26; i++) { c.globalAlpha = .25 + .45 * rnd(i); c.fillStyle = i % 3 ? col : "#fff"; c.beginPath(); c.arc(rnd(i + 200) * w, ((rnd(i + 300) - t / LOOP * (1 + i % 2)) % 1 + 1) % 1 * h, 2 + rnd(i) * 5, 0, TAU); c.fill() }
    c.restore(); if (fx !== "particles") { c.save(); c.strokeStyle = col; rr(c, 18, 18, w - 36, h - 36, 34); for (const [lw, al] of [[34, .05], [24, .08], [15, .13], [9, .22], [5, 1]]) { c.lineWidth = lw; c.globalAlpha = al === 1 ? 1 : al * (1 + .5 * wave(t, 2)); c.stroke() } c.restore() } }
  const u = land ? h / 627 : w / 1080, top = tall ? h * .065 : pad, L = 62 * u; // brand bar: AWS logo at top on Insta Story, full header on LinkedIn
  at(0, -20, () => {
    if (tall) {
      const aw = 148 * u, ax = (w - aw) / 2;
      c.drawImage(a.aws, ax, top, aw, aw * a.aws.height / a.aws.width);
      text(c, "DIGITAL BUILDER PASS", w / 2, top + aw * a.aws.height / a.aws.width + 38 * u, 22 * u, { font: M, weight: 600, color: "rgba(255,255,255,.88)", align: "center", spacing: 4 * u });
    } else {
      c.drawImage(a.logo, pad, top, L, L); text(c, "AWS STUDENT BUILDER CLUB", pad + L + 18 * u, top + L * .46, 27 * u, { max: w * .6 }); text(c, "AT SGBIT, BELAGAVI", pad + L + 18 * u, top + L * .94, 20 * u, { font: M, weight: 500, color: "rgba(255,255,255,.8)" }); const aw = 92 * u; c.drawImage(a.aws, w - pad - aw, top + 2, aw, aw * a.aws.height / a.aws.width);
    }
  });
  const left = s.side === "left", px = land ? (left ? w * .24 : w * .76) : s.side === "center" ? w / 2 : left ? w * .34 : w * .66, r = land ? h * .235 : tall ? w * .225 : w * (h > w ? .19 : .145), py = land ? h * .56 : tall ? h * .34 : h > w ? h * .335 : h * .315;
  c.save(); c.globalAlpha = step(1); c.strokeStyle = c.fillStyle = col; if (!s.card) MOTIF[motif](c, px, py, r, t); c.restore();
  if (s.card) {
    const p = step(1), ch = r * (land ? 2.15 : tall ? 2.65 : h > w ? 2.45 : 2.3), cw = ch * (900 / 1280), cx = Math.min(Math.max(px, pad + cw / 2), w - pad - cw / 2);
    c.save(); c.globalAlpha = p;
    drawCyberPass(c, cx, py + (1 - p) * 28, cw * (.75 + .25 * p), ch * (.75 + .25 * p), a, m, still ? 1.5 : t, col);
    c.restore();
  }
  else { const p = step(1), q = r * (.7 + .3 * p); c.save(); c.globalAlpha = p; c.shadowColor = col; c.shadowBlur = 40; c.fillStyle = "#111"; SHAPE[shape](c, px, py, q); c.fill(); c.shadowBlur = 0; c.save(); SHAPE[shape](c, px, py, q); c.clip(); if (a.photo) cover(c, a.photo, px - q * 1.2, py - q * 1.2, q * 2.4, q * 2.4); c.restore(); c.strokeStyle = col; c.lineWidth = 8 * u; SHAPE[shape](c, px, py, q); c.stroke(); c.restore() }
  const tx = land ? (left ? w * .47 : pad) : w / 2, al = land ? "left" : "center", mw = land ? w * .48 : w - pad * 2; let y = land ? h * .3 : tall ? h * .55 : h > w ? h * .575 : h * .535;
  at(2, 30, () => text(c, T.kicker, tx, y, (land ? 25 : tall ? 38 : 30) * u, { color: col, align: al, max: mw, spacing: 3 * u, font: M, weight: 600 }));
  const [hs, ls] = wrap(c, T.headline, (land ? 56 : tall ? 92 : h > w ? 82 : 68) * u, mw, tall ? 3 : 2);
  ls.forEach((l, i) => at(2.6 + i * .5, 40, () => text(c, l, tx, y + hs * 1.1 + i * hs * 1.04, hs, { align: al, max: mw }))); y += hs * 1.1 + (ls.length - 1) * hs * 1.04;
  const sub = s.message || (T.key === "rank" ? `Ranked #${s.rank} with ${s.points} points` : T.subline), [ss, sl] = wrap(c, sub, (land ? 23 : tall ? 36 : 28) * u, mw, 2, 500); at(4, 20, () => sl.forEach((l, i) => text(c, l, tx, y + ss * 1.7 + i * ss * 1.25, ss, { align: al, weight: 500, color: "rgba(255,255,255,.88)", max: mw })));
  const bw = land ? w * .48 : w - pad * 2, bh = (land ? 104 : tall ? 156 : 124) * u, bx = land ? tx : pad, by = land ? h - pad - bh - 42 * u : h - (tall ? h * .135 : pad + 46 * u) - bh; // locked member details
  at(5, 40, () => { c.save(); c.fillStyle = "rgba(0,0,0,.62)"; rr(c, bx, by, bw, bh, 22 * u); c.fill(); c.strokeStyle = "rgba(255,255,255,.28)"; c.lineWidth = 2; c.stroke(); c.restore(); text(c, m.full_name, bx + 28 * u, by + bh * .45, bh * .3, { max: bw - 56 * u }); c.save(); if (fx !== "none") { c.shadowColor = col; c.shadowBlur = 16 + 12 * wave(t, 2) } text(c, m.membership_id, bx + 28 * u, by + bh * .8, bh * .2, { font: M, weight: 600, color: col, max: bw - 56 * u }); c.restore() });
  at(5.6, 10, () => {
    if (tall) {
      text(c, "AWS-SGBIT", w / 2, by + bh + 66 * u, 42 * u, { font: M, weight: 700, color: "#ff9900", align: "center", spacing: 5 * u });
      text(c, "Learn. Build. Grow. Connect.", w / 2, by + bh + 104 * u, 24 * u, { align: "center", weight: 500, color: "rgba(255,255,255,.78)" });
    } else {
      text(c, sub.startsWith("Learn. Build.") ? "S.G. Balekundri Institute of Technology" : "Learn. Build. Grow. Connect.", tx, land ? h - pad : by + bh + 42 * u, (land ? 21 : 25) * u, { align: al, weight: 600, max: mw });
    }
  });
}

export async function studio() {
  const [d] = await Promise.all([api("/api/member/studio"), fonts()]), m = d.member;
  const a = Object.fromEntries(await Promise.all([["logo", "/sbg-logo.svg"], ["aws", "/aws-logo.svg"], ["qr", "/api/member/card-qr.png"], ["photo", m.photo_id && "/media/" + m.photo_id]].map(async ([k, u]) => [k, u ? await img(u) : null])));
  a.card = await membershipCard(m);
  const s = { card: d.templates[0].key === "proud", member: m, tpl: d.templates[0], bg: d.templates[0].background, fmt: "1080x1920", side: "center", fx: "all", message: "", rank: d.rank, points: d.points }; let cap = 0, playing = !matchMedia("(prefers-reduced-motion: reduce)").matches, started = performance.now(), saved = null;
  const seg = (id, label, o) => html`<div class="field"><label for="${id}">${label}</label><select id="${id}">${o.map(([v, t]) => html`<option value="${v}">${t}</option>`)}</select></div>`;
  show(main, html`<div class="wrap">${head("Content creation", "SHARE & EARN", "STUDIO", "Create a club post with your own name and card details, publish it, then submit your proof for points.")}
  <div class="studio"><div class="card in"><h2 class="h3">Template</h2><div class="tpls" role="group" aria-label="Templates">${d.templates.map(t => html`<button data-t="${t.key}" aria-pressed="${t === s.tpl}">${t.name}${t.locked ? html`<small>${t.locked}</small>` : ""}</button>`)}</div>
   <h2 class="h3">Background</h2><div class="bgs" role="group" aria-label="Backgrounds">${Object.entries(BG).map(([k, [n]]) => html`<button data-b="${k}" aria-pressed="${k === s.bg}"><canvas width="120" height="90"></canvas>${n}</button>`)}</div>
   <div class="fields">${seg("fmt", "Format", FORMATS.map(([k, n]) => [k, `${n} (${k.replace("x", " × ")})`]))}${seg("side", "Picture position", [["center", "Centre"], ["left", "Left"], ["right", "Right"]])}${seg("pic", "Show", [["photo", "Profile photo"], ["card", "Digital ID card"]])}${seg("fx", "Effects", [["all", "Glow and particles"], ["border", "Glowing border"], ["particles", "Particles"], ["none", "None"]])}<div class="field"><label for="msg">Your message (optional)</label><input id="msg" maxlength="80" placeholder="Replaces the short line"></div></div>
   <p class="muted small">Your name, membership ID and the club branding are locked.</p>
   <div class="field"><label for="cap">Caption</label><textarea id="cap" rows="4" maxlength="2200">${d.captions[0]}</textarea></div><p class="mono" id="tags">${d.hashtags}</p><div class="row"><button class="btn small" id="cc">Copy Caption</button><button class="btn small" id="ch">Copy Hashtags</button><button class="btn small" id="cn">Generate Another Caption</button></div></div>
  <div class="stage"><canvas id="cv" role="img" aria-label="Live preview of your design"></canvas><div class="row"><button class="btn small" id="pl">Pause</button><button class="btn small" id="re">Replay</button><button class="btn small" id="fs">Full-Screen Preview</button><button class="btn small" id="ga">Generate Another Design</button></div>
   <div class="row"><button class="btn primary" id="sh"></button><button class="btn" id="png">Download PNG</button><button class="btn" id="mp4">Download MP4</button></div><p class="muted small" id="lock" role="status"></p><div id="done"></div></div></div>
  ${d.recent.length ? html`<section><h2>Recent designs</h2><div class="table"><table><thead><tr><th>Template</th><th>Platform</th><th>Size</th><th>Type</th><th>Created</th></tr></thead><tbody>${d.recent.map(r => html`<tr><td>${r.name}</td><td>${r.platform}</td><td>${r.format}</td><td>${r.output}</td><td>${date(r.created_at)}</td></tr>`)}</tbody></table></div></section>` : ""}</div>`);
  const cv = $("#cv"), x = cv.getContext("2d"), size = () => s.fmt.split("x").map(Number), plat = () => FORMATS.find(f => f[0] === s.fmt)[2];
  $$("[data-b] canvas").forEach(c => BG[c.parentElement.dataset.b][1](c.getContext("2d"), 120, 90, 1));
  const frame = () => { if (!cv.isConnected) return; if (playing && !document.hidden) { const [w, h] = size(); render(x, w, h, s, a, ((performance.now() - started) / 1000) % (LOOP * 2)) } requestAnimationFrame(frame) };
  const still = () => { const [w, h] = size(); render(x, w, h, s, a, 1.5, true) };
  const sync = () => { const [w, h] = size(); if (cv.width !== w || cv.height !== h) { cv.width = w; cv.height = h } saved = null; show($("#done"), ""); $$("[data-t]").forEach(b => b.setAttribute("aria-pressed", b.dataset.t === s.tpl.key)); $$("[data-b]").forEach(b => b.setAttribute("aria-pressed", b.dataset.b === s.bg)); $("#sh").textContent = plat() === "Instagram" ? "Share to Instagram Story" : "Share on LinkedIn"; $("#lock").textContent = s.tpl.locked || ""; ["#sh", "#png", "#mp4"].forEach(q => $(q).disabled = !!s.tpl.locked); $("#side").disabled = false; if (!playing) still() };
  const replay = () => { started = performance.now(); playing = true; $("#pl").textContent = "Pause" };
  $$("[data-t]").forEach(b => b.onclick = () => { s.tpl = d.templates.find(t => t.key === b.dataset.t); s.bg = s.tpl.background; s.card = s.tpl.key === "proud"; $("#pic").value = s.card ? "card" : "photo"; sync(); if (playing) replay() }); $$("[data-b]").forEach(b => b.onclick = () => { s.bg = b.dataset.b; sync() });
  for (const [id, k] of [["fmt", "fmt"], ["side", "side"], ["fx", "fx"], ["msg", "message"]]) $("#" + id).oninput = e => { s[k] = e.target.value; sync() };
  $("#pic").value = s.card ? "card" : "photo"; $("#pic").onchange = e => { s.card = e.target.value === "card"; sync() };
  $("#pl").textContent = playing ? "Pause" : "Play"; $("#pl").onclick = () => { playing = !playing; $("#pl").textContent = playing ? "Pause" : "Play"; if (!playing) still() }; $("#re").onclick = replay;
  $("#ga").onclick = () => { const free = d.templates.filter(t => !t.locked && t !== s.tpl), keys = Object.keys(BG).filter(k => k !== s.bg); s.tpl = free[Math.floor(Math.random() * free.length)] || s.tpl; s.bg = keys[Math.floor(Math.random() * keys.length)]; sync() };
  $("#cc").onclick = () => copy($("#cap").value + "\n\n" + d.hashtags, "Caption copied"); $("#ch").onclick = () => copy(d.hashtags, "Hashtags copied"); $("#cn").onclick = () => { cap = (cap + 1) % d.captions.length; $("#cap").value = d.captions[cap] };
  $("#fs").onclick = () => { const [w, h] = size(), c = Object.assign(document.createElement("canvas"), { width: w, height: h }); render(c.getContext("2d"), w, h, s, a, 1.5, true); c.style.cssText = "display:block;margin:auto;max-width:100%;max-height:78dvh"; const q = dialog("Preview", "", "wide"); $(".dlg-body", q).append(c) };
  const picture = () => { const [w, h] = size(), c = Object.assign(document.createElement("canvas"), { width: w, height: h }); render(c.getContext("2d"), w, h, s, a, 1.5, true); return blob(c) };
  const name = ext => `sgbit-${s.tpl.key}-${s.fmt}.${ext}`;
  const record = async output => { saved = (await api("/api/member/studio/creations", { body: { template: s.tpl.key, platform: plat(), format: s.fmt, background: s.bg, caption: $("#cap").value, output } })).id; const key = plat() === "Instagram" ? "ig_membership" : "li_membership"; show($("#done"), html`<div class="card in good"><strong>Design saved to your account</strong><p class="small">Publish it on ${plat()}, then submit your proof.</p><a class="btn small primary" href="/earn?key=${s.tpl.key === "proud" || s.tpl.key === "official" ? key : ""}">Submit proof</a></div>`) };
  $("#png").onclick = e => busy(e.target, async () => { const b = await picture(); await record("PNG"); download(b, name("png")) });
  $("#sh").onclick = e => busy(e.target, async () => {
    const f = new File([await picture()], name("png"), { type: "image/png" }); await record("Share");
    if (navigator.canShare?.({ files: [f] })) { try { await navigator.share({ files: [f], text: $("#cap").value + "\n\n" + d.hashtags }); return } catch (x) { if (x.name === "AbortError") return } }
    await copy($("#cap").value + "\n\n" + d.hashtags, "Caption copied. Your image has been downloaded so you can upload it."); download(f, name("png")); window.open(plat() === "LinkedIn" ? "https://www.linkedin.com/feed/?shareActive=true" : "https://www.instagram.com/", "_blank", "noopener");
  });
  $("#mp4").onclick = e => busy(e.target, async () => {
    const btn = e.target, types = ["video/mp4;codecs=avc1.42E028", "video/mp4;codecs=avc1", "video/webm;codecs=vp9", "video/webm;codecs=vp8", "video/webm"], type = window.MediaRecorder && types.find(t => MediaRecorder.isTypeSupported(t));
    if (!type) throw new Error("This browser cannot record video. Try Chrome or Edge, or download the PNG."); if (!type.includes("mp4") && !d.converter) throw new Error("This browser cannot create MP4 files, and the server converter is not set up. Try the latest Chrome or Edge.");
    const [w, h] = size(), c = Object.assign(document.createElement("canvas"), { width: w, height: h }), k = c.getContext("2d"), rec = new MediaRecorder(c.captureStream(30), { mimeType: type, videoBitsPerSecond: 9e6 }), parts = [], was = playing; playing = false; still(); render(k, w, h, s, a, 0);
    try {
      const end = new Promise((ok, no) => { rec.ondataavailable = v => v.data.size && parts.push(v.data); rec.onstop = ok; rec.onerror = () => no(new Error("Recording failed. Try again.")) }); rec.start(500); const t0 = performance.now();
      await new Promise(ok => { const go = () => { const t = (performance.now() - t0) / 1000; if (t >= LOOP) return ok(); render(k, w, h, s, a, t); btn.textContent = `Recording ${Math.ceil(LOOP - t)}s`; setTimeout(go, 1000 / 30) }; go() }); rec.stop(); await end;
      let b = new Blob(parts, { type: type.split(";")[0] }); if (!type.includes("mp4")) { btn.textContent = "Converting"; const fd = new FormData(); fd.append("video", b, "in.webm"); b = await api("/api/member/studio/convert", { body: fd, blob: true }) }
      await record("MP4"); download(b, name("mp4"));
    } finally { btn.textContent = "Download MP4"; if (was) replay() }
  });
  sync(); if (!playing) still(); frame();
}
