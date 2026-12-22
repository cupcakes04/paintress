// HUD as SVG in a fixed 1920x1080 design space, a pure function of state.
// Text sits on dark plates, never on the subject.
const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;');
const hash = (a, b) => { let h = (a * 374761393 + b * 668265263) | 0; h = (h ^ (h >>> 13)) * 1274126177; return ((h ^ (h >>> 16)) >>> 0) / 4294967295; };
// value that resolves left to right from scrambled glyphs
export function roll(text, t, t0, rate = 0.02) {
  if (t >= t0 + text.length * rate) return text;
  const f = Math.floor(t * 30), G = '#%&*+=<>/01ABXZ';
  return [...text].map((c, i) => (c === ' ' || t >= t0 + i * rate ? c : G[Math.floor(hash(i, f) * G.length)])).join('');
}
export function hudSVG(s, tok) {
  const plate = (x, y, w, h) => `<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="rgba(0,0,0,0.75)" stroke="${tok.line}"/>`;
  let body = '';
  if (s.screen) {
    body += `<rect width="1920" height="1080" fill="${tok.bg}"/>`;
    s.hud.votes.forEach((v, i) => {
      const x = 360 + i * 420;
      body += `<rect x="${x}" y="380" width="360" height="260" fill="${v.yes ? tok.yes : 'none'}" stroke="${v.yes ? tok.yes : tok.line}" stroke-width="4"/>
        <text x="${x + 180}" y="530" text-anchor="middle" font-size="72" font-weight="800" fill="${v.yes ? tok.bg : tok.line}">${v.name}</text>`;
    });
  } else {
    body += `${plate(1290, 860, 560, 130)}<text x="1320" y="945" font-size="64" font-weight="800" fill="${tok.line}">${Math.round(s.ph.v * 3.6)} km/h</text>
      <text x="70" y="86" font-size="26" fill="${tok.line}">${esc(roll('SYSTEM · ' + s.beat.id.toUpperCase(), s.t, s.beat.t0))}</text>`;
  }
  if (s.hud.verdict) body += `${plate(1560, 60, 300, 100)}<text x="1710" y="132" text-anchor="middle" font-size="56" font-weight="900" fill="${tok.yes}">${s.hud.verdict}</text>`;
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1920 1080" width="100%" height="100%" style="font-family:system-ui,sans-serif">${body}</svg>`;
}
