// Player. ?style=magi|aras|holo  ?t=<sec> start time  ?capture=1 (no UI, paused; driven by window.__setT)
// Keys: space play/pause · ←/→ ±1 s · 1–8 jump to beat · o free orbit camera · m mute · h city/highway
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { STYLES } from './styles.js';
import { buildScene } from './scene.js';
import { hudSVG } from './hud.js';
import { at, DUR, BEATS, SCENARIOS } from './timeline.js';

const q = new URLSearchParams(location.search);
const S = STYLES[q.get('style') || 'magi'];
const capture = q.has('capture');
const SC = SCENARIOS[q.get('scenario') || 'city'];
const W = 1920, H = 1080;
const ASSETS = window.ARAS_ASSETS || '../assets/';     // the showcase build sets './'
const AUDIO_EXT = window.ARAS_AUDIO_EXT || 'wav';

function fit() {
  const avail = innerHeight - (capture ? 0 : 56);
  const s = Math.min(innerWidth / W, avail / H);
  document.getElementById('stage').style.transform = `translate(${(innerWidth - W * s) / 2}px, ${(avail - H * s) / 2}px) scale(${s})`;
}
addEventListener('resize', fit); fit();

await Promise.all([document.fonts.load("900 40px 'SerifC'"), document.fonts.load("900 40px 'ArchivoV'"), document.fonts.load("600 40px 'Mono'")]);
const world = await buildScene(S, { width: W, height: H, canvas: document.getElementById('gl'), assetBase: ASSETS });
const { camera, bike, lead, traffic, corridor } = world;
const fx = document.getElementById('fx'), hudEl = document.getElementById('hud'), dimEl = document.getElementById('dim');
const scan = S.scanlines > 0 ? `repeating-linear-gradient(to bottom, rgba(0,0,0,0) 0 2px, rgba(0,0,0,${S.scanlines * 3}) 2px 3px),` : '';
fx.style.background = scan + 'radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.55) 100%)';

const orbit = new OrbitControls(camera, document.getElementById('hud'));
orbit.enabled = false;
const v = (a) => new THREE.Vector3(a[0], a[1], a[2]);

function apply(t) {
  const s = at(t, SC);
  // world
  bike.position.set(0, 0, s.ph.bikeZ);
  bike.rotation.x = -s.scene.pitch;
  lead.position.set(0, 0, s.ph.carZ);
  lead.userData.brakeMat.opacity = s.scene.brakeLights ? 0.95 : 0;
  s.ph.traffic.forEach(([x, z], i) => traffic[i].position.set(x, 0, z));
  world.setScan(s.scene.scan === null ? null : s.ph.bikeZ + s.scene.scan);
  corridor.position.z = s.ph.bikeZ;
  corridor.visible = s.scene.corridor > 0;
  corridor.scale.z = Math.max(0.001, s.scene.corridor);
  for (const { m, base } of bike.userData.actMats) m.color.copy(base).lerp(new THREE.Color('#ffffff'), s.scene.actuatorPulse);
  // camera
  if (!orbit.enabled) {
    camera.fov = s.cam.fov;
    const p = v(s.cam.pos);
    if (s.cam.shake) p.add(new THREE.Vector3(Math.sin(t * 91) * 0.05, Math.sin(t * 77) * 0.04, 0).multiplyScalar(s.cam.shake));
    camera.position.copy(p); camera.lookAt(v(s.cam.look));
    if (s.cam.offset) camera.setViewOffset(W, H, s.cam.offset.x, s.cam.offset.y, W, H); else camera.clearViewOffset();
    camera.updateProjectionMatrix();
  } else {
    orbit.target.set(0, 0.8, s.ph.bikeZ); orbit.update();
  }
  if (s.scene.visible) world.render();
  dimEl.style.opacity = s.scene.dim.toFixed(3);
  // HUD needs screen positions of the lead car, parts and grips
  const h = s.hud;
  h.leadRect = world.screenRect(lead);
  h.anchors = {};
  for (const [n, a] of Object.entries(bike.userData.anchor)) h.anchors[n] = world.project(bike.localToWorld(a.clone()));
  hudEl.innerHTML = hudSVG(S, h);
  return s;
}

// ---------- player UI ----------
let t = q.has('t') ? +q.get('t') : 0, playing = false, last = performance.now();
// sound (src/sound.py: Freesound CC0 Foley + Mixkit music + a few synthesised cues). The picture clock leads; audio is re-synced when it drifts.
const audio = capture ? null : new Audio(`${ASSETS}audio/aras_mix${SC.id === 'city' ? '' : '_' + SC.id}.${AUDIO_EXT}`);
let muted = false;
function seekAudio() { if (audio) audio.currentTime = t; }
function setPlaying(p) {
  playing = p;
  if (!audio) return;
  if (p && !muted) { seekAudio(); audio.play().catch(() => {}); } else audio.pause();
}
const ui = document.getElementById('ui');
if (capture) ui.remove();
else {
  const bar = document.getElementById('scrub'), tl = document.getElementById('time'), btn = document.getElementById('play');
  document.getElementById('marks').innerHTML = BEATS.map((b, i) => `<span style="left:${(b.t0 / DUR) * 100}%">${i + 1} ${b.label}</span>`).join('');
  bar.max = DUR; bar.step = 0.01;
  const scn = document.getElementById('scn');
  scn.textContent = SC.id === 'city' ? 'Try 70 km/h (h)' : 'Back to 32 km/h (h)';
  scn.addEventListener('click', () => { const u = new URL(location.href); u.searchParams.set('scenario', SC.id === 'city' ? 'highway' : 'city'); location.href = u.href; });
  bar.addEventListener('input', () => { t = +bar.value; setPlaying(false); });
  btn.addEventListener('click', () => setPlaying(!playing));
  addEventListener('keydown', (e) => {
    if (e.code === 'Space') { setPlaying(!playing); e.preventDefault(); }
    if (e.code === 'ArrowRight') { t = Math.min(DUR, t + 1); seekAudio(); }
    if (e.code === 'ArrowLeft') { t = Math.max(0, t - 1); seekAudio(); }
    if (e.key >= '1' && e.key <= '8') { t = BEATS[+e.key - 1].t0; seekAudio(); }
    if (e.key === 'h') { const u = new URL(location.href); u.searchParams.set('scenario', SC.id === 'city' ? 'highway' : 'city'); location.href = u.href; }
    if (e.key === 'm') { muted = !muted; if (muted) audio.pause(); else if (playing) setPlaying(true); }
    if (e.key === 'o') { orbit.enabled = !orbit.enabled; camera.clearViewOffset(); camera.updateProjectionMatrix(); }
  });
  setInterval(() => {
    bar.value = t; btn.textContent = playing ? 'Pause' : 'Play ▶';
    document.getElementById('time').textContent = `${SC.kmh} km/h · ${t.toFixed(2)} / ${DUR.toFixed(2)} s${muted ? '  · muted' : ''}${orbit.enabled ? '  · free orbit' : ''}`;
  }, 50);
}
function loop(now) {
  const dt = Math.min(0.1, (now - last) / 1000); last = now;
  if (playing) {
    t += dt;                                                         // picture clock leads
    if (audio && !muted && !audio.paused && Math.abs(audio.currentTime - t) > 0.08) audio.currentTime = t;  // audio follows
    if (t >= DUR - 0.01) { t = 0; seekAudio(); if (audio && !muted) audio.play().catch(() => {}); }
  }
  apply(t);
  requestAnimationFrame(loop);
}
if (capture) { window.__setT = (x) => { apply(x); return true; }; apply(t); }
else requestAnimationFrame(loop);
window.__DUR = DUR;
window.__ready = true;
