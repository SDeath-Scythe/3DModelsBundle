// The page itself: the restaurant seen from outside, and the walk through it.
import * as THREE from './lib/three.module.min.js';
import { House, Ground, heightOf, kindOf, turnDoor, outdoors, LEVELS, KINDS, ALL, PLATFORM } from './house.js';
import { DUSK, lampLight } from './light.js';
import { guide } from './tour.js';
import { sounds } from './sound.js';

const $ = id => document.getElementById(id), clamp = (v, a, b) => Math.min(b, Math.max(a, v)), calm = matchMedia('(prefers-reduced-motion: reduce)').matches, touch = matchMedia('(hover: none), (pointer: coarse)').matches;
const plain = (() => { try { const g = window.GL_OPTS?.context || document.createElement('canvas').getContext('webgl2'), x = g.getExtension('WEBGL_debug_renderer_info'), n = String(g.getParameter(x ? x.UNMASKED_RENDERER_WEBGL : g.RENDERER)); if (!window.GL_OPTS) g.getExtension('WEBGL_lose_context')?.loseContext(); return /swiftshader|llvmpipe|software|basic render/i.test(n); } catch { return false; } })();      // the browser draws without a graphics card
const dense = Math.min(devicePixelRatio || 1, 1.5), canvas = $('c'), renderer = new THREE.WebGLRenderer({ canvas, antialias: dense < 1.5 && !plain, powerPreference: 'high-performance', ...(window.GL_OPTS || {}) });
renderer.toneMapping = THREE.AgXToneMapping; renderer.toneMappingExposure = 1.5; renderer.shadowMap.enabled = true; renderer.shadowMap.type = touch || plain ? THREE.PCFShadowMap : THREE.PCFSoftShadowMap; renderer.shadowMap.autoUpdate = false;
const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(40, 1, .06, 700), house = new House(renderer); house.sharp = plain ? 1 : touch ? 2 : 4;
const PLACES = { terrace: 'Terrace', lounge: 'Lounge', hall: 'Courtyard hall', courtyard: 'Courtyard', stairs: 'Stairs', kitchen: 'Kitchen', wash: 'Washbasins', wc1: 'Women’s toilet', wc2: 'Men’s toilet', upper_lounge: 'Upper lounge', private_room: 'Private room', roof_deck: 'Roof terrace' };
const say = ['Ground floor', 'Upper floor', 'Roof'], FLOORS = ['Ground', 'Upper', 'Roof'], MAIN = ['lounge', 'upper_lounge', 'roof_deck'];
const ABOUT = ['The lounge with its long counter, a terrace in front, and a courtyard with a fountain behind', 'More tables behind the big front window, and a private room for a group', 'Sofas and tables in the open air, over the street'];
const own = (F, i) => F.info.zones.map((z, k) => [z, k]).filter(([z]) => z.cell === F.info.zones[i].cell).map(q => q[1]);      // the parts of one room, the room itself first
const nameOf = (F, i) => PLACES[F.info.zones[i].cell];

// ---- sky, land and sun
const PAPER = new THREE.Color('#f3f1ec'), sky = new THREE.Mesh(new THREE.SphereGeometry(500, 24, 16), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, toneMapped: false, uniforms: { uDusk: DUSK }, vertexShader: 'varying vec3 d; void main() { d = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
  fragmentShader: `varying vec3 d; uniform float uDusk;
vec3 night(vec3 v) {                      // the sun has just gone down behind the building
  float h = v.y, a = .5 + .5 * dot(normalize(v.xz + 1e-5), vec2(-.42, -.91)); vec3 low = mix(vec3(.36, .33, .47), vec3(.93, .56, .36), a * a), c = mix(low, vec3(.40, .33, .50), smoothstep(-.01, .16, h)); c = mix(c, vec3(.15, .20, .40), smoothstep(.06, .42, h)); c = mix(c, vec3(.06, .09, .22), smoothstep(.35, .95, h));
  vec3 g = v * 95., i = floor(g), f = fract(g) - .5; float k = fract(sin(dot(i, vec3(12.99, 78.23, 37.72))) * 43758.5); c += vec3(.9, .92, 1.) * step(.988, k) * smoothstep(.34, .05, length(f)) * smoothstep(.14, .5, h) * (k - .985) * 60.;
  return mix(vec3(.341, .271, .353), c, smoothstep(-.02, .06, h));      // below the horizon it's the colour of the haze
}
void main() { vec3 v = normalize(d); float h = v.y; vec3 c = mix(vec3(.906, .875, .824), vec3(.47, .65, .84), smoothstep(.0, .5, h)); gl_FragColor = vec4(uDusk > 0. ? mix(c, night(v), uDusk) : c, 1.); }` }));
sky.renderOrder = 8; sky.visible = false; scene.add(sky);
function grain() {                                                         // soft patches and small specks, so that open ground doesn't look like paper
  const N = 256, d = new Uint8Array(N * N * 4), at = (n, k) => { const r = Math.sin(n * 127.1 + k * 311.7) * 43758.5453; return r - Math.floor(r); }, soft = (x, y, n) => { const u = x / N * n, v = y / N * n, a = Math.floor(u), b = Math.floor(v), f = u - a, g = v - b, s = f * f * (3 - 2 * f), t = g * g * (3 - 2 * g), q = (i, j) => at(i % n + 57 * (j % n), n); return (q(a, b) * (1 - s) + q(a + 1, b) * s) * (1 - t) + (q(a, b + 1) * (1 - s) + q(a + 1, b + 1) * s) * t; };
  for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) { const v = .80 + .10 * soft(x, y, 5) + .06 * soft(x, y, 17) + .04 * at(x + N * y, 3), i = 4 * (y * N + x); d[i] = 255 * v; d[i + 1] = 252 * v; d[i + 2] = 247 * v; d[i + 3] = 255; }
  const t = new THREE.DataTexture(d, N, N); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(24, 24); t.colorSpace = THREE.SRGBColorSpace; t.magFilter = THREE.LinearFilter; t.minFilter = THREE.LinearMipmapLinearFilter; t.generateMipmaps = true; t.anisotropy = 4; t.needsUpdate = true; return t;
}
const sand = new THREE.Mesh(new THREE.CircleGeometry(420, 64).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ color: '#cbb89c', roughness: 1, map: grain() })); sand.position.set(31, -.06, 47); sand.renderOrder = 6; sand.receiveShadow = true; sand.visible = false; scene.add(sand);

const slab = new THREE.Group(), plate = (on, x0, x1, y0, y1) => { const b = new THREE.Mesh(new THREE.BoxGeometry(x1 - x0, .3, y1 - y0), plate.mat ||= new THREE.MeshStandardMaterial({ color: '#d8d1c7', roughness: 1 })); b.position.set((x0 + x1) / 2, 0, -(y0 + y1) / 2); b.receiveShadow = true; b.userData.on = on; slab.add(b); };      // the plain slab that a floor lies on
plate([0], -8.76, 8.76, -4.8, 18.48); plate([1, 2], -8.76, 8.76, -2.4, 8.64); plate([1, 2], 2.64, 8.76, 8.64, 11.38); scene.add(slab);
const sun = new THREE.DirectionalLight('#fff0db', 3.1); sun.castShadow = true; sun.shadow.mapSize.setScalar(touch || plain ? 2048 : 4096); sun.shadow.bias = -.0004; sun.shadow.normalBias = .05; const dome = new THREE.HemisphereLight('#dfe9f5', '#b8a082', 1.5); scene.add(sun, sun.target, dome);
const light = wide => { const d = wide ? 3.6 : 1; sun.target.position.set(0, 4, 0); sun.position.set(-26 * d, 4 + 38 * d, 38 * d); Object.assign(sun.shadow.camera, wide ? { left: -132, right: 132, top: 104, bottom: -104, near: 20, far: 380 } : { left: -58, right: 58, top: 44, bottom: -40, near: 1, far: 170 }); sun.shadow.camera.updateProjectionMatrix(); sun.shadow.normalBias = wide ? .12 : .05; };      // the shadows reach across the whole neighbourhood from above, and are finer when you walk
scene.fog = new THREE.Fog('#ece2d2', 1e5, 2e5); const haze = d => { scene.fog.near = d + 45; scene.fog.far = d + (d ? 260 : 375); };        // far things fade into the light at the horizon; d is how far away you stand from the building
const far = n => { if (house.road) { house.road.visible = n > 0; house.road.userData.upTo(n); } };

// ---- day and evening
const ink = c => new THREE.Color(c), BLEND = [[scene.background = PAPER.clone(), PAPER, ink('#2b3047')], [scene.fog.color, ink('#ece2d2'), ink('#57455a')], [sun.color, ink('#fff0db'), ink('#93a7dd')], [dome.color, ink('#dfe9f5'), ink('#7487c4')], [dome.groundColor, ink('#b8a082'), ink('#54424a')]];
const tint = v => { DUSK.value = v; for (const [c, a, b] of BLEND) c.lerpColors(a, b, v); sun.intensity = 3.1 + (.42 - 3.1) * v; dome.intensity = 1.5 + (.62 - 1.5) * v; };
function evening(on) { S.eve = on; document.body.classList.toggle('eve', on); for (const b of document.querySelectorAll('.eve-switch')) { const t = on ? 'Daylight' : 'Evening'; b.setAttribute('aria-label', t); b.title = t; const w = b.querySelector('span'); if (w) w.textContent = t; } if (calm) tint(on ? 1 : 0); if (on) for (const F of holds.values()) F.evening(); redraw(3); }
function lamps() {                                                        // where light falls in the evening, read from the places of the pieces themselves
  const of = key => [house.outside, house.road].flatMap(g => g ? g.userData.at(key) : []), warm = [1, .74, .44], pale = [.95, .85, .72], spot = (key, r, s, c) => of(key).map(m => [m[9], m[11], r, s, c]);
  lampLight([...spot('street-lamp', 4.6, .85, warm), ...spot('bus-shelter', 2.2, .7, pale), [6, 6.4, 1.6, .5, warm]], [[-8.4, 8.4, 5.1, 1, 2.2, .6], ...of('shop-row').map(m => [m[9] - 7, m[9] + 7, m[11], m[8], 2.2, .75])]);
}

// ---- state
const S = { mode: 'over', pick: null, level: 0, F: null, ground: null, x: 0, y: -16, yaw: 0, pitch: 0, path: [], zone: -1, keys: new Set(), stick: [0, 0], near: null, busy: true, dirty: 3, eve: false };
const O = { yaw: .55, pitch: .36, far: 1, at: new THREE.Vector3(0, 4.6, -6.8), to: null, idle: 0 };
const redraw = (n = 2) => { S.dirty = Math.max(S.dirty, n); }; house.changed = redraw;
let W = 1, H = 1, ratio = plain ? .6 : 1, slow = 16, rest = 0;
function size() { W = innerWidth; H = innerHeight; renderer.setPixelRatio(Math.min(dense, Math.sqrt(3.7e6 / (W * H))) * ratio); renderer.setSize(W, H, false); cam.aspect = W / H; frame(); if (S.tour) tour.frame(); redraw(); }
const START = [2.6, -17.4, -.1], EYE = 1.62, near = new THREE.Vector3();

// ---- the restaurant from outside
const holds = new Map();                                                  // the floors that are in the scene
function put(F) { F.group.position.y = heightOf(KINDS.indexOf(F.kind)); if (!holds.has(F.kind)) { scene.add(F.group); holds.set(F.kind, F); } F.group.updateMatrixWorld(true); if (S.eve) F.evening(); }
function frame() {                                                        // stand far enough away to see all of it, with room for the words
  if (S.mode !== 'over') return; const tall = W < H, whole = S.pick === null, half = whole ? [12.5, 8.6] : S.pick ? [10.5, 6.5] : [11.5, 8.5]; cam.fov = tall ? 46 : 36; const v = Math.tan(cam.fov * Math.PI / 360), room = tall ? .60 : whole ? .78 : .62;
  O.dist = Math.max(half[1] / v / room, half[0] / (v * cam.aspect) / (tall ? .97 : 1.05)) + (whole ? 9 : 5); cam.updateProjectionMatrix();
  const shift = tall ? .02 : whole ? 0 : .05; cam.setViewOffset(W, H, tall || !whole ? 0 : -W * .13, H * shift, W, H);
}
const OUTWARD = new Set(['terrace', 'courtyard', 'lounge', 'upper_lounge', 'private_room', 'roof_deck']);      // the rooms that show from outside
async function show(level) {                                              // null is the whole building
  S.pick = level; S.mode = 'over'; for (const b of $('floors').children) b.setAttribute('aria-pressed', String(b.dataset.n === String(level ?? 'all')));
  $('say').hidden = level === null; if (level !== null) { $('say').innerHTML = `<b></b><p></p>`; $('say').firstChild.textContent = say[level]; $('say').lastChild.textContent = ABOUT[level] + '. Tap a spot to stand there.'; }
  $('go').firstChild.textContent = level ? 'Walk this floor ' : 'Walk in '; frame(); O.to = { y: level === null ? 4.6 : heightOf(level) + .5, z: level ? -3.4 : -6.8, pitch: level === null ? .36 : .95, yaw: level === null ? O.yaw : .3, far: 1 };
  house.outside.visible = true; house.outside.userData.upTo(level ?? ALL); far(10); light(true); sky.visible = sand.visible = true; renderer.shadowMap.needsUpdate = true;
  for (const G of holds.values()) { const n = KINDS.indexOf(G.kind), own = n === level; G.group.visible = level === null || n <= level; G.zones.forEach(z => { z.visible = own || OUTWARD.has(G.info.zones[z.userData.z].cell); for (const k of ['base', 'small', 'top']) z.userData[k].forEach(m => { m.visible = k === 'base' || (k === 'top' ? !own : own && !touch); }); }); G.doors.forEach(d => { d.want = d.open = 0; turnDoor(d); d.leaves.forEach(l => { l.o.visible = own || d.zones.some(z => z >= 0 && G.zones[z].visible); }); }); }
  slab.visible = level !== null; slab.position.y = heightOf(level ?? 0) - .19; slab.children.forEach(b => { b.visible = b.userData.on.includes(level); }); redraw(4);
}
const ease = v => { v = clamp(v, 0, 1); return v * v * (3 - 2 * v); }; let shade = 0;
function aside(eye) {                                                     // houses between you and the restaurant go down into the ground, and come back when you have turned past them
  if (!house.road) return; const Z = -6.8, D = eye && Math.hypot(eye.x, eye.z - Z), ux = eye && eye.x / D, uz = eye && (eye.z - Z) / D, half = 10 * Math.abs(uz) + 13 * Math.abs(ux), deep = (uz > 0 ? 26 : 13) * Math.abs(uz) + 10 * Math.abs(ux);      // measured from the middle of the building
  const moved = house.road.userData.lower(([x, y, hx, hy, h]) => {
    if (!eye) return 0; const z = -y, r = hx * Math.abs(uz) + hy * Math.abs(ux), q = hx * Math.abs(ux) + hy * Math.abs(uz), on = x * ux + (z - Z) * uz, off = Math.abs(x * uz - (z - Z) * ux), by = Math.hypot(Math.max(0, Math.abs(eye.x - x) - hx), Math.max(0, Math.abs(eye.z - z) - hy)), close = ease((14 - by) / 6) * ease((h + 5 - eye.y) / 3);
    if (on - q < deep - 4 || on > D) return close; const line = eye.y * (on + q - deep) / (D - deep), room = half * Math.max(0, 1 - (on - deep) / (D - deep)) + r + 1; return Math.max(close, ease((h - line + 3) / 3) * ease((room - off) / 5)); });
  if (moved) shade = performance.now();
}
function placeOver() { const c = Math.cos(O.pitch), d = O.dist * O.far; cam.position.set(O.at.x + Math.sin(O.yaw) * c * d, O.at.y + Math.sin(O.pitch) * d, O.at.z + Math.cos(O.yaw) * c * d); cam.lookAt(O.at); haze(d); aside(cam.position); }

// ---- walking
function enter(level, x, y, yaw) {                                        // start walking on a floor
  const F = holds.get(kindOf(level)); S.mode = 'walk'; S.level = level; S.F = F; S.ground = F.ground ||= new Ground(F.info, level === 0 ? house.grid : null);
  for (const G of holds.values()) { G.group.visible = true; for (const z of G.zones) for (const k of ['base', 'small', 'top']) z.userData[k].forEach(m => { m.visible = k !== 'small' || G === F; }); }
  house.outside.userData.upTo(ALL); far(10); light(false); haze(0); aside(null); renderer.shadowMap.needsUpdate = true; sky.visible = sand.visible = true; slab.visible = false; Object.assign(S, { x, y, yaw, pitch: 0, path: [], zone: -2, shown: '' }); cam.clearViewOffset(); cam.fov = W < H ? 72 : 60; cam.updateProjectionMatrix();
  $('over').hidden = true; $('walk').hidden = false; close(); redraw(4);
}
function leave() { $('over').hidden = false; $('walk').hidden = true; S.path = []; $('fade').classList.remove('on'); hint(''); close(); O.at.set(0, heightOf(S.level), -6.8); O.pitch = .6; show(S.zone < 0 ? null : S.level); }
const zoneAt = (F, x, y) => { let best = -1, d = 1e9; if (S.level === 0 && outdoors(x, y)) return -1; F.info.zones.forEach((z, i) => { const e = Math.hypot(Math.max(z.x0 - x, 0, x - z.x1), Math.max(z.y0 - y, 0, y - z.y1)) + (z.x1 - z.x0) * (z.y1 - z.y0) * 1e-6; if (e < d) { d = e; best = i; } }); return best; };
function see() {                                                          // draw only the rooms that can be seen from here
  const F = S.F, z = S.zone, on = new Set(), cell = i => F.info.zones[i].cell, from = z < 0 ? F.info.zones.map((q, i) => ['lounge', 'terrace'].includes(q.cell) ? i : -1).filter(i => i >= 0) : [z];
  for (const a of from) { on.add(a); for (const [b, ways] of Object.entries(F.info.see[a] || {})) if (ways.some(w => w.every(d => F.doors[d].open > 0))) on.add(+b); }
  if (F.order !== z) { F.order = z; F.zones.forEach((g, i) => { const own = i === z ? 0 : 2; for (const m of g.children) if (m.isMesh && !m.material.transparent) m.renderOrder = own + (m.userData.fixed ? 1 : 0); }); }      // what stands in front is drawn first, so that the walls behind it cost nothing
  F.zones.forEach((g, i) => { g.visible = on.has(i); }); for (const d of F.doors) { const near = d.zones.some(q => q < 0 || on.has(q)); d.leaves.forEach(l => { l.o.visible = near; }); F.lightFrom(d, d.zones.includes(z) ? z : d.zones.find(q => q >= 0 && on.has(q)) ?? d.z); }
  const out = z < 0 || [...on].some(i => F.out.has(i)); house.outside.visible = sky.visible = sand.visible = out; if (house.road) house.road.visible = out;
  const steps = [...on].some(i => cell(i) === 'stairs'), yard = [...on].some(i => cell(i) === 'courtyard');      // the other floors: their stairs above and below yours, and what shows through the glass or over the edge
  for (const G of holds.values()) if (G !== F) { const n = KINDS.indexOf(G.kind), up = n > S.level; G.zones.forEach((g, i) => { const c = G.info.zones[i].cell; g.visible = c === 'stairs' ? steps && Math.abs(n - S.level) === 1 : !out || !OUTWARD.has(c) ? false : !up ? n === 0 || z < 0 : z < 0 || yard && n === 1; }); G.doors.forEach(d => d.leaves.forEach(l => { l.o.visible = d.zones.some(q => q >= 0 && G.zones[q].visible); })); }
}
function doors(dt) {
  let moving = false; const F = S.F;
  for (const d of F.doors) {
    const far = Math.hypot(S.x - d.x, S.y - d.y), before = d.open; if (S.tour) d.want = 0; else d.want = far < (d.open > 0 ? 2.3 : 1.75) || (S.path.length && far < 2.6 && S.path.some(p => Math.hypot(p[0] - d.x, p[1] - d.y) < 1)) ? 1 : 0;
    d.open = clamp(d.open + Math.sign(d.want - d.open) * dt / (calm ? .01 : .5), 0, 1); if (Math.abs(d.want - d.open) < .001) d.open = d.want; if (d.open !== before) { turnDoor(d); moving = true; }
  } return moving;
}
function step(dt) {
  let moved = false; const k = S.keys, f = (k.has('w') || k.has('arrowup') ? 1 : 0) - (k.has('s') || k.has('arrowdown') ? 1 : 0) - S.stick[1], s = (k.has('d') ? 1 : 0) - (k.has('a') ? 1 : 0) + S.stick[0], t = (k.has('arrowright') ? 1 : 0) - (k.has('arrowleft') ? 1 : 0);
  if (t) { S.yaw += t * 1.9 * dt; moved = true; }
  if (f || s) {
    S.path = []; const l = Math.max(1, Math.hypot(f, s)), v = (k.has('shift') ? 5 : 3) * (S.zone < 0 ? 1.4 : 1) * dt, dx = (Math.sin(S.yaw) * f + Math.cos(S.yaw) * s) / l * v, dy = (Math.cos(S.yaw) * f - Math.sin(S.yaw) * s) / l * v, G = S.ground;
    if (G.free(S.x + dx, S.y + dy)) { S.x += dx; S.y += dy; } else if (G.free(S.x + dx, S.y)) S.x += dx; else if (G.free(S.x, S.y + dy)) S.y += dy; else for (const a of [.7, -.7, 1.2, -1.2]) { const c = Math.cos(a), q = Math.sin(a), X = S.x + (dx * c - dy * q) * .7, Y = S.y + (dx * q + dy * c) * .7; if (G.free(X, Y)) { S.x = X; S.y = Y; break; } }
    moved = true;
  } else if (S.path.length) {
    let left = (S.zone < 0 ? 5 : 3.4) * dt; while (left > 0 && S.path.length) { const [x, y] = S.path[0], d = Math.hypot(x - S.x, y - S.y); if (d <= left) { S.x = x; S.y = y; S.path.shift(); left -= d; } else { S.x += (x - S.x) / d * left; S.y += (y - S.y) / d * left; left = 0; } }
    const p = S.path[0]; if (p && !S.held) { let a = Math.atan2(p[0] - S.x, p[1] - S.y) - S.yaw; a = Math.atan2(Math.sin(a), Math.cos(a)); if (Math.hypot(p[0] - S.x, p[1] - S.y) > .15) S.yaw += a * Math.min(1, dt * 3); S.pitch *= 1 - Math.min(1, dt * 1.5); } moved = true;
  } return moved;
}
function placeWalk() { const h = heightOf(S.level) + S.ground.height(S.x, S.y) + EYE; cam.position.set(S.x, h, -S.y); const c = Math.cos(S.pitch); near.set(S.x + Math.sin(S.yaw) * c, h + Math.sin(S.pitch), -S.y - Math.cos(S.yaw) * c); cam.lookAt(near); }
function here() {                                                         // the words and buttons for where you stand
  const cell = S.zone < 0 ? 'outside' : S.F.info.zones[S.zone].cell, road = S.zone < 0 && S.y < -9.8, id = `${S.level} ${S.zone} ${road ? 1 : 0}`; if (S.shown === id) return; S.shown = id;
  $('where').textContent = road ? 'On the street' : S.zone < 0 ? 'In front of the restaurant' : S.level === 2 ? nameOf(S.F, S.zone) : `${say[S.level]}, ${nameOf(S.F, S.zone).replace(/^[A-Z]/, c => c.toLowerCase())}`;
  const a = $('act'); a.replaceChildren(); const add = (t, f) => { const b = document.createElement('button'); b.className = 'main'; b.textContent = t; b.onclick = f; a.append(b); };
  if (cell === 'stairs') { if (S.level < 2) add(`Up to the ${say[S.level + 1].toLowerCase()}`, () => climb(1)); if (S.level > 0) add(`Down to the ${say[S.level - 1].toLowerCase()}`, () => climb(-1)); }
  if (cell === 'outside') add('Go inside', () => go(6, 1.2));
}
const shut = level => { for (const d of holds.get(kindOf(level)).doors) { d.open = d.want = 0; turnDoor(d); } };

// ---- stairs
const sleep = ms => new Promise(r => setTimeout(r, calm ? Math.min(ms, 60) : ms));
const change = async level => holds.get(kindOf(level));
const LANDING = [[3.75, 9.7, Math.PI], [3.75, 9.7, Math.PI], [3.75, 9.7, Math.PI]];      // where you come out on each floor, and which way you look
async function climb(d) { if (S.climb) return; S.climb = true; const level = S.level + d; S.path = []; $('fade').classList.add('on'); await sleep(380); if (S.mode === 'walk') { shut(S.level); const [x, y, yaw] = LANDING[level]; enter(level, x, y, yaw); [S.x, S.y] = S.ground.near(x, y, 3) || [x, y]; } S.climb = false; $('fade').classList.remove('on'); redraw(4); }
let turning = null; const turnTo = a => { turning = a; };
function go(x, y) { const p = S.ground.near(x, y, 2.5); if (!p) return false; const w = S.ground.path(S.x, S.y, ...p); if (!w) return false; S.path = w; hint(''); redraw(); return true; }

// ---- sheets, hints, loading
function sheet(title, fill, note) { const b = $('sheet-body'); b.replaceChildren(); const d = document.createElement('div'); fill(d); b.append(d); if (note) { const p = document.createElement('p'); p.className = 'note'; p.textContent = note; b.append(p); } $('sheet-title').textContent = title; $('sheet').hidden = false; $('act').hidden = $('stick').hidden = true; }
function close() { $('sheet').hidden = true; $('act').hidden = $('stick').hidden = false; }
let hinted; function hint(t) { const h = $('hint'); h.hidden = !t; h.textContent = t; clearTimeout(hinted); if (t) hinted = setTimeout(() => { h.hidden = true; }, 7000); }
let got = 0, need = 1; house.onBytes = n => { got += n; $('bar').style.width = `${Math.min(98, 100 * got / need)}%`; };
function loading(t, all = 3.2e6) { got = 0; need = all; $('load-say').textContent = t; $('bar').style.width = '0'; $('load').hidden = false; } function loaded() { $('load').hidden = true; }
function fail(e) { loaded(); $('err-say').textContent = 'Something did not load. Check your connection and try again.'; $('err').hidden = false; console.error(e); }
for (const b of document.querySelectorAll('.eve-switch')) b.onclick = () => evening(!S.eve);
const sound = sounds(() => S.mode === 'walk' && S.F ? { level: S.level, cell: S.zone < 0 ? 'outside' : S.F.info.zones[S.zone]?.cell || '', x: S.x, y: S.y } : null);
function heard() { for (const b of document.querySelectorAll('.snd')) { const t = sound.on ? 'Turn the sound off' : 'Turn the sound on'; b.classList.toggle('loud', sound.on); b.setAttribute('aria-label', t); b.title = t; } }
for (const b of document.querySelectorAll('.snd')) b.onclick = async () => { const p = sound.turn(!sound.on); heard(); try { await p; } catch { hint('The sound did not load. Try again.'); } heard(); sound.tick(); };
setInterval(() => sound.tick(), 250);
$('shut').onclick = close; $('leave').onclick = leave;
$('rooms').onclick = () => sheet('Where to?', b => { b.className = 'rooms'; LEVELS.forEach(n => { const F = holds.get(kindOf(n)), h = document.createElement('h3'); h.textContent = say[n]; b.append(h); F.info.zones.forEach((z, i) => { if (z.cell === 'stairs' || own(F, i)[0] !== i) return; const e = document.createElement('button'); e.textContent = nameOf(F, i); if (n === S.level && own(F, i).includes(S.zone)) e.setAttribute('aria-pressed', 'true'); e.onclick = () => { if (n !== S.level) { shut(S.level); enter(n, 0, 0, 0); } stand(i); close(); }; b.append(e); }); }); });
const VIEW = { terrace: [4.6, -3.65, -6, -2.4], hall: [-4.3, 9.3, -6.4, 15], courtyard: [1.2, 9.3, -1.5, 15], kitchen: [3.7, 11.9, 7.6, 13.4], wash: [8, 15.9, 4, 15.4], wc1: [5.3, 16.85, 3.4, 17.9], wc2: [6.1, 16.85, 8, 17.9], upper_lounge: [7.7, 2.5, -4, -1], private_room: [-4.4, 4, -6.6, 7.4], roof_deck: [-.5, 7.2, -4, -1] };      // where you stand in a room at first, and what you look at
function stand(i) { const z = S.F.info.zones[i], v = VIEW[z.cell], p = v && S.ground.near(v[0], v[1], 1) || spot(S.F, i), at = v ? [v[2], v[3]] : [(z.x0 + z.x1) / 2, (z.y0 + z.y1) / 2]; S.path = []; [S.x, S.y] = p; S.yaw = Math.atan2(at[0] - p[0], at[1] - p[1]); S.pitch = -.06; S.shown = ''; redraw(4); }
function spot(F, i) {                                                     // the free place in a room with the longest view across it, away from its doors
  const z = F.info.zones[i], G = F.ground ||= new Ground(F.info, F.kind === 'ground' ? house.grid : null), cx = (z.x0 + z.x1) / 2, cy = (z.y0 + z.y1) / 2; let best = null, d = -99; for (let x = z.x0 + .3; x < z.x1 - .25; x += .2) for (let y = z.y0 + .3; y < z.y1 - .25; y += .2) if (G.free(x, y) && G.free(x + .1, y) && G.free(x, y + .1)) { const l = Math.hypot(x - cx, y - cy), door = Math.min(9, ...F.doors.map(q => Math.hypot(x - q.x, y - q.y))), ux = (cx - x) / (l || 1), uy = (cy - y) / (l || 1), tight = [[.4, 0], [.7, 0], [1, 0], [1, .3], [1, -.3], [.8, .7], [.8, -.7], [1.2, .9], [1.2, -.9], [1.4, 0], [1.4, .45], [1.4, -.45]].filter(([t, q]) => t < l && !G.free(x + ux * t - uy * q, y + uy * t + ux * q)).length, e = l - .5 * tight - 2 * Math.max(0, 2 - door); if (e > d) { d = e; best = [x, y]; } } return best || G.near(cx, cy, 4) || [cx, cy];
}
const HELP = touch ? 'Drag to look, use the round pad to walk, or tap the floor' : 'Drag to look, walk with W A S D, or click the floor';
$('go').onclick = () => { const n = S.pick; enter(n || 0, ...START); if (n) stand(S.F.info.zones.findIndex(z => z.cell === MAIN[n])); else { [S.x, S.y] = S.ground.near(S.x, S.y, 4) || [S.x, S.y]; S.pitch = .1; } hint(HELP); };
const tour = guide({ S, cam, size: () => [W, H], calm, change, enter, leave, shut, near: (x, y) => S.ground.near(x, y, 4), sleep, redraw, hint, fail }); $('start').onclick = tour.start;
{ const f = $('floors'); for (const n of ['all', ...LEVELS]) { const b = document.createElement('button'); b.dataset.n = n; b.textContent = n === 'all' ? 'Whole place' : FLOORS[n]; if (n !== 'all') b.setAttribute('aria-label', say[n]); b.onclick = () => show(n === 'all' ? null : n).catch(fail); f.append(b); } }

// ---- fingers, mouse and keys. The view turns to the side you drag to; the button with two arrows turns that round, for who prefers to pull the picture along.
let way = 1; try { if (localStorage.getItem('restaurant-drag') === 'pull') way = -1; } catch {}
$('flip').onclick = () => { way = -way; try { localStorage.setItem('restaurant-drag', way < 0 ? 'pull' : 'turn'); } catch {} $('flip').setAttribute('aria-pressed', String(way < 0)); hint(way < 0 ? 'Dragging now pulls the picture along' : 'You now look to the side you drag to'); }; $('flip').setAttribute('aria-pressed', String(way < 0));
const ray = new THREE.Raycaster(), P = new THREE.Vector2(), fingers = new Map(); let gone = 0, gap = 0;
canvas.addEventListener('pointerdown', e => { try { canvas.setPointerCapture(e.pointerId); } catch {} fingers.set(e.pointerId, [e.clientX, e.clientY]); if (fingers.size === 1) gone = 0; else gone = 99; gap = 0; S.held = true; if (S.tour) tour.pause(); O.idle = -1e9; canvas.focus({ preventScroll: true }); });
canvas.addEventListener('pointermove', e => {
  const l = fingers.get(e.pointerId); if (!l) return; const dx = e.clientX - l[0], dy = e.clientY - l[1]; l[0] = e.clientX; l[1] = e.clientY; gone += Math.abs(dx) + Math.abs(dy);
  if (fingers.size === 2 && S.mode === 'over') { const [a, b] = [...fingers.values()], g = Math.hypot(a[0] - b[0], a[1] - b[1]); if (gap) O.far = clamp(O.far * gap / g, .3, 1.35); gap = g; O.to = null; redraw(); return; }
  if (S.mode === 'over') { if (O.to) { O.at.y = O.to.y; O.at.z = O.to.z; O.to = null; } O.yaw -= dx * .006; O.pitch = clamp(O.pitch + dy * .005, .1, 1.45); } else { const v = touch ? .0052 : .0038; turning = null; S.yaw += way * dx * v; S.pitch = clamp(S.pitch - way * dy * v, -1.2, 1.2); } redraw();
});
const up = e => { if (!fingers.delete(e.pointerId)) return; if (!fingers.size) S.held = false; if (e.type === 'pointerup' && gone < 9) tap(e.clientX, e.clientY); gap = 0; redraw(); }; canvas.addEventListener('pointerup', up); canvas.addEventListener('pointercancel', up);
canvas.addEventListener('wheel', e => { e.preventDefault(); if (S.mode === 'over') { O.far = clamp(O.far * Math.exp(e.deltaY * .001), .3, 1.35); redraw(); } }, { passive: false });
function tap(px, py) {
  P.set(px / W * 2 - 1, 1 - py / H * 2); ray.setFromCamera(P, cam); const o = ray.ray.origin, d = ray.ray.direction;
  if (S.mode === 'over') { const n = S.pick; if (n === null) return; const t = (heightOf(n) + .4 - o.y) / d.y; if (t < 0) return; const x = o.x + d.x * t, y = -(o.z + d.z * t), F = holds.get(kindOf(n)), G = F.ground ||= new Ground(F.info, n === 0 ? house.grid : null), i = F.info.zones.findIndex(z => x > z.x0 - .06 && x < z.x1 + .06 && y > z.y0 - .06 && y < z.y1 + .06); if (i < 0) return; const p = G.near(x, y, 2) || spot(F, i), z = F.info.zones[i]; enter(n, p[0], p[1], Math.atan2((z.x0 + z.x1) / 2 - p[0], (z.y0 + z.y1) / 2 - p[1])); hint(HELP); return; }
  if (S.tour) return; const base = heightOf(S.level);
  for (const h of S.level ? [0] : [0, -.6, -PLATFORM]) { const t = (base + h - o.y) / d.y; if (d.y < -.02 && t > 0 && t < (S.zone < 0 ? 40 : 24)) { const x = o.x + d.x * t, y = -(o.z + d.z * t), off = S.level === 0 && outdoors(x, y); if (off !== h < 0 || h === -.6 && y < -9.8 && y > -16.4) continue; go(x, y); return; } }
}
addEventListener('keydown', e => { if (e.ctrlKey || e.metaKey || e.altKey) return; const k = e.key.toLowerCase(); if (S.tour && !(k === ' ' && document.activeElement?.tagName === 'BUTTON') && tour.key(k)) { e.preventDefault(); return; } if (k === 'escape') { if (!$('sheet').hidden) close(); else if (S.mode === 'walk') leave(); return; } if (S.mode === 'walk' && (/^(w|a|s|d|shift)$/.test(k) || (k.startsWith('arrow') && document.activeElement?.tagName !== 'BUTTON'))) { S.keys.add(k); if (k.startsWith('arrow')) e.preventDefault(); redraw(); } });
addEventListener('keyup', e => S.keys.delete(e.key.toLowerCase())); addEventListener('blur', () => { S.keys.clear(); S.stick = [0, 0]; }); addEventListener('resize', size);
{ const s = $('stick'), dot = s.firstElementChild; let id = null; const at = e => { const r = s.getBoundingClientRect(), x = (e.clientX - r.left) / r.width * 2 - 1, y = (e.clientY - r.top) / r.height * 2 - 1, l = Math.max(1, Math.hypot(x, y) / .8); S.stick = [x / l, y / l].map(v => Math.abs(v) < .12 ? 0 : v); dot.style.transform = `translate(${x / l * 40}px, ${y / l * 40}px)`; hint(''); redraw(); }, off = e => { if (e.pointerId !== id) return; id = null; S.stick = [0, 0]; dot.style.transform = ''; };
  s.addEventListener('pointerdown', e => { id = e.pointerId; try { s.setPointerCapture(id); } catch {} at(e); e.preventDefault(); }); s.addEventListener('pointermove', e => { if (e.pointerId === id) at(e); }); s.addEventListener('pointerup', off); s.addEventListener('pointercancel', off); }

// ---- every picture
let last = 0, drawn = false;
function pace(ms) {                                                       // a slower phone or computer gets a slightly softer picture, within half a second
  if (drawn && !document.hidden && ms < 400) { slow += (ms - slow) * .12; if (++rest > 14 && slow > 27 && ratio > .5) { ratio = Math.max(.5, ratio * (slow > 45 ? .72 : .86)); slow = 18; rest = 0; size(); } } drawn = false;
}
const view = new THREE.Frustum(), turned = new THREE.Matrix4();
const breathe = () => new Promise(r => setTimeout(r, 0));
async function warm(o) {                                                  // hands a floor to the graphics card bit by bit, before anybody sees it
  await renderer.compileAsync(o, cam, scene).catch(() => {}); const t = new THREE.WebGLRenderTarget(1, 1), all = []; o.traverse(m => { if (m.isMesh) all.push(m); }); let from = performance.now();
  for (const m of all) { if (performance.now() - from > 5) { await breathe(); from = performance.now(); } const s = renderer.shadowMap.needsUpdate, was = [m.visible, m.frustumCulled]; renderer.shadowMap.needsUpdate = false; m.visible = true; m.frustumCulled = false; renderer.setRenderTarget(t); renderer.render(m, cam); renderer.setRenderTarget(null); [m.visible, m.frustumCulled] = was; renderer.shadowMap.needsUpdate = s; } t.dispose();
}
let full = 0;
function draw(now) {
  requestAnimationFrame(draw); const dt = Math.min(.15, (now - last) / 1000 || .016), gapMs = now - last; last = now; pace(gapMs);
  if (DUSK.value !== +S.eve) { tint(clamp(DUSK.value + (S.eve ? dt : -dt) / 1.2, 0, 1)); redraw(); }
  if (S.mode === 'over') {
    if (O.to) { const k = calm ? 1 : 1 - Math.exp(-dt * 4.5), a = Math.atan2(Math.sin(O.to.yaw - O.yaw), Math.cos(O.to.yaw - O.yaw)); O.at.y += (O.to.y - O.at.y) * k; O.at.z += (O.to.z - O.at.z) * k; O.pitch += (O.to.pitch - O.pitch) * k; O.yaw += a * k; O.far += (O.to.far - O.far) * k; if (Math.abs(O.to.y - O.at.y) + Math.abs(O.to.pitch - O.pitch) + Math.abs(a) < .004) O.to = null; redraw(); }
    if (shade && now - shade > 160 && !O.to) { shade = 0; renderer.shadowMap.needsUpdate = true; redraw(); }      // new shadows once the houses have settled
    if (S.dirty <= 0) return; placeOver();
  } else {
    let on = false; for (let t = dt; t > 0; t -= .04) on = step(Math.min(t, .04)) || on; if (S.tour) on = tour.tick(dt) || on; if (turning !== null) { const a = Math.atan2(Math.sin(turning - S.yaw), Math.cos(turning - S.yaw)); S.yaw += a * Math.min(1, dt * 5); S.pitch *= 1 - Math.min(1, dt * 5); if (Math.abs(a) < .01) turning = null; on = true; }
    const z = zoneAt(S.F, S.x, S.y), was = S.zone; S.zone = z; if (doors(dt)) on = true; if (on || z !== was) redraw(); if (S.dirty <= 0) return; see(); here(); placeWalk();
  }
  S.dirty--; drawn = true; sky.position.copy(cam.position); const both = [house.outside, house.road].filter(g => g?.visible); cam.updateMatrixWorld(); view.setFromProjectionMatrix(turned.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse));
  // New shadows need every piece. three.js takes over changed places only one picture after it has drawn shadows, so the next picture shows every piece too.
  if (renderer.shadowMap.needsUpdate) { full = 2; S.dirty = Math.max(S.dirty, 2); }
  if (full > 0) { full--; both.forEach(g => g.userData.whole()); } else both.forEach(g => g.userData.inView(view)); renderer.render(scene, cam);
}
(async () => {
  size(); loading('Opening the restaurant', 3.6e6); O.at.set(0, 4.6, -6.8); placeOver(); requestAnimationFrame(draw);
  const first = g => { g.children.forEach(m => { m.renderOrder = 5; }); scene.add(g); }, all = [house.building(), ...KINDS.map(k => house.floor(k))];
  first(await all[0]); for (const p of all.slice(1)) put(await p); await Promise.all(house.wait); lamps(); await show(null); loaded(); $('go').disabled = $('start').disabled = false; S.busy = false;
  window.PAGE = { S, quality: r => { ratio = r; rest = -1e9; size(); }, O, house, holds, scene, cam, renderer, enter, show, stand, spot, go, climb, tap, Ground, THREE, kindOf, zoneAt, draw, evening, tour, sound };
  const road = await house.street(); await Promise.all(house.wait); road.visible = S.mode === 'over' || S.zone < 0; first(road); lamps();      // the street comes in while you look at the building
  if (S.mode === 'over') { const to = O.to, v = O.yaw; await show(S.pick); O.to = to; O.yaw = v; } else far(10); renderer.shadowMap.needsUpdate = true; redraw(4); window.PAGE.full = true;
  for (const F of holds.values()) { const vis = F.group.visible; await warm(F.group); F.group.visible = vis; }
})().catch(fail);
