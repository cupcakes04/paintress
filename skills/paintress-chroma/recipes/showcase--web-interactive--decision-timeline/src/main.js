// Player: play/scrub; ?capture=1 disables UI and exposes window.__setT(t) for frame capture.
import * as THREE from 'three';
import { at, DUR } from './timeline.js';
import { hudSVG } from './hud.js';
const TOK = { bg: '#000000', line: '#ff6a1a', yes: '#79ffad' };   // from the chosen style pack
const W = 1920, H = 1080, q = new URLSearchParams(location.search), capture = q.has('capture');
const renderer = new THREE.WebGLRenderer({ canvas: document.getElementById('gl'), antialias: true, preserveDrawingBuffer: true });
renderer.setSize(W, H, false); renderer.localClippingEnabled = true;
const scene = new THREE.Scene(); scene.background = new THREE.Color(TOK.bg); scene.fog = new THREE.Fog(TOK.bg, 15, 70);
const clip = new THREE.Plane(new THREE.Vector3(0, 0, 1), 1e6);                     // scan-in: show z >= plane
const lines = (geo, color) => new THREE.LineSegments(new THREE.EdgesGeometry(geo), new THREE.LineBasicMaterial({ color, clippingPlanes: [clip] }));
const grid = new THREE.GridHelper(400, 200, TOK.line, '#3a1a08'); grid.position.z = -150; grid.material.clippingPlanes = [clip]; scene.add(grid);
const subject = lines(new THREE.BoxGeometry(0.8, 1.2, 2), TOK.line); subject.position.y = 0.6; scene.add(subject);
const obstacle = lines(new THREE.BoxGeometry(1.8, 1.4, 4.4), '#ff2b2b'); obstacle.position.set(0, 0.7, -60); scene.add(obstacle);
const camera = new THREE.PerspectiveCamera(32, W / H, 0.1, 400);
const v = (a, z) => new THREE.Vector3(a[0], a[1], a[2] + z);
function apply(t) {
  const s = at(t);
  subject.position.z = s.ph.z;
  clip.constant = s.scan === null ? 1e6 : -(s.ph.z + s.scan);
  camera.position.copy(v(s.cam.pos, s.ph.z)); camera.lookAt(v(s.cam.look, s.ph.z));
  renderer.render(scene, camera);
  document.getElementById('hud').innerHTML = hudSVG(s, TOK);
}
let t = 0, last = performance.now(), playing = !capture;
if (capture) { window.__setT = (x) => { apply(x); return true; }; apply(0); }
else requestAnimationFrame(function loop(now) { if (playing) t = (t + (now - last) / 1000) % DUR; last = now; apply(t); requestAnimationFrame(loop); });
addEventListener('keydown', (e) => { if (e.code === 'Space') playing = !playing; });
window.__DUR = DUR; window.__ready = true;
