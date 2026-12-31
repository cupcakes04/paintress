// HUD overlay: SVG in a 1920x1080 design space, a pure function of (style, hud state).
// Modes: screen (full-frame vote screen), drive (telemetry), parts (hardware callouts),
// freeze (the approved key frame). Brake and end-title layers sit on top.
import { smooth, clamp01, lerp } from './timeline.js';

const W = 1920, H = 1080;
const C = { x: 1405, y: 600 };     // cluster centre in its native layout (right side)
const seg = (t, a, b) => clamp01((t - a) / (b - a));
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const fv = (wdth, wght) => `font-variation-settings:'wdth' ${wdth},'wght' ${wght}`;
const hash = (a, b) => { let h = (a * 374761393 + b * 668265263) | 0; h = (h ^ (h >>> 13)) * 1274126177; return ((h ^ (h >>> 16)) >>> 0) / 4294967295; };
const GLYPHS = '#%&*+=<>/\\01ABCDEFXZ';
// text that resolves left to right from scrambled glyphs (Lemo hologram-hud "rolling values")
function roll(text, t, t0, rate = 0.022) {
  if (t >= t0 + text.length * rate) return text;
  const f = Math.floor(t * 30);
  return [...text].map((ch, i) => (ch === ' ' ? ' ' : t >= t0 + i * rate ? ch : t < t0 + i * rate - 0.25 ? '' : GLYPHS[Math.floor(hash(i, f) * GLYPHS.length)])).join('');
}
const fmt = (x, d = 2) => (Number.isFinite(x) ? x.toFixed(d) : '—');

// ---------- vote cluster ----------
const PANELS = {
  vision: { label: 'VISION·1', chamfer: [[1160, 190], [1650, 190], [1650, 400], [1545, 470], [1265, 470], [1160, 400]], rect: [1160, 190, 490, 280], text: [1405, 318], size: 76 },
  radar: { label: 'RADAR·2', chamfer: [[985, 650], [1320, 650], [1385, 715], [1385, 950], [985, 950]], rect: [985, 650, 400, 300], text: [1185, 812], size: 66 },
  ego: { label: 'EGO·3', chamfer: [[1490, 650], [1825, 650], [1825, 950], [1425, 950], [1425, 715]], rect: [1425, 650, 400, 300], text: [1625, 812], size: 66 },
};
function panelSub(key, vote, h) {
  if (key === 'vision') return vote === 'yes' ? 'CAR · CONF 0.91' : vote === 'contact' ? 'CONTACT' : 'SCANNING';
  if (key === 'radar') return vote === 'yes' ? `TTC ${fmt(h.dec.ttc)} s · −${fmt(h.dec.closing, 1)} m/s` : 'TRACKING';
  const k = h.sc.kmh;
  return vote === 'yes' ? `${k} km/h · IN 5–50` : vote === 'no' ? `${k} km/h · OUT 5–50` : `${Math.round(h.ph.kmh)} km/h`;
}
function panel(S, key, vote, flipT, h) {
  const p = PANELS[key];
  const fillOf = { yes: S.yes, no: S.no, contact: S.line, standby: 'transparent' };
  const inkOf = { yes: S.onYes, no: S.onYes, contact: S.onYes, standby: S.line };
  const fill = fillOf[vote], ink = inkOf[vote], stroke = vote === 'yes' ? S.yes : vote === 'no' ? S.no : S.line;
  const k = seg(h.t, flipT, flipT + 0.18), voted = vote === 'yes' || vote === 'no';
  const pop = voted && h.t < flipT + 0.18 ? 1 + 0.07 * (1 - k) : 1;
  const flash = voted && h.t < flipT + 0.18 ? (1 - k) * 0.85 : 0;
  const [tx, ty] = p.text;
  const pts = p.chamfer.map((q) => q.join(',')).join(' ');
  return `<g transform="translate(${tx} ${ty - 20}) scale(${pop}) translate(${-tx} ${-(ty - 20)})">
    <polygon points="${pts}" fill="${fill}" stroke="${stroke}" stroke-width="4"/>
    ${flash ? `<polygon points="${pts}" fill="#ffffff" opacity="${flash.toFixed(3)}"/>` : ''}
    <text x="${tx}" y="${ty}" text-anchor="middle" fill="${ink}" style="font-family:${S.font.label};${fv(112, 850)};font-size:${p.size}px;letter-spacing:2px">${esc(p.label)}</text>
    <text x="${tx}" y="${ty + 52}" text-anchor="middle" fill="${ink}" style="font-family:${S.font.mono};font-weight:600;font-size:30px">${esc(panelSub(key, vote, h))}</text>
    <text x="${p.rect[0] + (key === 'ego' ? 90 : 22)}" y="${p.rect[1] + 40}" fill="${ink}" style="font-family:${S.font.mono};font-weight:700;font-size:22px;letter-spacing:3px">${{ yes: 'AGREE', no: 'REJECT', contact: 'ALERT', standby: 'STANDBY' }[vote]}</text>
  </g>`;
}
function cluster(S, h, tf = '') {
  return `<g transform="${tf}">
    <g stroke="${S.line}" stroke-width="16"><line x1="${C.x}" y1="470" x2="${C.x}" y2="548"/>
      <line x1="1352" y1="682" x2="1372" y2="636"/><line x1="1458" y1="682" x2="1438" y2="636"/></g>
    <text x="${C.x}" y="${C.y + 18}" text-anchor="middle" fill="${S.line}" style="font-family:${S.font.heading};${fv(62.5, 900)};font-size:56px;letter-spacing:4px">ARAS</text>
    ${panel(S, 'vision', h.votes.vision, h.flipTimes.vision, h)}
    ${panel(S, 'radar', h.votes.radar, h.flipTimes.radar, h)}
    ${panel(S, 'ego', h.votes.ego, h.flipTimes.ego, h)}
  </g>`;
}

// ---------- blocks ----------
function titleBlock(S, heading, lines, x = 70, y = 160) {
  return `<g>
    <text x="${x}" y="${y}" fill="${S.line}" style="font-family:${S.font.heading};${fv(62.5, 900)};font-size:132px">${esc(heading)}</text>
    <line x1="${x}" y1="${y + 26}" x2="${x + 630}" y2="${y + 26}" stroke="${S.line}" stroke-width="7"/>
    <line x1="${x}" y1="${y + 39}" x2="${x + 630}" y2="${y + 39}" stroke="${S.line}" stroke-width="2"/>
    ${lines.map(([k, v], i) => `<text x="${x + 4}" y="${y + 90 + i * 42}" fill="${S.text}" style="font-family:${S.font.mono};font-weight:600;font-size:30px;letter-spacing:1px">${k.padEnd(9, ' ').replace(/ /g, ' ')}: ${esc(v)}</text>`).join('')}
  </g>`;
}
function verdict(S, word, n, t, t0) {
  if (!word) return '';
  const c = word === 'BRAKE' || word === 'CLEAR' ? S.yes : S.line;
  const k = seg(t, t0, t0 + 0.2), s = 1 + 0.25 * (1 - smooth(k));
  return `<g transform="translate(1709 132) scale(${s}) translate(-1709 -132)" opacity="${(0.25 + 0.75 * k).toFixed(3)}">
    <text x="1858" y="72" text-anchor="end" fill="${c}" style="font-family:${S.font.mono};font-weight:700;font-size:24px;letter-spacing:3px">${n} / 3 AGREE</text>
    <rect x="1560" y="86" width="298" height="92" fill="none" stroke="${c}" stroke-width="3"/>
    <rect x="1568" y="94" width="282" height="76" fill="none" stroke="${c}" stroke-width="1.5"/>
    <text x="1709" y="155" text-anchor="middle" fill="${c}" style="font-family:${S.font.label};${fv(115, 900)};font-size:54px;letter-spacing:8px">${word}</text>
  </g>`;
}
// shotcraft fui-hud-moves A: corners fly in, overshoot to 0.94, settle at 1
function lockOn(S, r, label, t, t0) {
  if (!r) return '';
  const k = seg(t, t0, t0 + 0.33);
  const s = k < 0.7 ? lerp(2.2, 0.94, smooth(k / 0.7)) : lerp(0.94, 1, (k - 0.7) / 0.3);
  const cx = (r.x0 + r.x1) / 2, cy = (r.y0 + r.y1) / 2, hw = ((r.x1 - r.x0) / 2 + 14) * s, hh = ((r.y1 - r.y0) / 2 + 14) * s, L = 30;
  const x0 = cx - hw, x1 = cx + hw, y0 = cy - hh, y1 = cy + hh;
  const d = [`M${x0},${y0 + L} L${x0},${y0} L${x0 + L},${y0}`, `M${x1 - L},${y0} L${x1},${y0} L${x1},${y0 + L}`,
    `M${x0},${y1 - L} L${x0},${y1} L${x0 + L},${y1}`, `M${x1 - L},${y1} L${x1},${y1} L${x1},${y1 - L}`].join(' ');
  return `<path d="${d}" fill="none" stroke="${S.yes}" stroke-width="4"/>
    ${k >= 1 ? `<text x="${x0}" y="${y0 - 12}" fill="${S.yes}" style="font-family:${S.font.mono};font-weight:700;font-size:22px;letter-spacing:2px">${esc(roll(label, t, t0 + 0.33))}</text>` : ''}`;
}
function footer(S, h) {
  return `<line x1="70" y1="1020" x2="1850" y2="1020" stroke="${S.line}" stroke-opacity="0.5" stroke-width="1.5"/>
    <text x="70" y="1052" fill="${S.text}" fill-opacity="0.8" style="font-family:${S.font.mono};font-weight:600;font-size:22px;letter-spacing:3px">ARAS // ADVANCED RIDER ASSISTANCE SYSTEM</text>
    <text x="1850" y="1052" text-anchor="end" fill="${S.text}" fill-opacity="0.8" style="font-family:${S.font.mono};font-weight:600;font-size:22px;letter-spacing:3px">T${h.w < 0 ? '−' : '+'}${fmt(Math.abs(h.w))} s</text>`;
}
function readouts(h) {
  const ph = h.ph;
  return [['SCENARIO', h.sc.label], ['LEAD', `CAR #07  ${fmt(ph.gap, 1)} m`],
    ['TTC', `${fmt(ph.ttc)} s  (< 2.00)`], ['EGO', `${Math.round(ph.kmh)} km/h  LEAN 2°`], ['PRIORITY', 'A--']];
}

// ---------- modes ----------
function screenMode(S, h) {
  const nYes = Object.values(h.votes).filter((v) => v === 'yes').length;
  const lines = h.t < 19 ? readouts(h) : [['GAP', `${fmt(h.ph.gap, 1)} m  HELD`], ['EGO', '0 km/h'], ['PRIORITY', '—']];
  const end = h.title;
  const fade = end ? 1 - seg(h.t, end.t0, end.t0 + 0.35) : 1;
  let out = `<rect width="${W}" height="${H}" fill="${S.bg}"/>
    <g opacity="${fade.toFixed(3)}">
      ${titleBlock(S, h.screenTitle, lines)}
      ${cluster(S, h, 'translate(-235 -20)')}
      ${verdict(S, h.verdict, nYes, h.t, h.verdictT)}
    </g>`;
  if (end) {
    const k = seg(h.t, end.t0, end.t0 + 0.35);
    out += `<g opacity="${k.toFixed(3)}">
      <text x="960" y="610" text-anchor="middle" fill="${S.line}" style="font-family:${S.font.heading};${fv(62.5, 900)};font-size:260px;letter-spacing:10px">ARAS</text>
      <text x="960" y="690" text-anchor="middle" fill="${S.text}" style="font-family:${S.font.label};${fv(115, 800)};font-size:40px;letter-spacing:12px">${esc(roll('THREE MINDS. ONE DECISION.', h.t, end.t0 + 0.15, 0.016))}</text>
      <text x="960" y="985" text-anchor="middle" fill="${S.text}" fill-opacity="0.55" style="font-family:${S.font.mono};font-size:16px;letter-spacing:1px">Models: "Motorcycle" by Poly by Google · "Helmet" by CreativeTechLab (CC-BY 3.0, poly.pizza) · "Animated Human" by Quaternius (CC0)</text>
    </g>`;
  }
  return out + footer(S, h);
}
function driveMode(S, h) {
  const ph = h.ph, threat = h.t >= 13.5;
  const ttcCol = Number.isFinite(ph.ttc) && ph.ttc < 2.5 ? S.no : S.text;
  let out = `<text x="70" y="86" fill="${S.line}" style="font-family:${S.font.mono};font-weight:700;font-size:24px;letter-spacing:4px">ARAS // ${h.hook ? esc(roll('SYSTEM ONLINE · SENSORS 5/5', h.t, 0.4, 0.03)) : h.t >= 25.2 && h.ph.vb < 0.1 ? 'STOPPED · GAP HELD' : h.t >= 23 ? (h.sc.autoBrake ? 'AUTO-BRAKE ENGAGED' : 'WARNING · RIDER BRAKING') : threat ? 'FORWARD COLLISION RISK' : 'MONITORING'}</text>
    <line x1="70" y1="100" x2="560" y2="100" stroke="${S.line}" stroke-width="2"/>
    <g opacity="${h.hook ? seg(h.t, 2.1, 2.7).toFixed(3) : 1}">
    <rect x="1090" y="836" width="760" height="150" fill="rgba(0,0,0,0.78)" stroke="${S.line}" stroke-opacity="0.6" stroke-width="1.5"/>
    <g style="font-family:${S.font.mono};font-weight:600">
      <text x="1116" y="876" fill="${S.text}" font-size="24" letter-spacing="3">EGO</text>
      <text x="1116" y="954" fill="${S.line}" style="font-family:${S.font.label};${fv(100, 850)};font-size:72px">${Math.round(ph.kmh)}<tspan font-size="28" dx="10">km/h</tspan></text>
      <text x="1376" y="876" fill="${S.text}" font-size="24" letter-spacing="3">LEAD</text>
      <text x="1376" y="954" fill="${S.text}" style="font-family:${S.font.label};${fv(100, 850)};font-size:72px">${fmt(ph.gap, 1)}<tspan font-size="28" dx="10">m</tspan></text>
      <text x="1616" y="876" fill="${S.text}" font-size="24" letter-spacing="3">TTC</text>
      <text x="1616" y="954" fill="${ttcCol}" style="font-family:${S.font.label};${fv(100, 850)};font-size:72px">${Number.isFinite(ph.ttc) && ph.ttc < 60 ? fmt(ph.ttc) : '—'}<tspan font-size="28" dx="10">s</tspan></text>
    </g>
    </g>`;
  if (h.lock && h.leadRect) out += lockOn(S, h.leadRect, 'VISION·1 LOCK · CAR', h.t, h.lock.t0);
  if (h.t >= 23 && h.t < 26) {
    out += verdict(S, h.decision, h.sc.autoBrake ? 3 : 2, h.t, 23.0);
    if (h.haptic !== null) {
      for (const g of ['gripL', 'gripR']) {
        const a = h.anchors?.[g]; if (!a) continue;
        for (let i = 0; i < 3; i++) {
          const k = (h.haptic - i * 0.35) % 1.05; if (k < 0 || h.haptic - i * 0.35 < 0) continue;
          const r = 14 + k * 70;
          out += `<circle cx="${a.x}" cy="${a.y}" r="${r.toFixed(1)}" fill="none" stroke="${S.yes}" stroke-width="3" opacity="${(1 - k / 1.05).toFixed(3)}"/>`;
        }
      }
      const a = h.anchors?.gripR;
      if (a) out += `<text x="${a.x + 70}" y="${a.y - 40}" fill="${S.yes}" style="font-family:${S.font.mono};font-weight:700;font-size:22px;letter-spacing:2px">HAPTIC · L+R</text>`;
    }
  }
  return out + footer(S, h);
}
const SLOTS = { HW_FrontRadar: [1330, 210, 'r'], HW_BlackBox: [100, 210, 'l'], HW_RearRadar: [100, 700, 'l'], HW_Actuator: [1330, 700, 'r'] };
function partsMode(S, h) {
  let out = `<text x="70" y="86" fill="${S.line}" style="font-family:${S.font.mono};font-weight:700;font-size:24px;letter-spacing:4px">ARAS // HARDWARE</text>
    <line x1="70" y1="100" x2="560" y2="100" stroke="${S.line}" stroke-width="2"/>`;
  for (const c of h.callouts) {
    const a = h.anchors?.[c.part]; if (!a || h.t < c.t0) continue;
    const [bx, by, side] = SLOTS[c.part], bw = 490, bh = 118;
    const k = seg(h.t, c.t0, c.t0 + 0.3);
    const ex = side === 'r' ? bx : bx + bw, ey = by + bh / 2;           // leader end at the box edge
    const mx = side === 'r' ? ex - 60 : ex + 60;
    const lx = lerp(a.x, mx, smooth(k)), ly = lerp(a.y, ey, smooth(k));
    const b = 22;
    out += `<rect x="${a.x - b}" y="${a.y - b}" width="${2 * b}" height="${2 * b}" fill="none" stroke="${S.hw}" stroke-width="3" opacity="${k.toFixed(3)}"/>
      <polyline points="${a.x},${a.y} ${lx},${ly} ${k >= 1 ? `${ex},${ey}` : `${lx},${ly}`}" fill="none" stroke="${S.hw}" stroke-width="2"/>`;
    if (k >= 1) {
      out += `<rect x="${bx}" y="${by}" width="${bw}" height="${bh}" fill="rgba(0,0,0,0.78)" stroke="${S.line}" stroke-width="2"/>
        <text x="${bx + 22}" y="${by + 50}" fill="${S.line}" style="font-family:${S.font.label};${fv(110, 850)};font-size:36px;letter-spacing:2px">${esc(roll(c.label, h.t, c.t0 + 0.3))}</text>
        <text x="${bx + 22}" y="${by + 92}" fill="${S.yes}" style="font-family:${S.font.mono};font-weight:600;font-size:24px;letter-spacing:1px">${esc(roll(c.sub, h.t, c.t0 + 0.5))}</text>`;
    }
  }
  return out + footer(S, h);
}
function freezeMode(S, h) {
  return `${titleBlock(S, h.sc.autoBrake ? 'AUTO-BRAKE' : 'WARN ONLY', readouts(h))}
    ${verdict(S, h.decision, h.sc.autoBrake ? 3 : 2, h.t, h.verdictT)}
    ${cluster(S, h)}
    ${lockOn(S, h.leadRect, 'VISION·1 LOCK · CAR', h.t, -10)}
    ${footer(S, h)}`;
}

export function hudSVG(S, h) {
  const body = { screen: screenMode, drive: driveMode, parts: partsMode, freeze: freezeMode }[h.mode](S, h);
  const glow = S.bloom > 0
    ? `<filter id="glow" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="2.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>` : '';
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" width="100%" height="100%"><defs>${glow}</defs><g ${glow ? 'filter="url(#glow)"' : ''}>${body}</g></svg>`;
}
