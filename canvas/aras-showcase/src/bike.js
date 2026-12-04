// Procedural motorcycle (stylised, ~2.1 m) + Aras hardware mounts from the real STLs.
// Local frame: forward = -z, up = +y, right = +x. Ground at y = 0.
import * as THREE from 'three';
import { STLLoader } from 'three/addons/loaders/STLLoader.js';

const V = (x, y, z) => new THREE.Vector3(x, y, z);

// cylinder between two points
function tube(a, b, r) {
  const dir = new THREE.Vector3().subVectors(b, a);
  const g = new THREE.CylinderGeometry(r, r, dir.length(), 12);
  g.translate(0, dir.length() / 2, 0);
  g.applyQuaternion(new THREE.Quaternion().setFromUnitVectors(V(0, 1, 0), dir.clone().normalize()));
  g.translate(a.x, a.y, a.z);
  return g;
}

function wheel(z) {
  const geos = [];
  const tyre = new THREE.TorusGeometry(0.30, 0.055, 10, 48);
  tyre.rotateY(Math.PI / 2);
  geos.push(tyre);
  const rim = new THREE.TorusGeometry(0.205, 0.012, 6, 48);
  rim.rotateY(Math.PI / 2);
  geos.push(rim);
  for (let i = 0; i < 5; i++) {
    const a = (i / 5) * Math.PI * 2;
    geos.push(tube(V(0, 0, 0), V(0, Math.sin(a) * 0.2, Math.cos(a) * 0.2), 0.008));
  }
  for (const sx of [-0.07, 0.07]) {
    const disc = new THREE.CylinderGeometry(0.15, 0.15, 0.008, 32);
    disc.rotateZ(Math.PI / 2);
    disc.translate(sx, 0, 0);
    geos.push(disc);
  }
  geos.forEach((g) => g.translate(0, 0.31, z));
  return geos;
}

export function bikeGeometries() {
  const g = [];
  g.push(...wheel(0.70), ...wheel(-0.72));
  const head = V(0, 0.98, -0.46);
  // fork
  for (const x of [-0.09, 0.09]) g.push(tube(V(x, 0.31, -0.72), V(x, 1.0, -0.45), 0.024));
  // handlebar + risers
  g.push(tube(V(-0.36, 1.10, -0.38), V(0.36, 1.10, -0.38), 0.015));
  g.push(tube(V(0, 1.0, -0.45), V(0, 1.10, -0.40), 0.02));
  // frame
  g.push(tube(head, V(0, 0.62, 0.06), 0.03));
  g.push(tube(head, V(0, 0.90, 0.12), 0.026));
  g.push(tube(V(0, 0.90, 0.12), V(0, 0.60, 0.12), 0.026));
  // swingarm + shock
  for (const x of [-0.1, 0.1]) g.push(tube(V(x, 0.46, 0.10), V(x, 0.31, 0.70), 0.022));
  g.push(tube(V(0, 0.80, 0.14), V(0, 0.46, 0.42), 0.02));
  // engine
  const eng = new THREE.BoxGeometry(0.30, 0.36, 0.46); eng.translate(0, 0.50, -0.12); g.push(eng);
  const cyl = new THREE.BoxGeometry(0.34, 0.20, 0.22); cyl.rotateX(-0.35); cyl.translate(0, 0.72, -0.26); g.push(cyl);
  // tank
  const tank = new THREE.SphereGeometry(1, 20, 12); tank.scale(0.19, 0.13, 0.30); tank.translate(0, 0.98, -0.16); g.push(tank);
  // seat + tail
  const seat = new THREE.BoxGeometry(0.26, 0.08, 0.46); seat.rotateX(-0.08); seat.translate(0, 0.93, 0.24); g.push(seat);
  const tail = new THREE.CylinderGeometry(0.06, 0.13, 0.42, 4, 1); tail.rotateX(Math.PI / 2 - 0.25); tail.rotateZ(Math.PI / 4);
  tail.translate(0, 1.0, 0.58); g.push(tail);
  // headlight + front cowl
  const hl = new THREE.CylinderGeometry(0.085, 0.085, 0.09, 20); hl.rotateX(Math.PI / 2); hl.translate(0, 0.92, -0.60); g.push(hl);
  // exhaust
  g.push(tube(V(0.12, 0.32, -0.05), V(0.17, 0.56, 0.74), 0.05));
  // mirrors
  for (const x of [-0.30, 0.30]) {
    g.push(tube(V(x * 0.8, 1.10, -0.38), V(x, 1.26, -0.40), 0.008));
    const m = new THREE.BoxGeometry(0.11, 0.06, 0.02); m.translate(x, 1.28, -0.40); g.push(m);
  }
  return g;
}

// Aras hardware: real STLs (mm), placed where they'd sit on a motorcycle.
const HW = [
  // front radar + camera mount, under the headlight, facing forward
  { file: 'radar/radar_cam_1.STL', pos: [0, 0.76, -0.64], rot: [0, 0, 0] },
  { file: 'radar/radar_cam_2.STL', pos: [0, 0.76, -0.67], rot: [0, 0, 0] },
  { file: 'radar/radar_cam_3.STL', pos: [0, 0.84, -0.68], rot: [0, 0, 0] },
  // rear radar, under the tail, facing back
  { file: 'radar/back_radar_1.STL', pos: [0, 0.80, 0.80], rot: [0, Math.PI, 0] },
  { file: 'radar/back_radar_2.STL', pos: [0, 0.80, 0.83], rot: [0, Math.PI, 0] },
  // black box (compute, GPS, IMU, speaker) on the tail
  { file: 'black_box/TPU/Shell.stl', pos: [0, 1.17, 0.55], rot: [-Math.PI / 2, 0, 0] },
  // brake actuator by the right grip
  { file: 'actuator/Casing.stl', pos: [0.26, 1.02, -0.34], rot: [0, 0, 0] },
];

export async function loadHardware(baseUrl) {
  const loader = new STLLoader();
  const out = [];
  for (const h of HW) {
    const geo = await loader.loadAsync(baseUrl + h.file);
    geo.center();
    geo.scale(0.001, 0.001, 0.001);
    geo.rotateX(h.rot[0]); geo.rotateY(h.rot[1]); geo.rotateZ(h.rot[2]);
    geo.translate(...h.pos);
    out.push({ file: h.file, geo });
  }
  return out;
}

export function carGeometries(w = 1.8, d = 4.5) {
  const g = [];
  const body = new THREE.BoxGeometry(w, 0.62, d); body.translate(0, 0.55, 0); g.push(body);
  const cab = new THREE.BoxGeometry(w * 0.86, 0.52, d * 0.48); cab.translate(0, 1.12, 0.15); g.push(cab);
  for (const sx of [-1, 1]) for (const sz of [-1, 1]) {
    const wh = new THREE.CylinderGeometry(0.33, 0.33, 0.22, 20); wh.rotateZ(Math.PI / 2);
    wh.translate(sx * (w / 2 - 0.08), 0.33, sz * (d / 2 - 0.85)); g.push(wh);
  }
  return g;
}
