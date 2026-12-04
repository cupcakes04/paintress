// Pure timeline: film time t → everything the scene and HUD need. Player, scrubbing
// and frame capture all call at(t), so they always agree.
// Two clocks: film time t keeps running; world time w (physics) can slow, freeze and
// resume, so the camera can move through a frozen instant (bullet time).
export const DUR = 16;
export const BEATS = [
  { id: 'approach', t0: 0, t1: 5 }, { id: 'vote', t0: 5, t1: 8 },
  { id: 'freeze', t0: 8, t1: 11 }, { id: 'act', t0: 11, t1: 14 }, { id: 'resolve', t0: 14, t1: 16 },
];
export const clamp01 = (x) => Math.max(0, Math.min(1, x));
export const smooth = (x) => { x = clamp01(x); return x * x * (3 - 2 * x); };
export const lerp = (a, b, k) => a + (b - a) * k;
const seg = (t, a, b) => clamp01((t - a) / (b - a));

// world clock: runs 1:1, ramps to 0 by 5.0 (decision instant), frozen until 10.6, ramps back
export function worldTime(t) {
  if (t <= 4.4) return t;
  if (t <= 5.0) { const u = t - 4.4; return 4.4 + u - (u * u) / 1.2; }      // 4.4 → 4.7
  if (t <= 10.6) return 4.7;
  if (t <= 11.2) { const u = t - 10.6; return 4.7 + (u * u) / 1.2; }         // 4.7 → 5.0
  return 5.0 + (t - 11.2);
}
// replace with the job's real model; keep it consistent with what the HUD claims
const V0 = 8, DECIDE = 4.7, DECEL = 5;
export function physics(w) {
  const tb = Math.max(0, Math.min(w - DECIDE, V0 / DECEL));
  const x = V0 * Math.min(w, DECIDE) + (w > DECIDE ? V0 * tb - 0.5 * DECEL * tb * tb : 0);
  return { z: -x, v: w > DECIDE ? Math.max(0, V0 - DECEL * (w - DECIDE)) : V0 };
}
export function at(t) {
  t = Math.max(0, Math.min(DUR, t));
  const w = worldTime(t), ph = physics(w);
  const beat = BEATS.find((b) => t >= b.t0 && t < b.t1) || BEATS.at(-1);
  // camera relative to the subject; orbit while frozen
  let cam = { pos: [3, 2, 7], look: [0, 0.6, -4] };
  if (t >= 8 && t < 11) {
    const k = smooth(seg(t, 8.2, 9.1)) * (1 - smooth(seg(t, 10.0, 10.9)));
    const th = ((25 + 50 * k) * Math.PI) / 180;
    cam = { pos: [6 * Math.sin(th), 2.2, 6 * Math.cos(th)], look: [0, 0.6, 0] };
  }
  const votes = ['A', 'B', 'C'].map((n, i) => ({ name: n, yes: t >= 5.6 + i * 0.8 }));
  return {
    t, w, beat, ph, cam,
    screen: t >= 5 && t < 8,                       // full-frame decision screen
    scan: t < 1.6 ? lerp(2, -40, smooth(seg(t, 0.1, 1.6))) : null,
    hud: { votes, verdict: t >= 7.8 ? 'ACT' : null },
  };
}
