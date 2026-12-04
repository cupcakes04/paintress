// Timeline: film time t (0..DUR s) → everything the scene and HUD need. Pure and
// deterministic, so the web player, scrubbing and frame capture all agree.
//
// Two clocks (shotcraft tension-camera-moves A): film time t keeps running; world
// time w (physics) slows to a stop at the decision instant, stays frozen through the
// vote screen and the freeze orbit, then resumes into the brake.

export const DUR = 31;
export const BEATS = [
  { id: 'hook', t0: 0, t1: 3, label: 'Hook' },
  { id: 'ride', t0: 3, t1: 8, label: 'Ride' },
  { id: 'hardware', t0: 8, t1: 12, label: 'Hardware' },
  { id: 'trouble', t0: 12, t1: 15, label: 'Trouble' },
  { id: 'vote', t0: 15, t1: 19, label: 'Vote' },
  { id: 'freeze', t0: 19, t1: 23, label: 'Freeze' },
  { id: 'brake', t0: 23, t1: 26, label: 'Brake' },
  { id: 'resolve', t0: 26, t1: 31, label: 'Resolve' },
];

// ---- scenario (city): real Aras thresholds, internally consistent numbers ----
const KMH = 32, V0 = KMH / 3.6;          // 8.889 m/s, both vehicles cruising
const GAP0 = 14.5;                       // bumper to bumper, m
const A_CAR = 6.2;                       // lead car braking, m/s^2
const A_BIKE = 4.4;                      // Aras auto-brake, m/s^2 (~0.45 g) → stops 3.0 m short
export const W_DECIDE = 11.5;            // world time of the decision instant
const W_CAR = W_DECIDE - 1.0;            // car starts braking 1 s earlier → closing 6.2 m/s, gap 11.4 m
const BIKE_HALF = 1.05, CAR_HALF = 2.25;

// ---- helpers ----
export const clamp01 = (x) => Math.max(0, Math.min(1, x));
export const smooth = (x) => { x = clamp01(x); return x * x * (3 - 2 * x); };
export const lerp = (a, b, k) => a + (b - a) * k;
const lerp3 = (a, b, k) => [lerp(a[0], b[0], k), lerp(a[1], b[1], k), lerp(a[2], b[2], k)];
const seg = (t, t0, t1) => clamp01((t - t0) / (t1 - t0));

// world clock: speed 1 until 14.2, ramps to 0 by 14.8, 0 until 22.6, ramps to 1 by 23.2
export function worldTime(t) {
  if (t < 3) return t - 3;                 // already riding during the hook
  if (t <= 14.2) return t - 3;
  if (t <= 14.8) { const u = t - 14.2; return 11.2 + u - (u * u) / 1.2; }
  if (t <= 22.6) return 11.5;
  if (t <= 23.2) { const u = t - 22.6; return 11.5 + (u * u) / 1.2; }
  return 11.8 + (t - 23.2);
}

// distance travelled at constant speed v0 then braking at a from wb
function travelled(w, v0, a, wb) {
  if (w <= wb) return v0 * w;
  const tb = Math.min(w - wb, v0 / a);
  return v0 * wb + v0 * tb - 0.5 * a * tb * tb;
}
function speed(w, v0, a, wb) { return w <= wb ? v0 : Math.max(0, v0 - a * (w - wb)); }

export function physics(w) {
  const bikeZ = -travelled(w, V0, A_BIKE, W_DECIDE);
  const carTrav = travelled(w, V0, A_CAR, W_CAR);
  const carZ = -BIKE_HALF - GAP0 - CAR_HALF - carTrav;   // car centre
  const vb = speed(w, V0, A_BIKE, W_DECIDE), vc = speed(w, V0, A_CAR, W_CAR);
  const gap = (bikeZ - BIKE_HALF) - (carZ + CAR_HALF);
  const closing = vb - vc;
  const ttc = closing > 0.01 ? gap / closing : Infinity;
  const decelB = w > W_DECIDE && vb > 0 ? A_BIKE : 0;
  return { bikeZ, carZ, vb, vc, gap, closing, ttc, kmh: vb * 3.6, carBraking: w > W_CAR && vc > 0,
    bikeBraking: decelB > 0, decelB, traffic: [
      [-3.5, -16 - 10.5 * w], [-3.5, -34 - 10.5 * w], [3.5, -24 - 7.6 * w], [3.5, 20 - 9.0 * w]] };
}

// ---- camera per beat (positions relative to the bike) ----
const HOOK = [6.0, 4.2, 14.0], CHASE_A = [3.8, 2.7, 8.2], CHASE_B = [2.9, 2.0, 5.8], CHASE_C = [2.6, 1.9, 5.2];
const LOOK_CHASE = [-0.2, 0.8, -5];
const KEY_POS = [2.95, 2.05, 5.9], KEY_LOOK = [-0.1, 0.8, -4.0];   // the approved key frame

function camera(t, ph) {
  const B = [0, 0, ph.bikeZ];
  const add = (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]];
  let pos, look, fov = 32, offset = null, shake = 0;
  if (t < 3) {                               // hook: wide, high, pushing in as the scan draws the world
    pos = lerp3(HOOK, CHASE_A, smooth(seg(t, 0, 3))); look = LOOK_CHASE;
  } else if (t < 8) {
    pos = lerp3(CHASE_A, CHASE_B, smooth(seg(t, 3, 8))); look = LOOK_CHASE;
  } else if (t < 12) {                       // low orbit around the bike (move 2)
    const k = smooth(seg(t, 8, 12));
    const th = (lerp(35, 115, k) * Math.PI) / 180, r = lerp(4.4, 3.9, k);
    pos = [r * Math.sin(th), lerp(1.45, 1.2, k), r * Math.cos(th)]; look = [0, 0.82, 0]; fov = 36;
  } else if (t < 19) {
    pos = lerp3(CHASE_B, CHASE_C, smooth(seg(t, 12, 15))); look = LOOK_CHASE;
  } else if (t < 23) {                       // bullet-time orbit around the frozen bike (move 3)
    const out = smooth(seg(t, 19.2, 20.1)), back = smooth(seg(t, 21.9, 22.8));
    const drift = seg(t, 20.1, 21.9) * 4;
    const pivot = [0, 0.8, -1.2];
    const th = ((26 + (52 + drift) * out * (1 - back)) * Math.PI) / 180, r = 6.2;
    pos = [pivot[0] + r * Math.sin(th), 2.05 + 0.5 * out * (1 - back), pivot[2] + r * Math.cos(th)];
    look = pivot; offset = { x: 290, y: -120 };
  } else if (t < 26) {
    pos = CHASE_C; look = LOOK_CHASE;
    shake = t > 23.0 && t < 23.35 ? 1 - seg(t, 23.0, 23.35) : 0;
  } else {                                   // crane pull-back, isolation (move 4)
    const k = smooth(seg(t, 26, 27.4));
    pos = lerp3(CHASE_C, [5.5, 8.5, 15], k); look = lerp3(LOOK_CHASE, [0, 0.4, -3], k);
  }
  return { pos: add(B, pos), look: add(B, look), fov, offset, shake };
}

// ---- panel votes over film time ----
function votes(t) {
  if (t < 15.6) return { vision: 'standby', radar: 'standby', ego: 'standby' };
  if (t < 26.8) {
    return { vision: t >= 15.6 ? 'yes' : 'standby', radar: t >= 16.6 ? 'yes' : 'standby', ego: t >= 17.6 ? 'yes' : 'standby' };
  }
  return { vision: 'yes', radar: 'yes', ego: 'yes' };
}

export function at(t) {
  t = Math.max(0, Math.min(DUR, t));
  const w = worldTime(t);
  const ph = physics(w);
  const beat = BEATS.find((b) => t >= b.t0 && t < b.t1) || BEATS[BEATS.length - 1];
  const cam = camera(t, ph);

  // what the 3D scene shows
  const scene = {
    visible: !((t >= 15 && t < 19) || t >= 27.4),
    scan: t < 2.6 ? lerp(1.6, -48, smooth(seg(t, 0.1, 2.6))) : null,   // scan plane, metres ahead of the bike (+ = behind)
    corridor: t >= 13.7 && t < 26.6 ? smooth(seg(t, 13.7, 14.3)) : 0,
    brakeLights: ph.carBraking || (t >= 13.5 && t < 26) ? 1 : 0,
    pitch: ph.bikeBraking ? 0.035 : 0,           // nose dips under braking
    actuatorPulse: t >= 22.6 && t < 23.6 ? 1 - seg(t, 22.6, 23.6) : 0,
    dim: smooth(seg(t, 26.4, 27.4)) * 0.75,
  };

  // HUD
  let mode = 'drive';
  if ((t >= 15 && t < 19) || t >= 27.4) mode = 'screen';
  else if (t >= 8 && t < 12) mode = 'parts';
  else if (t >= 19 && t < 23) mode = 'freeze';
  const hud = {
    mode, t, beat: beat.id, w, ph, votes: votes(t), hook: t < 3,
    screenTitle: t < 19 ? 'AUTO-BRAKE' : 'ALL CLEAR',
    flipTimes: { vision: 15.6, radar: 16.6, ego: 17.6 },
    verdict: t >= 18.3 && t < 27.4 ? 'BRAKE' : t >= 27.4 ? 'CLEAR' : null,
    verdictT: t >= 27.4 ? 27.4 : 18.3,
    lock: t >= 13.9 && t < 15 ? { t0: 13.9 } : t >= 19 && t < 23 ? { t0: -10 } : null,
    callouts: t >= 8 && t < 12 ? [
      { part: 'HW_FrontRadar', label: 'FRONT RADAR + CAMERA', sub: 'mmWave + CAMERA · YOLO ON NPU', t0: 8.5 },
      { part: 'HW_BlackBox', label: 'BLACK BOX', sub: 'COMPUTE · GNSS · IMU', t0: 9.3 },
      { part: 'HW_RearRadar', label: 'REAR RADAR', sub: 'mmWave · BLIND SPOT', t0: 10.1 },
      { part: 'HW_Actuator', label: 'BRAKE ACTUATOR', sub: 'LINEAR · 5–50 km/h', t0: 10.9 },
    ] : [],
    haptic: t >= 22.8 && t < 25.2 ? t - 22.8 : null,
    title: t >= 28.1 ? { t0: 28.1 } : null,
  };
  return { t, w, beat, ph, cam, scene, hud };
}
