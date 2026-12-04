// HUD overlay as SVG in a 1920x1080 design space. Pure function of (style, state).
// Layout: title block top-left, verdict top-right, three-vote cluster right, lock-on on the lead car.

const W = 1920, H = 1080;
const C = { x: 1405, y: 600 }; // centre of the vote cluster

const PANELS = {
  vision: { label: 'VISION·1', sub: (s) => `${s.cls} · CONF ${s.conf.toFixed(2)}`,
    chamfer: [[1160, 190], [1650, 190], [1650, 400], [1545, 470], [1265, 470], [1160, 400]],
    rect: [1160, 190, 490, 280], text: [1405, 318], size: 76 },
  radar: { label: 'RADAR·2', sub: (s) => `TTC ${s.ttc.toFixed(2)} s · ${s.closing.toFixed(1)} m/s`,
    chamfer: [[985, 650], [1320, 650], [1385, 715], [1385, 950], [985, 950]],
    rect: [985, 650, 400, 300], text: [1185, 812], size: 66 },
  ego: { label: 'EGO·3', sub: (s) => `${s.kmh} km/h · IN 5–50`,
    chamfer: [[1490, 650], [1825, 650], [1825, 950], [1425, 950], [1425, 715]],
    rect: [1425, 650, 400, 300], text: [1625, 812], size: 66 },
};

const esc = (t) => String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const fv = (wdth, wght) => `font-variation-settings:'wdth' ${wdth},'wght' ${wght}`;

function panelShape(S, p, fill, stroke) {
  const sw = S.panel.stroke;
  if (S.panel.shape === 'chamfer') {
    return `<polygon points="${p.chamfer.map((q) => q.join(',')).join(' ')}" fill="${fill}" stroke="${stroke}" stroke-width="${sw}"/>`;
  }
  const [x, y, w, h] = p.rect;
  if (S.panel.shape === 'rounded') {
    return `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="14" fill="${fill}" stroke="${stroke}" stroke-width="${sw}"/>`;
  }
  // plate: dark plate + corner ticks
  const t = 22, k = [];
  for (const [cx, cy, dx, dy] of [[x, y, 1, 1], [x + w, y, -1, 1], [x, y + h, 1, -1], [x + w, y + h, -1, -1]]) {
    k.push(`M${cx + dx * t},${cy} L${cx},${cy} L${cx},${cy + dy * t}`);
  }
  return `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${fill}" stroke="${stroke}" stroke-opacity="0.45" stroke-width="1"/>
    <path d="${k.join(' ')}" fill="none" stroke="${stroke}" stroke-width="${sw + 2}"/>`;
}

function panel(S, key, vote, st) {
  const p = PANELS[key];
  const yes = vote === 'yes', no = vote === 'no';
  const solidFill = S.sceneMode !== 'wire';
  const fill = yes ? (solidFill ? S.yes : 'rgba(124,255,158,0.16)') : no ? (solidFill ? S.no : 'rgba(255,59,59,0.16)') : S.panel.fillIdle;
  const stroke = yes ? S.yes : no ? S.no : S.line;
  const ink = (yes || no) && solidFill ? S.onYes : (yes ? S.yes : no ? S.no : S.text);
  const [tx, ty] = p.text;
  return `<g>${panelShape(S, p, fill, stroke)}
    <text x="${tx}" y="${ty}" text-anchor="middle" fill="${ink}" style="font-family:${S.font.label};${fv(112, 850)};font-size:${p.size}px;letter-spacing:2px">${esc(p.label)}</text>
    <text x="${tx}" y="${ty + 52}" text-anchor="middle" fill="${ink}" style="font-family:${S.font.mono};font-weight:600;font-size:30px">${esc(p.sub(st))}</text>
    <text x="${p.rect[0] + (key === 'ego' && S.panel.shape === 'chamfer' ? 90 : 22)}" y="${p.rect[1] + 40}" fill="${ink}" style="font-family:${S.font.mono};font-weight:700;font-size:22px;letter-spacing:3px">${yes ? 'AGREE' : no ? 'REJECT' : 'STANDBY'}</text>
  </g>`;
}

function connectors(S) {
  const c = S.line, w = S.panel.shape === 'chamfer' ? 16 : 6;
  return `<g stroke="${c}" stroke-width="${w}" stroke-linecap="butt">
    <line x1="${C.x}" y1="470" x2="${C.x}" y2="548"/>
    ${S.panel.shape === 'chamfer'
      ? '<line x1="1352" y1="682" x2="1372" y2="636"/><line x1="1458" y1="682" x2="1438" y2="636"/>'
      : '<line x1="1372" y1="650" x2="1385" y2="628"/><line x1="1438" y1="650" x2="1425" y2="628"/>'}</g>
    <text x="${C.x}" y="${C.y + 18}" text-anchor="middle" fill="${S.line}" style="font-family:${S.font.heading};${fv(S.panel.shape === 'chamfer' ? 62.5 : 100, 900)};font-size:56px;letter-spacing:4px">ARAS</text>`;
}

function titleBlock(S, st) {
  const isSerif = S.font.heading.includes('Serif');
  const lines = [
    ['SCENARIO', 'FCW-03 / CITY'],
    ['LEAD', `${st.cls} #07  ${st.dist.toFixed(1)} m`],
    ['TTC', `${st.ttc.toFixed(2)} s  (< 2.00)`],
    ['EGO', `${st.kmh} km/h  LEAN ${st.lean}°`],
    ['PRIORITY', 'A--'],
  ];
  return `<g>
    <text x="70" y="160" fill="${S.line}" style="font-family:${S.font.heading};${fv(isSerif ? 62.5 : 118, 900)};font-size:${isSerif ? 132 : 92}px;letter-spacing:${isSerif ? 0 : 6}px">AUTO-BRAKE</text>
    <line x1="70" y1="186" x2="700" y2="186" stroke="${S.line}" stroke-width="7"/>
    <line x1="70" y1="199" x2="700" y2="199" stroke="${S.line}" stroke-width="2"/>
    ${lines.map(([k, v], i) => `<text x="74" y="${250 + i * 42}" fill="${S.text}" style="font-family:${S.font.mono};font-weight:600;font-size:30px;letter-spacing:1px"><tspan>${k.padEnd(9, ' ').replace(/ /g, ' ')}</tspan><tspan>: ${esc(v)}</tspan></text>`).join('')}
  </g>`;
}

function verdict(S, st) {
  const all = Object.values(st.votes).every((v) => v === 'yes');
  const n = Object.values(st.votes).filter((v) => v === 'yes').length;
  const c = all ? S.yes : S.line;
  return `<g>
    <text x="1858" y="72" text-anchor="end" fill="${c}" style="font-family:${S.font.mono};font-weight:700;font-size:24px;letter-spacing:3px">${n} / 3 AGREE</text>
    <rect x="1560" y="86" width="298" height="92" fill="none" stroke="${c}" stroke-width="3"/>
    <rect x="1568" y="94" width="282" height="76" fill="none" stroke="${c}" stroke-width="1.5"/>
    <text x="1709" y="155" text-anchor="middle" fill="${c}" style="font-family:${S.font.label};${fv(115, 900)};font-size:54px;letter-spacing:8px">${all ? 'BRAKE' : 'WARN'}</text>
  </g>`;
}

function lockOn(S, r, label) {
  if (!r) return '';
  const pad = 14, L = 30, c = S.yes;
  const x0 = r.x0 - pad, y0 = r.y0 - pad, x1 = r.x1 + pad, y1 = r.y1 + pad;
  const d = [
    `M${x0},${y0 + L} L${x0},${y0} L${x0 + L},${y0}`, `M${x1 - L},${y0} L${x1},${y0} L${x1},${y0 + L}`,
    `M${x0},${y1 - L} L${x0},${y1} L${x0 + L},${y1}`, `M${x1 - L},${y1} L${x1},${y1} L${x1},${y1 - L}`,
  ].join(' ');
  return `<path d="${d}" fill="none" stroke="${c}" stroke-width="4"/>
    <text x="${x0}" y="${y0 - 12}" fill="${c}" style="font-family:${S.font.mono};font-weight:700;font-size:22px;letter-spacing:2px">${esc(label)}</text>`;
}

export function hudSVG(S, st) {
  const glow = S.bloom > 0
    ? `<filter id="glow" x="-5%" y="-5%" width="110%" height="110%"><feGaussianBlur stdDeviation="${S.sceneMode === 'wire' ? 4 : 2.5}" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>`
    : '';
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" width="100%" height="100%">
    <defs>${glow}</defs>
    <g ${glow ? 'filter="url(#glow)"' : ''}>
      ${titleBlock(S, st)}
      ${verdict(S, st)}
      ${connectors(S)}
      ${panel(S, 'vision', st.votes.vision, st)}
      ${panel(S, 'radar', st.votes.radar, st)}
      ${panel(S, 'ego', st.votes.ego, st)}
      ${lockOn(S, st.leadRect, `VISION·1 LOCK · ${st.cls}`)}
      <line x1="70" y1="1020" x2="1850" y2="1020" stroke="${S.line}" stroke-opacity="0.5" stroke-width="1.5"/>
      <text x="70" y="1052" fill="${S.text}" fill-opacity="0.8" style="font-family:${S.font.mono};font-weight:600;font-size:22px;letter-spacing:3px">ARAS // ADVANCED RIDER ASSISTANCE SYSTEM</text>
      <text x="1850" y="1052" text-anchor="end" fill="${S.text}" fill-opacity="0.8" style="font-family:${S.font.mono};font-weight:600;font-size:22px;letter-spacing:3px">T+${st.t.toFixed(2)} s</text>
    </g></svg>`;
}
