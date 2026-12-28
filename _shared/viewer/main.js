import * as THREE from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { RoomEnvironment } from 'three/examples/jsm/environments/RoomEnvironment.js';

const M = window.MODEL, $ = s => document.querySelector(s);
const bytes = b64 => Uint8Array.from(atob(b64), c => c.charCodeAt(0)).buffer;
const canvas = $('#c');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, preserveDrawingBuffer: true, ...(window.GL_OPTS || {}) });
renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
renderer.toneMapping = THREE.ACESFilmicToneMapping;
renderer.toneMappingExposure = M.exposure ?? 0.86;
renderer.shadowMap.enabled = true;
renderer.shadowMap.type = THREE.PCFSoftShadowMap;
const scene = new THREE.Scene();
scene.background = new THREE.Color('#e6e1d8');
const pm = new THREE.PMREMGenerator(renderer);
scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture;
scene.environmentIntensity = 0.55;
const cam = new THREE.PerspectiveCamera(32, 1, 0.01, 200);
const ctl = new OrbitControls(cam, canvas);
ctl.enableDamping = true; ctl.autoRotate = true; ctl.autoRotateSpeed = 0.9; ctl.maxPolarAngle = M.fromBelow ? Math.PI : 1.62;
const moving = [];
let R = 1, C = new THREE.Vector3(), root, goal = null, box;

const VIEWS = { '3/4': [-.62, .5, 1], Front: [0, .1, 1], Side: [1, .1, 0], Back: [.5, .42, -1], Top: [0, 1, .001] };
function place(d, now) {
  const v = new THREE.Vector3(...d).normalize(), a = cam.aspect;
  // fit the item's box, in the room left beside the text panel
  const q = new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().lookAt(v, new THREE.Vector3(), new THREE.Vector3(0, 1, 0)));
  const X = new THREE.Vector3(1, 0, 0).applyQuaternion(q), Y = new THREE.Vector3(0, 1, 0).applyQuaternion(q);
  const ty = Math.tan(cam.fov * Math.PI / 360) * .84, tx = Math.tan(cam.fov * Math.PI / 360) * a * .72;
  let D = 0;
  for (let i = 0; i < 8; i++) {
    const p = new THREE.Vector3(i & 1 ? box.max.x : box.min.x, i & 2 ? box.max.y : box.min.y, i & 4 ? box.max.z : box.min.z).sub(C);
    D = Math.max(D, Math.abs(p.dot(X)) / tx + p.dot(v), Math.abs(p.dot(Y)) / ty + p.dot(v));
  }
  goal = C.clone().addScaledVector(v, D);
  if (now) { cam.position.copy(goal); goal = null; ctl.update(); }
}
function resize() {
  const w = innerWidth, h = innerHeight;
  renderer.setSize(w, h, false); cam.aspect = w / h;
  const off = w > 900 ? Math.min(w * .13, 200) : 0, up = w > 900 ? 0 : -h * .09;
  cam.setViewOffset(w, h, -off, -up, w, h);
  cam.updateProjectionMatrix();
}
addEventListener('resize', resize);

new GLTFLoader().parse(bytes(M.glb), '', g => {
  root = g.scene; scene.add(root);
  box = new THREE.Box3().setFromObject(root); box.getCenter(C); R = box.getSize(new THREE.Vector3()).length() / 2;
  const mats = {};
  root.traverse(o => {
    if (!o.isMesh) return;
    const see = o.material.transparent;
    o.castShadow = !see; o.receiveShadow = true;
    mats[o.material.name] = o.material;
    for (const t of ['map', 'normalMap', 'roughnessMap']) if (o.material[t]) o.material[t].anisotropy = 8;
  });
  const sun = new THREE.DirectionalLight('#fff1de', 2.6);
  sun.position.copy(C).add(new THREE.Vector3(-1.6, 2.6, 1.9).multiplyScalar(R)); sun.target.position.copy(C);
  sun.castShadow = true; sun.shadow.mapSize.set(2048, 2048); sun.shadow.radius = 5;
  sun.shadow.bias = -0.0004; sun.shadow.normalBias = R * .006;
  Object.assign(sun.shadow.camera, { left: -R * 1.5, right: R * 1.5, top: R * 1.5, bottom: -R * 1.5, near: R * .5, far: R * 7 });
  scene.add(sun, sun.target);
  const floor = new THREE.Mesh(new THREE.CircleGeometry(R * 30, 64), new THREE.ShadowMaterial({ opacity: .20, color: '#3b2f22' }));
  floor.rotation.x = -Math.PI / 2; floor.position.y = box.min.y - .001; floor.receiveShadow = true; scene.add(floor);
  // soft contact shadow under the footprint
  const S = box.getSize(new THREE.Vector3()), N = 128, k = 1.7, px = new Uint8Array(N * N * 4), sm = (d, w) => 1 / (1 + Math.exp(d / w));
  for (let j = 0; j < N; j++) for (let i = 0; i < N; i++) {
    const x = Math.abs(i / (N - 1) * 2 - 1) * k * .5 * (S.x + R * .3), z = Math.abs(j / (N - 1) * 2 - 1) * k * .5 * (S.z + R * .3), w = R * .045;
    px.set([42, 34, 26, 120 * sm(x - S.x / 2, w) * sm(z - S.z / 2, w)], (j * N + i) * 4);
  }
  const ct = new THREE.DataTexture(px, N, N); ct.colorSpace = THREE.SRGBColorSpace; ct.magFilter = ct.minFilter = THREE.LinearFilter; ct.needsUpdate = true;
  const cs = new THREE.Mesh(new THREE.PlaneGeometry(k * (S.x + R * .3), k * (S.z + R * .3)), new THREE.MeshBasicMaterial({ map: ct, transparent: true, depthWrite: false, toneMapped: false }));
  if (!M.noContact) { cs.rotation.x = -Math.PI / 2; cs.position.set(C.x, box.min.y - .0005, C.z); scene.add(cs); }
  cam.near = R / 50; cam.far = R * 60; ctl.minDistance = R * .4; ctl.maxDistance = R * 9; ctl.target.copy(C);
  resize(); place(M.hero || VIEWS['3/4'], true);

  const vs = $('#views');
  for (const k in VIEWS) { const b = document.createElement('button'); b.textContent = k; b.onclick = () => { ctl.autoRotate = false; $('#spin').setAttribute('aria-pressed', 'false'); place(VIEWS[k]); }; vs.append(b); }
  $('#spin').onclick = e => { ctl.autoRotate = !ctl.autoRotate; e.currentTarget.setAttribute('aria-pressed', ctl.autoRotate); };
  const sw = $('#swatches');
  for (const s of M.swatches || []) {
    const row = document.createElement('div'); row.className = 'row';
    const l = document.createElement('span'); l.textContent = s.label; row.append(l);
    const m = mats[s.material]; if (!m) continue;
    const orig = m.color.clone(), so = m.sheenColor && m.sheenColor.clone();
    s.colors.forEach((c, i) => {
      const b = document.createElement('button'); b.className = 'dot'; b.style.background = (s.show || s.colors)[i]; b.title = b.style.background; b.setAttribute('aria-label', s.label + ' ' + c); b.setAttribute('aria-pressed', i === 0);
      b.onclick = () => { if (i === 0) { m.color.copy(orig); so && m.sheenColor.copy(so); } else { m.color.set(c); so && m.sheenColor.set(c); } row.querySelectorAll('.dot').forEach(x => x.setAttribute('aria-pressed', x === b)); };
      row.append(b);
    });
    sw.append(row);
  }
  for (const mv of M.moves || []) {
    const nodes = (Array.isArray(mv.node) ? mv.node : [mv.node]).map(n => root.getObjectByName(n)).filter(Boolean);
    if (!nodes.length) continue;
    const from = nodes.map(n => ({ p: n.position.clone(), r: n.rotation.clone() }));
    const b = document.createElement('button'); b.textContent = mv.label; b.setAttribute('aria-pressed', false); b.className = 'move';
    const st = { t: 0, to: 0, set(t) { nodes.forEach((n, i) => { const e = t * t * (3 - 2 * t), a = (mv.turn || [0, 0, 0]).map(d => d * Math.PI / 180 * e), s = (mv.slide || [0, 0, 0]).map(d => d * e);
      n.rotation.set(from[i].r.x + a[0], from[i].r.y + a[1], from[i].r.z + a[2]); n.position.set(from[i].p.x + s[0], from[i].p.y + s[1], from[i].p.z + s[2]); }); } };
    b.onclick = () => { st.to = 1 - st.to; b.textContent = st.to ? mv.back : mv.label; b.setAttribute('aria-pressed', !!st.to); };
    moving.push(st); $('#moves').append(b);
  }
  document.body.classList.add('ready');
  window.VIEWER = { moving, THREE, scene, cam, ctl, renderer, place, VIEWS, box, mats };
}, e => { $('#msg').textContent = 'This model could not be read: ' + e.message; });

ctl.addEventListener('start', () => { goal = null; });
function tick() {
  if (goal) { cam.position.lerp(goal, .12); if (cam.position.distanceTo(goal) < R * .004) goal = null; }
  for (const m of moving) if (m.t !== m.to) { m.t = m.to > m.t ? Math.min(1, m.t + .022) : Math.max(0, m.t - .022); m.set(m.t); }
  ctl.update(); renderer.render(scene, cam);
  if (!window.STOP) requestAnimationFrame(tick);
}
resize(); tick();
