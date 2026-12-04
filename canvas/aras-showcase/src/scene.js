// Scene: road, threat corridor, motorcycle with Aras hardware, lead car, traffic.
// Rendering mode comes from the style tokens: schematic | solid | wire.
import * as THREE from 'three';
import { mergeGeometries } from 'three/addons/utils/BufferGeometryUtils.js';
import { EffectComposer } from 'three/addons/postprocessing/EffectComposer.js';
import { RenderPass } from 'three/addons/postprocessing/RenderPass.js';
import { UnrealBloomPass } from 'three/addons/postprocessing/UnrealBloomPass.js';
import { OutputPass } from 'three/addons/postprocessing/OutputPass.js';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { carGeometries } from './bike.js';

// Real Aras thresholds (README / report)
export const ARAS = { TTC: 2.0, LANE_HALF_WIDTH: 1.0, BRAKE_MIN_KMH: 5, BRAKE_MAX_KMH: 50 };

function styled(geo, S, role) {
  const roleColor = {
    bike: S.line, rider: S.line, hw: S.hw, car: S.lineDim, threat: S.threat, road: S.lineDim,
  }[role];
  const group = new THREE.Group();
  if (S.sceneMode === 'schematic') {
    group.add(new THREE.Mesh(geo, new THREE.MeshBasicMaterial({
      color: S.fill, polygonOffset: true, polygonOffsetFactor: 1, polygonOffsetUnits: 1 })));
    group.add(new THREE.LineSegments(new THREE.EdgesGeometry(geo, 25),
      new THREE.LineBasicMaterial({ color: roleColor })));
  } else if (S.sceneMode === 'solid') {
    const fill = { bike: '#4caf50', rider: '#9ccc9f', hw: '#ffffff', car: '#2196f3', threat: '#f44336' }[role] || S.fill;
    group.add(new THREE.Mesh(geo, new THREE.MeshStandardMaterial({
      color: fill, roughness: 0.55, metalness: 0.15, transparent: role === 'car', opacity: role === 'car' ? 0.55 : 1 })));
    group.add(new THREE.LineSegments(new THREE.EdgesGeometry(geo, 30),
      new THREE.LineBasicMaterial({ color: '#000000', transparent: true, opacity: 0.35 })));
  } else { // wire: light lines, no faces
    group.add(new THREE.LineSegments(new THREE.EdgesGeometry(geo, 20),
      new THREE.LineBasicMaterial({ color: (role === 'bike' || role === 'rider') ? S.line : roleColor,
        transparent: true, opacity: role === 'car' ? 0.45 : 0.95, blending: THREE.AdditiveBlending, depthWrite: false })));
  }
  return group;
}

function road(S) {
  const g = new THREE.Group();
  const plane = new THREE.Mesh(new THREE.PlaneGeometry(400, 400),
    new THREE.MeshBasicMaterial({ color: S.sceneMode === 'solid' ? '#0b0b1e' : S.bg }));
  plane.rotation.x = -Math.PI / 2; plane.position.y = -0.002; g.add(plane);
  if (S.sceneMode !== 'solid' || true) {
    const grid = new THREE.GridHelper(400, 200, S.lineDim, S.lineDim);
    grid.material.transparent = true; grid.material.opacity = S.sceneMode === 'solid' ? 0.35 : 0.5;
    g.add(grid);
  }
  // lane markings: 3 lanes, 3.5 m, bike in the middle lane
  const dashMat = new THREE.LineBasicMaterial({ color: S.line, transparent: true, opacity: 0.55 });
  const pts = [];
  for (const x of [-1.75, 1.75]) for (let z = 30; z > -150; z -= 6) pts.push(x, 0.01, z, x, 0.01, z - 3);
  for (const x of [-5.25, 5.25]) pts.push(x, 0.01, 30, x, 0.01, -150);
  const dg = new THREE.BufferGeometry(); dg.setAttribute('position', new THREE.Float32BufferAttribute(pts, 3));
  g.add(new THREE.LineSegments(dg, dashMat));
  return g;
}

function corridor(S, length = 25) {
  const w = ARAS.LANE_HALF_WIDTH;
  const g = new THREE.Group();
  const fill = new THREE.Mesh(new THREE.PlaneGeometry(2 * w, length),
    new THREE.MeshBasicMaterial({ color: S.threat, transparent: true, opacity: 0.10, depthWrite: false }));
  fill.rotation.x = -Math.PI / 2; fill.position.set(0, 0.012, -length / 2 - 0.9); g.add(fill);
  const o = [[-w, -0.9], [w, -0.9], [w, -length - 0.9], [-w, -length - 0.9]];
  const pts = []; for (let i = 0; i < 4; i++) { const a = o[i], b = o[(i + 1) % 4]; pts.push(a[0], 0.015, a[1], b[0], 0.015, b[1]); }
  const lg = new THREE.BufferGeometry(); lg.setAttribute('position', new THREE.Float32BufferAttribute(pts, 3));
  g.add(new THREE.LineSegments(lg, new THREE.LineBasicMaterial({ color: S.threat })));
  g.userData.fill = fill;
  return g;
}

export async function buildScene(S, { width, height, canvas, assetBase }) {
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true });
  renderer.setPixelRatio(1);
  renderer.setSize(width, height, false);
  renderer.setClearColor(S.bg);

  const scene = new THREE.Scene();
  scene.background = new THREE.Color(S.bg);
  scene.fog = new THREE.Fog(S.bg, 18, 75);
  if (S.sceneMode === 'solid') {
    scene.add(new THREE.HemisphereLight('#c8d4ff', '#080816', 1.6));
    const d = new THREE.DirectionalLight('#ffffff', 1.4); d.position.set(4, 8, 3); scene.add(d);
  }

  scene.add(road(S));
  const corr = corridor(S); scene.add(corr);

  // motorcycle + hardware
  // motorcycle + rider + Aras hardware, posed and mounted in Blender (assets/models/aras_rider.blend)
  const bike = new THREE.Group();
  const gltf = await new GLTFLoader().loadAsync(assetBase + 'models/aras_rider.glb');
  gltf.scene.updateMatrixWorld(true);
  bike.userData.parts = {};
  gltf.scene.traverse((o) => {
    if (!o.isMesh) return;
    const name = (o.parent && o.parent.type !== 'Scene' && !o.name.startsWith('HW_') ? o.parent.name : o.name) || o.name;
    const role = /^HW_/.test(name) ? 'hw' : /Rider|Helmet/i.test(name) ? 'rider' : 'bike';
    const g = o.geometry.clone(); g.applyMatrix4(o.matrixWorld);
    const part = styled(g, S, role); part.name = name;
    bike.add(part);
    if (role === 'hw') bike.userData.parts[name] = part;
  });
  scene.add(bike);

  // lead car (the threat) and traffic
  const carGeo = mergeGeometries(carGeometries().map((g) => g.toNonIndexed()));
  const lead = styled(carGeo, S, 'threat'); scene.add(lead);
  const traffic = [[-3.5, -16], [-3.5, -34], [3.5, -24], [3.5, 9]].map(([x, z]) => {
    const c = styled(carGeo, S, 'car'); c.position.set(x, 0, z); scene.add(c); return c;
  });

  const camera = new THREE.PerspectiveCamera(32, width / height, 0.1, 400);

  const composer = new EffectComposer(renderer);
  composer.addPass(new RenderPass(scene, camera));
  if (S.bloom > 0) composer.addPass(new UnrealBloomPass(new THREE.Vector2(width, height), S.bloom, 0.35, 0.55));
  composer.addPass(new OutputPass());

  // world-space box of an object → screen rect in CSS px
  function screenRect(obj) {
    const box = new THREE.Box3().setFromObject(obj);
    const xs = [], ys = [];
    for (const x of [box.min.x, box.max.x]) for (const y of [box.min.y, box.max.y]) for (const z of [box.min.z, box.max.z]) {
      const p = new THREE.Vector3(x, y, z).project(camera);
      xs.push((p.x + 1) / 2 * width); ys.push((1 - p.y) / 2 * height);
    }
    return { x0: Math.min(...xs), y0: Math.min(...ys), x1: Math.max(...xs), y1: Math.max(...ys) };
  }

  return { renderer, scene, camera, composer, bike, lead, traffic, corridor: corr, screenRect,
    render: () => composer.render() };
}
