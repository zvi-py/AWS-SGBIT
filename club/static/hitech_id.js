// Independent High-Tech Cyber-Metallic Lanyard ID Card & Animated Renderer
import { F, M, cover, fonts, img, rr, text } from "./draw.js";

const TAU = Math.PI * 2;
const wave = (t, k = 1, p = 0) => Math.sin(TAU * (t / 6) * k + p);

function chamfer(c, x, y, w, h, k) {
  c.beginPath();
  c.moveTo(x + k, y);
  c.lineTo(x + w - k, y);
  c.lineTo(x + w, y + k);
  c.lineTo(x + w, y + h - k);
  c.lineTo(x + w - k, y + h);
  c.lineTo(x + k, y + h);
  c.lineTo(x, y + h - k);
  c.lineTo(x, y + k);
  c.closePath();
}

/** Draws the vertical brushed-titanium & smoked cyber-glass lanyard badge inside (cx, cy, bw, bh). */
export function drawCyberPass(c, cx, cy, bw, bh, a, m, t = 0, accent = "#00e676") {
  const s = bw / 900;
  c.save();
  c.translate(cx, cy);

  // Subtle ambient tilt oscillation when animated
  const tilt = t ? Math.sin(TAU * t / 6) * 0.024 : 0;
  c.rotate(tilt);

  const x = -bw / 2;
  const y = -bh / 2 + 128 * s; // generous headroom at top for carabiner & bold metallic keychains
  const cardH = bh - 128 * s;

  // 1. Metallic Lanyard Ring (top center above slot)
  const rx = 0, ry = y - 16 * s;
  c.save();
  c.strokeStyle = "#e2e8f0";
  c.lineWidth = 12 * s;
  c.beginPath();
  c.arc(rx, ry - 64 * s, 42 * s, 0, TAU);
  c.stroke();
  c.strokeStyle = "rgba(255,255,255,.75)";
  c.lineWidth = 4 * s;
  c.beginPath();
  c.arc(rx, ry - 64 * s, 45 * s, Math.PI * 1.1, Math.PI * 1.9);
  c.stroke();
  c.restore();

  // 2. Outer Brushed-Titanium Chamfered Housing
  c.save();
  c.shadowColor = "rgba(0,0,0,.78)";
  c.shadowBlur = 46 * s;
  c.shadowOffsetY = 22 * s;
  chamfer(c, x, y, bw, cardH, 42 * s);
  const shell = c.createLinearGradient(x, y, x + bw, y + cardH);
  shell.addColorStop(0, "#e2e8f0");
  shell.addColorStop(0.24, "#64748b");
  shell.addColorStop(0.5, "#1e293b");
  shell.addColorStop(0.78, "#94a3b8");
  shell.addColorStop(1, "#334155");
  c.fillStyle = shell;
  c.fill();
  c.restore();

  // Inner dark anodized core
  const pad = 20 * s;
  chamfer(c, x + pad, y + pad, bw - pad * 2, cardH - pad * 2, 30 * s);
  const core = c.createLinearGradient(x, y, x, y + cardH);
  core.addColorStop(0, "#10141a");
  core.addColorStop(0.55, "#090b0f");
  core.addColorStop(1, "#131720");
  c.fillStyle = core;
  c.fill();
  c.strokeStyle = "rgba(255,255,255,.26)";
  c.lineWidth = 2 * s;
  c.stroke();

  // Top lanyard punch slot
  c.fillStyle = "#040507";
  rr(c, -86 * s, y + 32 * s, 172 * s, 26 * s, 13 * s);
  c.fill();
  c.strokeStyle = "rgba(255,255,255,.35)";
  c.lineWidth = 2 * s;
  c.stroke();

  // Machined corner rivets
  for (const [rx0, ry0] of [[x + 48 * s, y + 48 * s], [x + bw - 48 * s, y + 48 * s], [x + 48 * s, y + cardH - 48 * s], [x + bw - 48 * s, y + cardH - 48 * s]]) {
    c.fillStyle = "#94a3b8";
    c.beginPath(); c.arc(rx0, ry0, 8 * s, 0, TAU); c.fill();
    c.fillStyle = "#0f172a";
    c.beginPath(); c.arc(rx0, ry0, 3.5 * s, 0, TAU); c.fill();
  }

  // Top header inside badge: #AWS-SGBIT + official AWS logo + status LED
  const topY = y + 96 * s;
  text(c, "#AWS-SGBIT", x + 52 * s, topY, 34 * s, { font: F, weight: 700, color: "#f8fafc" });
  text(c, "DIGITAL BUILDER PASS // 2027", x + 52 * s, topY + 28 * s, 16 * s, { font: M, weight: 600, color: accent });
  if (a.aws) {
    const aw = 96 * s;
    c.drawImage(a.aws, x + bw - 52 * s - aw, topY - 26 * s, aw, aw * a.aws.height / a.aws.width);
  }

  // 3. Portrait Frame with Halftone Dot-Matrix Backdrop & Live Laser Scanner
  const px = x + 52 * s, py = topY + 54 * s, pw = bw - 104 * s, ph = 520 * s;
  c.save();
  chamfer(c, px, py, pw, ph, 20 * s);
  c.clip();
  c.fillStyle = "#0d1117";
  c.fillRect(px, py, pw, ph);

  // Halftone matrix grid behind portrait
  c.fillStyle = "rgba(255,255,255,.11)";
  for (let gx = px + 14 * s; gx < px + pw; gx += 18 * s) {
    for (let gy = py + 14 * s; gy < py + ph; gy += 18 * s) {
      c.beginPath(); c.arc(gx, gy, 1.8 * s, 0, TAU); c.fill();
    }
  }

  if (a.photo) {
    cover(c, a.photo, px, py, pw, ph);
    // Subtle dark gradient vignette at bottom of portrait for sharp HUD readability
    const vg = c.createLinearGradient(0, py + ph * 0.65, 0, py + ph);
    vg.addColorStop(0, "transparent");
    vg.addColorStop(1, "rgba(6,8,12,.78)");
    c.fillStyle = vg;
    c.fillRect(px, py, pw, ph);
  } else {
    text(c, (m.full_name || "A").split(" ").map(z => z[0]).slice(0, 2).join(""), 0, py + ph * 0.56, 130 * s, { align: "center", color: accent });
  }

  // Animated scanner sweep over portrait
  const scanY = py + ((t / 6) % 1) * ph;
  const sg = c.createLinearGradient(0, scanY - 34 * s, 0, scanY + 6 * s);
  sg.addColorStop(0, "transparent");
  sg.addColorStop(1, accent === "#ff9900" ? "rgba(255,153,0,.38)" : "rgba(0,230,118,.38)");
  c.fillStyle = sg;
  c.fillRect(px, scanY - 34 * s, pw, 36 * s);
  c.fillStyle = accent;
  c.fillRect(px, scanY, pw, 2.5 * s);

  // HUD micro badge bottom-left of portrait
  c.fillStyle = "rgba(6,8,12,.82)";
  rr(c, px + 16 * s, py + ph - 50 * s, 210 * s, 34 * s, 8 * s);
  c.fill();
  c.fillStyle = accent;
  c.beginPath(); c.arc(px + 34 * s, py + ph - 33 * s, 5 * s, 0, TAU); c.fill();
  text(c, m.node_label || ((m.card_status || "ACTIVE").toUpperCase() + " NODE"), px + 48 * s, py + ph - 27 * s, 16 * s, { font: M, weight: 700, color: "#fff" });
  c.restore();

  // Portrait frame outline + precision corner brackets
  chamfer(c, px, py, pw, ph, 20 * s);
  c.strokeStyle = "rgba(255,255,255,.35)";
  c.lineWidth = 2 * s;
  c.stroke();

  // 4. Lower High-Tech Identity Telemetry + QR Matrix
  const ty = py + ph + 54 * s;
  const infoW = bw - 104 * s - 220 * s;

  // Name & handle tag
  c.fillStyle = "rgba(255,255,255,.07)";
  rr(c, x + 52 * s, ty - 28 * s, Math.min(infoW, 250 * s), 36 * s, 8 * s);
  c.fill();
  text(c, `@${m.alias}`, x + 68 * s, ty - 4 * s, 20 * s, { font: M, weight: 600, color: "#ff9900", max: 220 * s });

  text(c, m.full_name, x + 52 * s, ty + 60 * s, 50 * s, { font: F, weight: 700, color: "#ffffff", max: infoW });
  text(c, `${m.department} · ${m.academic_year}`, x + 52 * s, ty + 98 * s, 21 * s, { font: F, weight: 500, color: "rgba(255,255,255,.76)", max: infoW });

  // Technical spec readouts
  text(c, "MEMBERSHIP ID", x + 52 * s, ty + 148 * s, 15 * s, { font: M, weight: 600, color: "rgba(255,255,255,.5)" });
  text(c, m.membership_id, x + 52 * s, ty + 178 * s, 25 * s, { font: M, weight: 700, color: accent, max: infoW });

  // Faux barcode / precision tick strip
  const bx = x + 52 * s, by = ty + 206 * s;
  for (let i = 0; i < 36; i++) {
    const wbar = ((i * 7 + 3) % 5 === 0 ? 6 : 2.5) * s;
    c.fillStyle = i % 6 === 0 ? accent : "rgba(255,255,255,.45)";
    c.fillRect(bx + i * 11 * s, by, wbar, 24 * s);
  }

  // Embedded crisp QR block on the right
  if (a.qr) {
    const qsz = 196 * s, qx = x + bw - 52 * s - qsz, qy = ty - 16 * s;
    c.fillStyle = "#ffffff";
    rr(c, qx, qy, qsz, qsz, 16 * s);
    c.fill();
    c.drawImage(a.qr, qx + 10 * s, qy + 10 * s, qsz - 20 * s, qsz - 20 * s);
    text(c, "SCAN TO VERIFY", qx + qsz / 2, qy + qsz + 26 * s, 14 * s, { font: M, weight: 600, color: "rgba(255,255,255,.65)", align: "center" });
  }

  // Bottom disclaimer bar (clipped cleanly inside inner housing, well clear of chamfer corners)
  c.save();
  chamfer(c, x + pad, y + pad, bw - pad * 2, cardH - pad * 2, 30 * s);
  c.clip();
  c.fillStyle = "rgba(0,0,0,.62)";
  c.fillRect(x + pad, y + cardH - 76 * s, bw - pad * 2, 56 * s);
  text(c, "AWS-SGBIT", x + 68 * s, y + cardH - 42 * s, 21 * s, { font: M, weight: 700, color: "#ff9900" });
  text(c, "Club ID • Not an official AWS credential", x + bw - 68 * s, y + cardH - 43 * s, 15.5 * s, { font: F, weight: 500, color: "rgba(255,255,255,.72)", align: "right", max: bw - 290 * s });
  c.restore();

  // Foreground Metallic Keychain Tags & Clasp fanned cleanly from the top ring
  c.save();
  c.shadowColor = "rgba(0,0,0,.62)";
  c.shadowBlur = 18 * s;
  c.shadowOffsetY = 8 * s;

  // Left angled metallic tag: AWS
  c.save();
  c.translate(rx - 72 * s, ry - 52 * s);
  c.rotate(-0.76 + wave(t, 1, 0.4) * 0.035);
  const mg1 = c.createLinearGradient(-26 * s, 0, 26 * s, 126 * s);
  mg1.addColorStop(0, "#f8fafc"); mg1.addColorStop(0.5, "#94a3b8"); mg1.addColorStop(1, "#334155");
  c.fillStyle = mg1;
  rr(c, -26 * s, 0, 52 * s, 122 * s, 14 * s);
  c.fill();
  c.strokeStyle = "rgba(255,255,255,.45)"; c.lineWidth = 2 * s; c.stroke();
  text(c, "AWS", 0, 74 * s, 21 * s, { font: M, weight: 800, color: "#0b0d10", align: "center" });
  c.restore();

  // Right angled metallic tag: SGBIT
  c.save();
  c.translate(rx + 72 * s, ry - 52 * s);
  c.rotate(0.72 - wave(t, 1, 2.2) * 0.035);
  const mg3 = c.createLinearGradient(-26 * s, 0, 26 * s, 126 * s);
  mg3.addColorStop(0, "#f8fafc"); mg3.addColorStop(0.5, "#64748b"); mg3.addColorStop(1, "#1e293b");
  c.fillStyle = mg3;
  rr(c, -26 * s, 0, 52 * s, 122 * s, 14 * s);
  c.fill();
  c.strokeStyle = "rgba(255,255,255,.45)"; c.lineWidth = 2 * s; c.stroke();
  text(c, "SGBIT", 0, 74 * s, 16 * s, { font: M, weight: 800, color: "#0b0d10", align: "center" });
  c.restore();

  // Center dog-tag pill: 2027 CLUB
  c.save();
  c.translate(rx, ry - 56 * s);
  c.rotate(wave(t, 1, 1.4) * 0.02);
  const mg2 = c.createLinearGradient(-28 * s, 0, 28 * s, 102 * s);
  mg2.addColorStop(0, "#ffffff"); mg2.addColorStop(0.55, "#cbd5e1"); mg2.addColorStop(1, "#475569");
  c.fillStyle = mg2;
  rr(c, -28 * s, 0, 56 * s, 100 * s, 26 * s);
  c.fill();
  c.strokeStyle = "#0f172a";
  c.lineWidth = 3 * s;
  c.stroke();
  text(c, "2027", 0, 48 * s, 16 * s, { font: M, weight: 800, color: "#0f172a", align: "center" });
  text(c, "CLUB", 0, 72 * s, 14 * s, { font: M, weight: 800, color: "#fc6000", align: "center" });
  c.restore();

  // Top metallic clasp clamp gripping the slot
  c.fillStyle = "#e2e8f0";
  rr(c, -20 * s, y + 12 * s, 40 * s, 34 * s, 8 * s);
  c.fill();
  c.fillStyle = "#334155";
  rr(c, -9 * s, y + 19 * s, 18 * s, 20 * s, 4 * s);
  c.fill();
  c.restore();

  // 5. Moving Holographic Foil Sheen Sweep across the entire badge
  c.save();
  chamfer(c, x, y, bw, cardH, 42 * s);
  c.clip();
  const hx = x + (((t / 6) * 1.6 - 0.3) * bw);
  const hg = c.createLinearGradient(hx - 140 * s, y, hx + 140 * s, y + cardH);
  hg.addColorStop(0, "transparent");
  hg.addColorStop(0.35, "rgba(0,230,118,.08)");
  hg.addColorStop(0.5, "rgba(255,255,255,.22)");
  hg.addColorStop(0.65, "rgba(176,80,252,.10)");
  hg.addColorStop(1, "transparent");
  c.fillStyle = hg;
  c.fillRect(x, y, bw, cardH);
  c.restore();

  c.restore();
}

/** Maps a team_members record to the Cyber Pass data structure. */
export function teamToCardMember(t) {
  const slug = String(t.name || "builder").toLowerCase().replace(/[^a-z0-9]+/g, ".").replace(/^\.|\.$/g, "");
  const alias = t.github?.split("/").filter(Boolean).pop() || slug;
  const id = t.membership_id || `SGBIT-AWS-TEAM-${String(t.id).padStart(2, "0")}`;
  return {
    full_name: t.name,
    alias,
    department: t.designation,
    academic_year: t.badge || "Core Team",
    membership_id: id,
    card_status: "Active",
    node_label: (t.badge || "CORE TEAM").toUpperCase().slice(0, 14),
    photo_url: t.photo || null,
    qr_url: t.qr_url || `/qr/team/${t.id}.png`,
    verify_url: `${location.origin}${t.verify_url || `/verify?q=${encodeURIComponent(id)}`}`,
    accent: /global leader/i.test(t.badge || "") ? "#ff9900" : "#00e676",
  };
}

function loadCardAssets(m) {
  const photo = m.photo_url || (m.photo_id ? (String(m.photo_id).startsWith("/") ? m.photo_id : "/media/" + m.photo_id) : null);
  const qr = m.qr_url || "/api/member/card-qr.png";
  return Promise.all([["photo", photo], ["aws", "/aws-logo.svg"], ["qr", qr]].map(async ([k, u]) => [k, u ? await img(u) : null])).then(Object.fromEntries);
}

/** Generates a standalone 1080x1420 high-tech vertical cyber badge canvas. */
export async function cyberMembershipCard(m, t = 1.5) {
  await fonts();
  const accent = m.accent || "#00e676";
  const c = Object.assign(document.createElement("canvas"), { width: 1080, height: 1420 });
  const x = c.getContext("2d");
  const a = await loadCardAssets(m);
  x.fillStyle = "#08090c";
  x.fillRect(0, 0, 1080, 1420);
  const g = x.createRadialGradient(540, 520, 40, 540, 620, 680);
  g.addColorStop(0, accent === "#ff9900" ? "rgba(255,153,0,.16)" : "rgba(0,230,118,.14)");
  g.addColorStop(0.5, accent === "#ff9900" ? "rgba(0,230,118,.07)" : "rgba(255,153,0,.07)");
  g.addColorStop(1, "transparent");
  x.fillStyle = g;
  x.fillRect(0, 0, 1080, 1420);
  drawCyberPass(x, 540, 710, 900, 1280, a, m, t, accent);
  c._assets = a;
  return c;
}

/** Adds interactive 3D pointer tilt + smooth live holographic animation to the card container. */
export function mountAnimatedCyberCard(container, m, { interactive = true } = {}) {
  const accent = m.accent || "#00e676";
  const wrap = document.createElement("div");
  wrap.className = "cyber-stage";
  const tilt = document.createElement("div");
  tilt.className = "cyber-tilt";
  const glare = document.createElement("div");
  glare.className = "cyber-glare";
  const cv = document.createElement("canvas");
  cv.width = 1080; cv.height = 1420;
  cv.className = "cardview";
  cv.setAttribute("role", "img");
  cv.setAttribute("aria-label", `High-tech membership card for ${m.full_name}, ${m.membership_id}`);
  tilt.append(cv, glare);
  wrap.append(tilt);
  container.replaceChildren(wrap);

  let assets = null, raf = 0;
  const reduced = matchMedia("(prefers-reduced-motion: reduce)").matches;
  const paint = t => {
    if (!assets) return;
    const x = cv.getContext("2d");
    x.fillStyle = "#08090c";
    x.fillRect(0, 0, 1080, 1420);
    const g = x.createRadialGradient(540, 520, 40, 540, 620, 680);
    g.addColorStop(0, accent === "#ff9900" ? "rgba(255,153,0,.17)" : "rgba(0,230,118,.15)");
    g.addColorStop(0.55, accent === "#ff9900" ? "rgba(0,230,118,.07)" : "rgba(255,153,0,.07)");
    g.addColorStop(1, "transparent");
    x.fillStyle = g;
    x.fillRect(0, 0, 1080, 1420);
    drawCyberPass(x, 540, 710, 900, 1280, assets, m, t, accent);
  };

  if (interactive && !reduced) {
    wrap.addEventListener("pointermove", e => {
      const r = tilt.getBoundingClientRect();
      const px = (e.clientX - r.left) / r.width - 0.5;
      const py = (e.clientY - r.top) / r.height - 0.5;
      tilt.style.transform = `rotateY(${(px * 16).toFixed(2)}deg) rotateX(${(-py * 14).toFixed(2)}deg) scale(1.015)`;
      glare.style.background = `radial-gradient(circle at ${(px + 0.5) * 100}% ${(py + 0.5) * 100}%, rgba(255,255,255,.22), transparent 55%)`;
    });
    wrap.addEventListener("pointerleave", () => {
      tilt.style.transform = "rotateY(0deg) rotateX(0deg) scale(1)";
      glare.style.background = "none";
    });
  }

  (async () => {
    await fonts();
    assets = await loadCardAssets(m);
    const start = performance.now();
    const tick = () => {
      if (!cv.isConnected) return;
      paint(reduced ? 1.5 : ((performance.now() - start) / 1000) % 6);
      if (!reduced) raf = requestAnimationFrame(tick);
    };
    tick();
  })();

  return cv;
}
