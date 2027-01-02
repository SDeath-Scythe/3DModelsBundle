import * as THREE from 'three';
import { OrbitControls } from 'three/examples/jsm/controls/OrbitControls.js';
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js';
import { Reflector } from 'three/examples/jsm/objects/Reflector.js';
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
ctl.enableDamping = true; ctl.autoRotate = true; ctl.autoRotateSpeed = 0.9; ctl.maxPolarAngle = M.fromBelow || (M.hero && M.hero[1] < -.2) ? Math.PI : 1.62;
const moving = [], walls = [], away = new THREE.Vector3();
let R = 1, C = new THREE.Vector3(), root, goal = null, box, sun, indoors = false, walk = null;
const doors = [], keys = new Set(), ray = new THREE.Raycaster();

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
// stand inside a room at eye height and look around
function enter(p) {
  indoors = true; goal = walk = null; ctl.autoRotate = false; $('#spin').setAttribute('aria-pressed', 'false');
  const e = new THREE.Vector3(...p.eye), d = new THREE.Vector3(...p.look).sub(e).normalize();
  ctl.minDistance = 0; ctl.enableZoom = ctl.enablePan = false; ctl.rotateSpeed = -.35; ctl.maxPolarAngle = Math.PI * .85;
  cam.fov = 62; cam.near = .06; ctl.target.copy(e).addScaledVector(d, .02); cam.position.copy(e);
  if (!M.outside) { sun.castShadow = false; sun.intensity = .7; scene.environmentIntensity = .95; }
  document.body.classList.add('in'); resize(); ctl.update();
}
function leave() {
  if (!indoors) return;
  indoors = false; walk = null; ctl.minDistance = R * .4; ctl.enableZoom = ctl.enablePan = true; ctl.rotateSpeed = 1; ctl.maxPolarAngle = 1.62;
  cam.fov = 32; cam.near = R / 50; ctl.target.copy(C);
  sun.castShadow = true; sun.intensity = 2.6; scene.environmentIntensity = .55;
  document.body.classList.remove('in'); resize(); place(M.hero || VIEWS['3/4'], true);
}
// indoors: tap the floor to walk there, tap a door to open or close it
const shown = o => { for (; o; o = o.parent) if (!o.visible) return false; return true; };
function first(from, dir, far = 60) {
  ray.set(from, dir); ray.near = 0; ray.far = far;
  return ray.intersectObject(root, true).find(h => shown(h.object));
}
function tap(x, y) {
  const p = new THREE.Vector3(x / innerWidth * 2 - 1, 1 - y / innerHeight * 2, .5).unproject(cam), d = p.sub(cam.position).normalize(), h = first(cam.position, d);
  if (!h) return;
  for (let o = h.object; o; o = o.parent) { const q = doors.find(q => q.nodes.includes(o)); if (q) return q.b.click(); }
  // floors = heights you can stand on, for a place with a raised platform
  const f = (M.floors || []).find(f => Math.abs(h.point.y - f) < .08);
  if (f !== undefined) walk = new THREE.Vector3(h.point.x, f + 1.6, h.point.z);
  else if (!M.floors && h.point.y < box.min.y + .08) walk = new THREE.Vector3(h.point.x, cam.position.y, h.point.z);
}
let down = null;
canvas.addEventListener('pointerdown', e => { down = [e.clientX, e.clientY, Date.now()]; });
canvas.addEventListener('pointerup', e => { if (indoors && down && Math.hypot(e.clientX - down[0], e.clientY - down[1]) < 7 && Date.now() - down[2] < 400) tap(e.clientX, e.clientY); down = null; });
const WASD = { ArrowUp: 1, w: 1, W: 1, ArrowDown: -1, s: -1, S: -1 };
addEventListener('keydown', e => { if (indoors && WASD[e.key]) { keys.add(WASD[e.key]); walk = null; e.preventDefault(); } });
addEventListener('keyup', e => keys.delete(WASD[e.key]));
function step() {
  const m = new THREE.Vector3();
  if (walk) {
    m.copy(walk).sub(cam.position); const L = m.length();
    if (L < .02) { walk = null; return; }
    m.setLength(Math.min(L, .045));
  } else for (const k of keys) {
    const d = new THREE.Vector3().subVectors(ctl.target, cam.position).setY(0).normalize().multiplyScalar(k), low = cam.position.clone(); low.y -= .7;
    if (!first(low, d, .4) && !first(cam.position, d, .4)) m.addScaledVector(d, .035);
  }
  cam.position.add(m); ctl.target.add(m);
}
function resize() {
  const w = innerWidth, h = innerHeight;
  renderer.setSize(w, h, false); cam.aspect = w / h;
  const off = w > 900 && !indoors ? Math.min(w * .13, 200) : 0, up = w > 900 || indoors ? 0 : -h * .09;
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
  if (M.instance) {   // a building repeats the same parts hundreds of times: draw all copies of a part in one go
    root.updateMatrixWorld(true);
    const keep = new Set((M.moves || []).flatMap(m => [m, ...(m.also || [])].flatMap(k => k.node)).map(n => root.getObjectByName(THREE.PropertyBinding.sanitizeNodeName(n))).filter(Boolean)), sets = new Map();
    root.traverse(o => {
      if (!o.isMesh || o.matrixWorld.determinant() < 0) return;
      for (let q = o; q; q = q.parent) if (keep.has(q)) return;
      const k = o.geometry.uuid + o.material.uuid; sets.has(k) ? sets.get(k).push(o) : sets.set(k, [o]);
    });
    for (const a of sets.values()) if (a.length > 2) {
      const im = new THREE.InstancedMesh(a[0].geometry, a[0].material, a.length);
      a.forEach((o, i) => { im.setMatrixAt(i, o.matrixWorld); o.removeFromParent(); });
      im.castShadow = a[0].castShadow; im.receiveShadow = true; im.frustumCulled = false; im.name = a[0].name; root.add(im);
    }
  }
  if (M.mirror) {   // a room with a mirror wall: panels in one plane become one real mirror
    root.updateMatrixWorld(true);
    const sets = new Map();
    root.traverse(o => {
      if (!o.isMesh || o.material.name !== 'mirror') return;
      const b = new THREE.Box3().setFromObject(o), d = b.getSize(new THREE.Vector3()), m = b.getCenter(new THREE.Vector3());
      const ax = d.x < d.z ? 'x' : 'z', sg = m[ax] < C[ax] ? 1 : -1, at = sg > 0 ? b.max[ax] : b.min[ax], k = ax + sg + at.toFixed(3);
      o.visible = false;
      sets.has(k) ? sets.get(k).b.union(b) : sets.set(k, { b, ax, sg, at, o });
    });
    for (const { b, ax, sg, at, o } of sets.values()) {
      const d = b.getSize(new THREE.Vector3()), m = b.getCenter(new THREE.Vector3()); m[ax] = at + sg * .0008;
      const r = new Reflector(new THREE.PlaneGeometry(ax === 'x' ? d.z : d.x, d.y), { textureWidth: 1400, textureHeight: Math.round(1400 * innerHeight / innerWidth), clipBias: .001, color: 0xbcbcbc });
      r.position.copy(m); r.rotation.y = ax === 'x' ? sg * Math.PI / 2 : sg > 0 ? 0 : Math.PI; r.name = 'mirror_view';
      Object.assign(r.material, { polygonOffset: true, polygonOffsetFactor: -4, polygonOffsetUnits: -4 });
      scene.add(r); let g = o; while (g.parent && g.parent !== root) g = g.parent; g.attach(r);
    }
  }
  sun = new THREE.DirectionalLight('#fff1de', 2.6);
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
  for (const k in VIEWS) { const b = document.createElement('button'); b.textContent = k; b.onclick = () => { leave(); ctl.autoRotate = false; $('#spin').setAttribute('aria-pressed', 'false'); place(VIEWS[k]); }; vs.append(b); }
  for (const p of M.inside || []) { const b = document.createElement('button'); b.textContent = p.label; b.className = 'go'; b.onclick = () => enter(p); vs.append(b); }
  $('#spin').onclick = e => { leave(); ctl.autoRotate = !ctl.autoRotate; e.currentTarget.setAttribute('aria-pressed', ctl.autoRotate); };
  const sw = $('#swatches');
  for (const s of M.swatches || []) {
    const row = document.createElement('div'); row.className = 'row';
    const l = document.createElement('span'); l.textContent = s.label; row.append(l);
    const m = mats[s.material]; if (!m) continue;
    const orig = m.color.clone(), so = m.sheenColor && m.sheenColor.clone(); const eo = m.emissive && m.emissive.getHex() ? m.emissive.clone() : null;                       // a part that gives light changes its light too
    s.colors.forEach((c, i) => {
      const b = document.createElement('button'); b.className = 'dot'; b.style.background = (s.show || s.colors)[i]; b.title = b.style.background; b.setAttribute('aria-label', s.label + ' ' + c); b.setAttribute('aria-pressed', i === 0);
      b.onclick = () => { if (i === 0) { m.color.copy(orig); so && m.sheenColor.copy(so); eo && m.emissive.copy(eo); } else { m.color.set(c); so && m.sheenColor.set(c); eo && m.emissive.set(c); } row.querySelectorAll('.dot').forEach(x => x.setAttribute('aria-pressed', x === b)); };
      row.append(b);
    });
    sw.append(row);
  }
  for (const mv of M.moves || []) {
    // `also` lists more parts that go along with the first ones, each with its own turn and slide. `out` is a short slide that comes first, like a van door that pops out before it runs back
    const from = [mv, ...(mv.also || [])].flatMap(k => [k.node].flat().map(n => root.getObjectByName(THREE.PropertyBinding.sanitizeNodeName(n))).filter(Boolean).map(n => ({ n, k, p: n.position.clone(), r: n.rotation.clone() }))), nodes = from.map(f => f.n);
    if (!nodes.length) continue;
    const b = document.createElement('button'); b.textContent = mv.label; b.setAttribute('aria-pressed', false); b.className = 'move';
    const st = { t: 0, to: 0, set(t) { from.forEach(({ n, k, p, r }) => { const e = t * t * (3 - 2 * t), a = (k.turn || [0, 0, 0]).map(d => d * Math.PI / 180 * e), q = Math.min(1, t * 3), o = k.out || [0, 0, 0], s = (k.slide || [0, 0, 0]).map((d, i) => d * e + o[i] * q * q * (3 - 2 * q));
      n.rotation.set(r.x + a[0], r.y + a[1], r.z + a[2]); n.position.set(p.x + s[0], p.y + s[1], p.z + s[2]); }); } };
    b.onclick = () => { st.to = 1 - st.to; b.textContent = st.to ? mv.back : mv.label; b.setAttribute('aria-pressed', !!st.to); };
    doors.push({ nodes, b }); moving.push(st); $('#moves').append(b);
  }
  // a room hides the walls and the ceiling you look through
  for (const [name, n] of Object.entries(M.cutaway || {})) {
    const o = root.getObjectByName(name); if (!o) continue;
    const b = new THREE.Box3().setFromObject(o), N = new THREE.Vector3(...n), at = b.getCenter(new THREE.Vector3());
    walls.push({ o, N, at });
  }
  document.body.classList.add('ready');
  window.VIEWER = { spots: M.inside || [], doors, tap, step, enter, leave, walls, moving, THREE, scene, cam, ctl, renderer, place, VIEWS, box, mats };
}, e => { $('#msg').textContent = 'This model could not be read: ' + e.message; });

ctl.addEventListener('start', () => { goal = null; });
function tick() {
  if (goal) { cam.position.lerp(goal, .12); if (cam.position.distanceTo(goal) < R * .004) goal = null; }
  for (const m of moving) if (m.t !== m.to) { m.t = m.to > m.t ? Math.min(1, m.t + .022) : Math.max(0, m.t - .022); m.set(m.t); }
  if (indoors && (walk || keys.size)) step();
  ctl.update();
  for (const w of walls) w.o.visible = indoors || away.copy(cam.position).sub(w.at).dot(w.N) < 0;
  renderer.render(scene, cam);
  if (!window.STOP) requestAnimationFrame(tick);
}
resize(); tick();
