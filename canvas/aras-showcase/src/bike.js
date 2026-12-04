// Procedural stand-in for road traffic. The motorcycle, rider and Aras hardware are a
// Blender-made model now (assets/models/aras_rider.glb).
import * as THREE from 'three';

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
