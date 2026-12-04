// Entry. ?style=magi|aras|holo  &frame=vote (only the key frame exists so far)
import { STYLES } from './styles.js';
import { buildScene } from './scene.js';
import { hudSVG } from './hud.js';

const q = new URLSearchParams(location.search);
const S = STYLES[q.get('style') || 'magi'];
const W = 1920, H = 1080;

// fit the 1920x1080 stage to the window
function fit() {
  const s = Math.min(innerWidth / W, innerHeight / H);
  document.getElementById('stage').style.transform = `scale(${s})`;
}
addEventListener('resize', fit); fit();

await Promise.all([
  document.fonts.load("900 40px 'SerifC'"), document.fonts.load("900 40px 'ArchivoV'"), document.fonts.load("600 40px 'Mono'"),
]);

const world = await buildScene(S, { width: W, height: H, canvas: document.getElementById('gl'), assetBase: '../assets/cad/' });

// Key frame: the vote locks. Bike at origin, 32 km/h; lead car braking hard ahead.
const st = {
  t: 4.62, cls: 'CAR', conf: 0.91, dist: 11.4, closing: -6.2, kmh: 32, lean: 2,
  votes: { vision: 'yes', radar: 'yes', ego: 'yes' },
};
st.ttc = st.dist / Math.abs(st.closing);
world.lead.position.set(0, 0, -(0.75 + st.dist + 2.25)); // bike front + gap + half car length

const cam = world.camera;
cam.position.set(2.75, 1.95, 5.4);
cam.lookAt(-0.1, 0.8, -4.0);
cam.setViewOffset(W, H, 300, 30, W, H); // push the scene left/up: bike left third, HUD cluster right
world.render();

st.leadRect = world.screenRect(world.lead);
document.getElementById('hud').innerHTML = hudSVG(S, st);

const fx = document.getElementById('fx');
const layers = [];
if (S.scanlines > 0) layers.push(`repeating-linear-gradient(to bottom, rgba(0,0,0,0) 0 2px, rgba(0,0,0,${S.scanlines * 3}) 2px 3px)`);
layers.push('radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 55%, rgba(0,0,0,0.55) 100%)');
fx.style.background = layers.join(',');

window.__ready = true;
