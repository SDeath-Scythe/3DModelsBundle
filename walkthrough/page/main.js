// The page itself: the hotel seen from outside, and the walk through it.
import * as THREE from './lib/three.module.min.js';
import { Hotel, Ground, heightOf, kindOf, turnDoor, LEVELS, ALL, PLATFORM } from './hotel.js';
import { DUSK, lampLight } from './light.js';
import { guide } from './tour.js';
import { sounds } from './sound.js';

const $ = id => document.getElementById(id), clamp = (v, a, b) => Math.min(b, Math.max(a, v)), calm = matchMedia('(prefers-reduced-motion: reduce)').matches, touch = matchMedia('(hover: none), (pointer: coarse)').matches;
const plain = (() => { try { const g = window.GL_OPTS?.context || document.createElement('canvas').getContext('webgl2'), x = g.getExtension('WEBGL_debug_renderer_info'), n = String(g.getParameter(x ? x.UNMASKED_RENDERER_WEBGL : g.RENDERER)); if (!window.GL_OPTS) g.getExtension('WEBGL_lose_context')?.loseContext(); return /swiftshader|llvmpipe|software|basic render/i.test(n); } catch { return false; } })();      // the browser draws without a graphics card
const dense = Math.min(devicePixelRatio || 1, 1.5), canvas = $('c'), renderer = new THREE.WebGLRenderer({ canvas, antialias: dense < 1.5 && !plain, powerPreference: 'high-performance', ...(window.GL_OPTS || {}) });
renderer.toneMapping = THREE.AgXToneMapping; renderer.toneMappingExposure = 1.5; renderer.shadowMap.enabled = true; renderer.shadowMap.type = touch || plain ? THREE.PCFShadowMap : THREE.PCFSoftShadowMap; renderer.shadowMap.autoUpdate = false;
const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(40, 1, .06, 700), hotel = new Hotel(renderer); hotel.sharp = plain ? 1 : touch ? 2 : 4;
const PLACES = { lobby: 'Lift lobby', stairs_way: 'Way to the stairs', courtyard_way: 'Way to the courtyard', toilets_hall: 'Hall to the toilets', toilet_men: "Men's toilets", toilet_women: "Women's toilets", staff_stairs: 'Staff stairs', terrace: 'Roof terrace', massage: 'Massage room', playroom: 'Children\'s playroom', roof_lounge: 'Roof lounge', lift_1: 'Left lift', lift_2: 'Right lift', lift_3: 'Service lift' };      // other places are called what the plan calls them
const ABOUT = ['Reception and restaurant, a Moroccan courtyard behind the lifts, and the kitchen, laundry and staff hall', 'Library, meeting room, event hall, prayer room, gym and billiard room', ...Array(7).fill('Five bedrooms, one of them for a guest in a wheelchair, and an apartment'), 'Spa, hammam, massage room and a children\'s playroom, with a terrace in front'];
const say = { 0: 'Ground floor' }; for (let n = 1; n < 9; n++) say[n] = `Floor ${n}`; say[9] = 'Roof floor';
const own = (F, i) => F.info.zones.map((z, k) => [z, k]).filter(([z]) => z.cell === F.info.zones[i].cell).map(q => q[1]);      // the parts of one room, the room itself first
function nameOf(F, i, level) {
  const z = F.info.zones[i], t = PLACES[z.cell], m = z.cell.match(/^room_(\d+)$/); if (t) return t;
  if (m) { const part = own(F, i).indexOf(i), bath = z.x1 - z.x0 < 2.5 && Math.abs(z.x1 - z.x0 - z.y1 + z.y0) < .05, big = own(F, i).length > 3; return `${big ? 'Apartment' : 'Room'} ${level}${m[1]}${bath || m[1] === '05' && part === 2 ? ', bathroom' : big ? part ? ', bedroom' : ', living room' : ''}`; }
  const w = z.cell.replace(/_/g, ' '); return w[0].toUpperCase() + w.slice(1);
}

// ---- sky, land and sun
const PAPER = new THREE.Color('#f1eeea'), sky = new THREE.Mesh(new THREE.SphereGeometry(500, 24, 16), new THREE.ShaderMaterial({ side: THREE.BackSide, depthWrite: false, toneMapped: false, uniforms: { uDusk: DUSK }, vertexShader: 'varying vec3 d; void main() { d = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }',
  fragmentShader: `varying vec3 d; uniform float uDusk;
vec3 night(vec3 v) {                      // the sun has just gone down behind the hotel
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
const sand = new THREE.Mesh(new THREE.CircleGeometry(420, 64).rotateX(-Math.PI / 2), new THREE.MeshStandardMaterial({ color: '#cbb89c', roughness: 1, map: grain() })); sand.position.y = -.06; sand.renderOrder = 6; sand.receiveShadow = true; sand.visible = false; scene.add(sand);

const slab = new THREE.Mesh(new THREE.BoxGeometry(25.3, .3, 17.2), new THREE.MeshStandardMaterial({ color: '#d8d1c7', roughness: 1 })); slab.receiveShadow = true; scene.add(slab);      // the plain slab that a floor lies on
const sun = new THREE.DirectionalLight('#fff0db', 3.1); sun.castShadow = true; sun.shadow.mapSize.setScalar(touch || plain ? 2048 : 4096); sun.shadow.bias = -.0004; sun.shadow.normalBias = .05; const dome = new THREE.HemisphereLight('#dfe9f5', '#b8a082', 1.5); scene.add(sun, sun.target, dome);
const light = wide => { const d = wide ? 3.6 : 1; sun.target.position.set(0, 8, wide ? 6 : 0); sun.position.set(-26 * d, 8 + 38 * d, 38 * d + (wide ? 6 : 0)); Object.assign(sun.shadow.camera, wide ? { left: -132, right: 132, top: 104, bottom: -104, near: 20, far: 380 } : { left: -58, right: 58, top: 44, bottom: -40, near: 1, far: 170 }); sun.shadow.camera.updateProjectionMatrix(); sun.shadow.normalBias = wide ? .12 : .05; };      // the shadows reach across the whole neighbourhood from above, and are finer when you walk
scene.fog = new THREE.Fog('#ece2d2', 1e5, 2e5); const haze = d => { scene.fog.near = d + 45; scene.fog.far = d + (d ? 260 : 375); };        // far things fade into the light at the horizon; d is how far away you stand from the hotel
const far = n => { if (hotel.road) { hotel.road.visible = n > 0; hotel.road.userData.upTo(n); } };

// ---- day and evening
const ink = c => new THREE.Color(c), BLEND = [[scene.background = PAPER.clone(), PAPER, ink('#2b3047')], [scene.fog.color, ink('#ece2d2'), ink('#57455a')], [sun.color, ink('#fff0db'), ink('#93a7dd')], [dome.color, ink('#dfe9f5'), ink('#7487c4')], [dome.groundColor, ink('#b8a082'), ink('#54424a')]];
const tint = v => { DUSK.value = v; for (const [c, a, b] of BLEND) c.lerpColors(a, b, v); sun.intensity = 3.1 + (.42 - 3.1) * v; dome.intensity = 1.5 + (.62 - 1.5) * v; };
function evening(on) { S.eve = on; document.body.classList.toggle('eve', on); for (const b of document.querySelectorAll('.eve-switch')) { const t = on ? 'Daylight' : 'Evening'; b.setAttribute('aria-label', t); b.title = t; const w = b.querySelector('span'); if (w) w.textContent = t; } if (calm) tint(on ? 1 : 0); if (on) for (const F of holds.values()) F.evening(); tvs(); redraw(3); }
const lit = t => t.on ?? !!S.eve; function tvs() { for (const F of holds.values()) for (const t of F.tvs) t.m.visible = lit(t); }      // televisions: on in the evening, off by day, until somebody turns one on or off
function turnTv(t) { t.on = !lit(t); tvs(); S.shown = ''; redraw(2); }
const tvNear = () => S.zone < 0 ? null : S.F.tvs.filter(t => t.z === S.zone && Math.hypot(t.x - S.x, t.y - S.y) < 6)[0];
function lamps() {                                                        // where light falls in the evening, read from the places of the pieces themselves
  const of = key => [hotel.outside, hotel.road].flatMap(g => g ? g.userData.at(key) : []), warm = [1, .74, .44], pale = [.95, .85, .72], spot = (key, r, s, c) => of(key).map(m => [m[9], m[11], r, s, c]);
  lampLight([...spot('street-lamp', 4.6, .85, warm), ...spot('bus-shelter', 2.2, .7, pale), ...spot('hotel-totem', 1.8, .5, warm), [0, 9.6, 3.6, .5, warm]], [[-13, 13, 8.9, 1, 2.6, .85], ...of('shop-row').map(m => [m[9] - 7, m[9] + 7, m[11], m[8], 2.2, .75])]);
}

// ---- state
const S = { mode: 'over', pick: null, level: 0, F: null, ground: null, x: 0, y: -16, yaw: 0, pitch: 0, path: [], zone: -1, ride: null, keys: new Set(), stick: [0, 0], near: null, busy: true, dirty: 3, eve: false };
const O = { yaw: .55, pitch: .36, far: 1, at: new THREE.Vector3(0, 13, 0), to: null, idle: 0 };
const redraw = (n = 2) => { S.dirty = Math.max(S.dirty, n); }; hotel.changed = redraw;
let W = 1, H = 1, ratio = plain ? .6 : 1, slow = 16, rest = 0;
function size() { W = innerWidth; H = innerHeight; renderer.setPixelRatio(Math.min(dense, Math.sqrt(3.7e6 / (W * H))) * ratio); renderer.setSize(W, H, false); cam.aspect = W / H; frame(); if (S.tour) tour.frame(); redraw(); }
const START = () => hotel.grid.street ? [-6, -35, .17] : [0, -20.4, 0], EYE = 1.62, near = new THREE.Vector3();

// ---- the hotel from outside
const ready = new Set(); async function bring(kind, level) {               // a floor, with the loading card only when it isn't here yet
  if (!ready.has(kind)) loading(`Opening ${say[level].toLowerCase()}`); const F = await hotel.floor(kind); await Promise.all(hotel.wait); ready.add(kind); loaded(); return F; }
const holds = new Map();                                                  // the floors that are in the scene
function put(F, level) { F.group.position.y = heightOf(level); if (F.at !== level) for (const t of F.tvs) t.on = null; F.at = level; F.setLevel(level); if (!holds.has(F.kind)) { scene.add(F.group); holds.set(F.kind, F); } F.group.visible = true; F.group.updateMatrixWorld(true); if (S.eve) F.evening(); tvs(); }
function frame() {                                                        // stand far enough away to see all of it, with room for the words
  if (S.mode !== 'over') return; const tall = W < H, whole = S.pick === null, half = whole ? [18, 19] : [14.5, 8]; cam.fov = tall ? 46 : 36; const v = Math.tan(cam.fov * Math.PI / 360), room = tall ? .60 : whole ? .78 : .62;
  O.dist = Math.max(half[1] / v / room, half[0] / (v * cam.aspect) / (tall ? .97 : 1.05)) + (whole ? 9 : 4); cam.updateProjectionMatrix();
  const shift = tall ? .02 : whole ? 0 : .05; cam.setViewOffset(W, H, tall || !whole ? 0 : -W * .13, H * shift, W, H);
}
async function show(level) {                                              // null is the whole hotel
  S.pick = level; S.mode = 'over'; for (const b of $('floors').children) b.setAttribute('aria-pressed', String(b.dataset.n === String(level ?? 'all')));
  $('say').hidden = level === null; if (level !== null) { $('say').innerHTML = `<b></b><p></p>`; $('say').firstChild.textContent = say[level]; $('say').lastChild.textContent = ABOUT[level] + '. Tap a room to stand in it.'; }
  $('go').firstChild.textContent = level === null ? 'Walk in ' : level ? 'Walk this floor ' : 'Walk in '; frame(); O.to = { y: level === null ? 13 : heightOf(level) + 1, pitch: level === null ? .36 : .92, yaw: level === null ? O.yaw : .3, far: 1 };
  if (hotel.outside) { hotel.outside.visible = true; hotel.outside.userData.upTo(level === null ? ALL : level === 9 ? 10 : level); far(10); light(true); sky.visible = sand.visible = true; renderer.shadowMap.needsUpdate = true; }
  const mine = level === null ? null : kindOf(level); let F = holds.get(mine); if (mine && !F) { F = await bring(mine, level); if (S.pick !== level || S.mode !== 'over') return; }
  if (F) put(F, level);
  for (const G of holds.values()) { const own = G === F, front = G.kind === 'ground' && !own; G.group.visible = own || front; G.zones.forEach(z => { z.visible = own || ['reception', 'restaurant', 'lobby', 'courtyard'].includes(G.info.zones[z.userData.z].cell); z.userData.top.forEach(m => { m.visible = !own; }); z.userData.small.forEach(m => { m.visible = own && !touch; }); }); G.doors.forEach(d => { d.want = 0; d.open = 0; turnDoor(d); d.leaves.forEach(l => { l.o.visible = true; }); }); if (front) put(G, 0); }
  for (const G of holds.values()) G.more.forEach(g => { g.visible = false; });
  slab.visible = level !== null; slab.position.set(0, heightOf(level ?? 0) - .19, level === 0 ? -1 : 0); redraw(4);
}
const ease = v => { v = clamp(v, 0, 1); return v * v * (3 - 2 * v); }; let shade = 0;
function aside(eye) {                                                     // houses between you and the hotel go down into the ground, and come back when you have turned past them
  if (!hotel.road) return; const D = eye && Math.hypot(eye.x, eye.z), ux = eye && eye.x / D, uz = eye && eye.z / D, half = 13 * Math.abs(uz) + 9 * Math.abs(ux), deep = (uz > 0 ? 25 : 12) * Math.abs(uz) + 14 * Math.abs(ux);
  const moved = hotel.road.userData.lower(([x, y, hx, hy, h]) => {
    if (!eye) return 0; const z = -y, r = hx * Math.abs(uz) + hy * Math.abs(ux), q = hx * Math.abs(ux) + hy * Math.abs(uz), on = x * ux + z * uz, off = Math.abs(x * uz - z * ux), by = Math.hypot(Math.max(0, Math.abs(eye.x - x) - hx), Math.max(0, Math.abs(eye.z - z) - hy)), close = ease((14 - by) / 6) * ease((h + 5 - eye.y) / 3);
    if (on - q < deep - 4 || on > D) return close; const line = eye.y * (on + q - deep) / (D - deep), room = half * Math.max(0, 1 - (on - deep) / (D - deep)) + r + 1; return Math.max(close, ease((h - line + 3) / 3) * ease((room - off) / 5)); });
  if (moved) shade = performance.now();
}
function placeOver() { const c = Math.cos(O.pitch), d = O.dist * O.far; cam.position.set(O.at.x + Math.sin(O.yaw) * c * d, O.at.y + Math.sin(O.pitch) * d, O.at.z + Math.cos(O.yaw) * c * d); cam.lookAt(O.at); haze(d); aside(cam.position); }

// ---- walking
function enter(level, x, y, yaw) {                                        // start walking on a floor that has loaded
  const F = holds.get(kindOf(level)) || S.F; to = level === 9 ? 10 : level ? .5 : ALL; S.mode = 'walk'; S.level = level; S.F = F; S.ground = F.ground ||= new Ground(F.info, level === 0 ? hotel.grid : null); put(F, level);
  F.more.forEach(g => { g.visible = true; }); for (const G of holds.values()) if (G !== F) G.group.visible = false; for (const z of F.zones) { for (const k of ['base', 'small', 'top']) z.userData[k].forEach(m => { m.visible = true; }); }
  hotel.outside.userData.upTo(to); far(10); light(false); haze(0); aside(null); renderer.shadowMap.needsUpdate = true; S.outTo = to; sky.visible = sand.visible = true; slab.visible = false; Object.assign(S, { x, y, yaw, pitch: 0, path: [], zone: -2, shown: '' }); cam.clearViewOffset(); cam.fov = W < H ? 72 : 60; cam.updateProjectionMatrix();
  $('over').hidden = true; $('walk').hidden = false; close(); redraw(4);
}
function leave() { $('over').hidden = false; $('walk').hidden = true; S.path = []; S.ride = null; $('fade').classList.remove('on'); hint(''); close(); O.at.y = heightOf(S.level); O.pitch = .6; show(S.zone < 0 ? null : S.level); }
const zoneAt = (F, x, y) => { let best = -1, d = 1e9; if (S.level === 0 && y < -6.5) return -1; F.info.zones.forEach((z, i) => { const e = Math.hypot(Math.max(z.x0 - x, 0, x - z.x1), Math.max(z.y0 - y, 0, y - z.y1)) + (z.x1 - z.x0) * (z.y1 - z.y0) * 1e-6; if (e < d) { d = e; best = i; } }); return best; };
function see() {                                                          // draw only the rooms that can be seen from here
  const F = S.F, z = S.zone, on = new Set(), from = z < 0 ? F.info.zones.map((q, i) => ['reception', 'restaurant', 'lobby'].includes(q.cell) ? i : -1).filter(i => i >= 0) : [z];
  for (const a of from) { on.add(a); for (const [b, ways] of Object.entries(F.info.see[a] || {})) if (ways.some(w => w.every(d => F.doors[d].open > 0))) on.add(+b); }
  if (F.info.zones[z]?.cell === 'terrace') F.info.zones.forEach((q, i) => { if (q.y0 < -6) on.add(i); });      // from the terrace the rooms behind you show through their windows
  if (F.order !== z) { F.order = z; F.zones.forEach((g, i) => { const own = i === z ? 0 : 2; for (const m of g.children) if (m.isMesh && !m.material.transparent) m.renderOrder = own + (m.userData.fixed ? 1 : 0); }); }      // what stands in front is drawn first, so that the walls behind it cost nothing
  F.zones.forEach((g, i) => { g.visible = on.has(i); }); for (const d of F.doors) { const near = d.zones.some(q => q < 0 || on.has(q)); d.leaves.forEach(l => { l.o.visible = near; }); F.lightFrom(d, d.zones.includes(z) ? z : d.zones.find(q => q >= 0 && on.has(q)) ?? d.z); }
  const out = z < 0 || [...on].some(i => F.out.has(i)); hotel.outside.visible = sky.visible = sand.visible = out; if (hotel.road) hotel.road.visible = out;
  const yard = S.level && holds.get('ground'); if (yard) { yard.group.visible = out; if (out) yard.zones.forEach((g, i) => { g.visible = yard.info.zones[i].cell === 'courtyard'; }); }      // the back rooms look down on the courtyard
  const here = z < 0 ? '' : F.info.zones[z].cell, to = S.level === 9 ? here === 'terrace' ? 11 : 10 : S.level || /stairs$/.test(here) ? .5 : z < 0 || here === 'courtyard' ? ALL : 1; if (to !== S.outTo) { S.outTo = to; hotel.outside.userData.upTo(to); }       // from inside, the upper walls can't be seen
}
function doors(dt) {
  let moving = false; const F = S.F;
  for (const d of F.doors) {
    const lift = d.key === 'lift-doors', far = Math.hypot(S.x - d.x, S.y - d.y), before = d.open; if (S.tour) d.want = 0; else if (S.ride && lift) d.want = S.ride.open && d.i === S.ride.door ? 1 : 0; else d.want = far < (d.open > 0 ? 2.3 : 1.75) || (S.path.length && far < 2.6 && S.path.some(p => Math.hypot(p[0] - d.x, p[1] - d.y) < 1)) ? 1 : 0;
    if (lift && !S.ride && d.want && S.y > d.y + .15 && S.y < d.y + 1.7 && Math.abs(S.x - d.x) < .85) d.want = 1;
    d.open = clamp(d.open + Math.sign(d.want - d.open) * dt / (calm ? .01 : .5), 0, 1); if (Math.abs(d.want - d.open) < .001) d.open = d.want; if (d.open !== before) { turnDoor(d); moving = true; if (lift && !before && far < 3) sound.bell(); }
  } return moving;
}
function step(dt) {
  let moved = false; const k = S.keys, f = (k.has('w') || k.has('arrowup') ? 1 : 0) - (k.has('s') || k.has('arrowdown') ? 1 : 0) - S.stick[1], s = (k.has('d') ? 1 : 0) - (k.has('a') ? 1 : 0) + S.stick[0], t = (k.has('arrowright') ? 1 : 0) - (k.has('arrowleft') ? 1 : 0);
  if (t) { S.yaw += t * 1.9 * dt; moved = true; }
  if ((f || s) && !S.ride) {
    S.path = []; const l = Math.max(1, Math.hypot(f, s)), v = (k.has('shift') ? 5 : 3) * (S.zone < 0 ? 1.4 : 1) * dt, dx = (Math.sin(S.yaw) * f + Math.cos(S.yaw) * s) / l * v, dy = (Math.cos(S.yaw) * f - Math.sin(S.yaw) * s) / l * v, G = S.ground;
    if (G.free(S.x + dx, S.y + dy)) { S.x += dx; S.y += dy; } else if (G.free(S.x + dx, S.y)) S.x += dx; else if (G.free(S.x, S.y + dy)) S.y += dy; else for (const a of [.7, -.7, 1.2, -1.2]) { const c = Math.cos(a), q = Math.sin(a), X = S.x + (dx * c - dy * q) * .7, Y = S.y + (dx * q + dy * c) * .7; if (G.free(X, Y)) { S.x = X; S.y = Y; break; } }
    moved = true;
  } else if (S.path.length && !S.ride) {
    let left = (S.zone < 0 ? 5 : 3.4) * dt; while (left > 0 && S.path.length) { const [x, y] = S.path[0], d = Math.hypot(x - S.x, y - S.y); if (d <= left) { S.x = x; S.y = y; S.path.shift(); left -= d; } else { S.x += (x - S.x) / d * left; S.y += (y - S.y) / d * left; left = 0; } }
    const p = S.path[0]; if (p && !S.held) { let a = Math.atan2(p[0] - S.x, p[1] - S.y) - S.yaw; a = Math.atan2(Math.sin(a), Math.cos(a)); if (Math.hypot(p[0] - S.x, p[1] - S.y) > .15) S.yaw += a * Math.min(1, dt * 3); S.pitch *= 1 - Math.min(1, dt * 1.5); } moved = true;
  } return moved;
}
function placeWalk() { const h = heightOf(S.level) + S.ground.height(S.x, S.y) + EYE; cam.position.set(S.x, h, -S.y); const c = Math.cos(S.pitch); near.set(S.x + Math.sin(S.yaw) * c, h + Math.sin(S.pitch), -S.y - Math.cos(S.yaw) * c); cam.lookAt(near); }
function here() {                                                         // the words and buttons for where you stand
  const cell = S.zone < 0 ? 'outside' : S.F.info.zones[S.zone].cell, road = S.zone < 0 && S.y < -23.4, tv = tvNear(), id = `${S.level} ${S.zone} ${S.ride ? 1 : 0} ${road ? 1 : 0} ${tv ? lit(tv) : ''}`; if (S.shown === id) return; S.shown = id;
  $('where').textContent = road ? 'On the street' : S.zone < 0 ? 'In front of the hotel' : `${say[S.level]}, ${nameOf(S.F, S.zone, S.level).replace(/^[A-Z]/, c => c.toLowerCase())}`;
  const a = $('act'); a.replaceChildren(); const add = (t, f) => { const b = document.createElement('button'); b.className = 'main'; b.textContent = t; b.onclick = f; a.append(b); };
  if (S.ride) return; if (/^lift_/.test(cell)) add('Pick a floor', lift); if (cell === 'stairs' || cell === 'staff_stairs') { if (S.level < 9) add(`Up to ${say[S.level + 1].toLowerCase()}`, () => climb(1)); if (S.level > 0) add(`Down to ${say[S.level - 1].toLowerCase()}`, () => climb(-1)); }
  if (tv) add(lit(tv) ? 'Turn off the TV' : 'Turn on the TV', () => turnTv(tv)); if (cell === 'outside') add('Go inside', () => go(0, -4)); if (/^lift_/.test(cell) && !S.stay) lift();
}
const shut = level => { for (const d of holds.get(kindOf(level)).doors) { d.open = d.want = 0; turnDoor(d); } };

// ---- lift and stairs
const sleep = ms => new Promise(r => setTimeout(r, calm ? Math.min(ms, 60) : ms));
async function change(level) { const kind = kindOf(level); let F = holds.get(kind); if (!F) { F = await bring(kind, level); put(F, level); F.group.visible = false; } return F; }
function swap(level) { const { x, y, yaw, pitch } = S, ride = S.ride; shut(level); enter(level, x, y, yaw); S.pitch = pitch; S.ride = ride; const p = S.ground.near(S.x, S.y); if (p) [S.x, S.y] = p; }
async function ride(level) {
  close(); if (level === S.level) return; const cell = S.F.info.zones[S.zone]?.cell; if (!/^lift_/.test(cell || '')) return; const i = S.F.doors.findIndex(d => d.key === 'lift-doors' && Math.abs(d.x - S.x) < .9), D = S.F.doors[i]; S.path = []; S.ride = { door: i, open: false }; S.shown = ''; redraw();
  try {
    const c = S.F.info.zones[S.zone], mid = [(c.x0 + c.x1) / 2, (c.y0 + c.y1) / 2 + .1]; if (S.ground.free(...mid)) [S.x, S.y] = mid; turnTo(Math.PI); await sleep(550); const wait = change(level), each = Math.min(420, 1500 / Math.abs(level - S.level)); const up = Math.sign(level - S.level);
    for (let n = S.level + up; n !== level + up; n += up) { $('where').textContent = `Going ${up > 0 ? 'up' : 'down'}, ${say[n].toLowerCase()}`; await sleep(each); } await wait;
    if (S.mode !== 'walk') return; swap(level); const j = S.F.doors.findIndex(d => d.key === 'lift-doors' && Math.abs(d.x - D.x) < .1); S.ride = { door: j, open: true }; S.shown = ''; redraw(); await sleep(550);
  } catch (e) { fail(e); } S.ride = null; if (S.mode === 'walk') { S.shown = ''; S.stay = true; here(); S.stay = false; hint(touch ? 'Use the round pad to step out' : 'Walk out with W, or click the floor'); } redraw();
}
const lift = () => sheet('Pick a floor', b => { b.className = 'pad'; for (const n of [...LEVELS].reverse()) { const e = document.createElement('button'); e.textContent = n ? n : 'G'; e.setAttribute('aria-label', say[n]); e.setAttribute('aria-pressed', String(n === S.level)); e.onclick = () => ride(n); b.append(e); } }, 'G is the ground floor, 1 has the library, the gym and the event rooms, 2 to 8 are the bedrooms, 9 has the spa and the playroom.');
async function climb(d) { if (S.climb) return; S.climb = true; const level = S.level + d; S.path = []; $('fade').classList.add('on'); try { await Promise.all([change(level), sleep(380)]); const from = S.F.info.zones[S.zone]?.cell; if (S.mode === 'walk') { swap(level); if (/stairs$/.test(from)) stand(S.F.info.zones.findIndex(z => z.cell === from)); S.shown = ''; } } catch (e) { fail(e); } S.climb = false; $('fade').classList.remove('on'); redraw(4); }
let turning = null; const turnTo = a => { turning = a; };
function go(x, y) { const p = S.ground.near(x, y, 2.5); if (!p) return false; const w = S.ground.path(S.x, S.y, ...p); if (!w) return false; S.path = w; hint(''); redraw(); return true; }

// ---- sheets, hints, loading
function sheet(title, fill, note) { const b = $('sheet-body'); b.replaceChildren(); const d = document.createElement('div'); fill(d); b.append(d); if (note) { const p = document.createElement('p'); p.className = 'note'; p.textContent = note; b.append(p); } $('sheet-title').textContent = title; $('sheet').hidden = false; $('act').hidden = $('stick').hidden = true; }
function close() { $('sheet').hidden = true; $('act').hidden = $('stick').hidden = false; }
let hinted; function hint(t) { const h = $('hint'); h.hidden = !t; h.textContent = t; clearTimeout(hinted); if (t) hinted = setTimeout(() => { h.hidden = true; }, 7000); }
let got = 0, need = 1; hotel.onBytes = n => { got += n; $('bar').style.width = `${Math.min(98, 100 * got / need)}%`; };
function loading(t, all = 3.2e6) { got = 0; need = all; $('load-say').textContent = t; $('bar').style.width = '0'; $('load').hidden = false; } function loaded() { $('load').hidden = true; }
function fail(e) { loaded(); $('err-say').textContent = 'Something did not load. Check your connection and try again.'; $('err').hidden = false; console.error(e); }
for (const b of document.querySelectorAll('.eve-switch')) b.onclick = () => evening(!S.eve);
const sound = sounds(() => S.mode === 'walk' && S.F ? { level: S.level, cell: S.zone < 0 ? 'outside' : S.F.info.zones[S.zone]?.cell || '', x: S.x, y: S.y } : null);
function heard() { for (const b of document.querySelectorAll('.snd')) { const t = sound.on ? 'Turn the sound off' : 'Turn the sound on'; b.classList.toggle('loud', sound.on); b.setAttribute('aria-label', t); b.title = t; } }
for (const b of document.querySelectorAll('.snd')) b.onclick = async () => { const p = sound.turn(!sound.on); heard(); try { await p; } catch { hint('The sound did not load. Try again.'); } heard(); sound.tick(); };
setInterval(() => sound.tick(), 250);
$('shut').onclick = close; $('leave').onclick = leave;
$('rooms').onclick = () => sheet(say[S.level], b => { b.className = 'rooms'; S.F.info.zones.forEach((z, i) => { if (/^lift_|_way$|stairs$|^toilets_hall$/.test(z.cell) || (own(S.F, i)[0] !== i)) return; const e = document.createElement('button'); e.textContent = nameOf(S.F, i, S.level).split(',')[0]; if (own(S.F, i).includes(S.zone)) e.setAttribute('aria-pressed', 'true'); e.onclick = () => { stand(i); close(); }; b.append(e); }); }, 'Pick a room to stand in it.');
function stand(i) { const z = S.F.info.zones[i], p = spot(S.F, i); S.path = []; [S.x, S.y] = p; S.yaw = Math.atan2((z.x0 + z.x1) / 2 - p[0], (z.y0 + z.y1) / 2 - p[1]); S.pitch = -.06; S.shown = ''; redraw(4); }
function spot(F, i) {                                                     // the free place in a room with the longest view across it, away from its doors
  const z = F.info.zones[i], G = F.ground ||= new Ground(F.info, F.kind === 'ground' ? hotel.grid : null), cx = (z.x0 + z.x1) / 2, cy = (z.y0 + z.y1) / 2; let best = null, d = -99; for (let x = z.x0 + .3; x < z.x1 - .25; x += .2) for (let y = z.y0 + .3; y < z.y1 - .25; y += .2) if (G.free(x, y) && G.free(x + .1, y) && G.free(x, y + .1)) { const l = Math.hypot(x - cx, y - cy), door = Math.min(9, ...F.doors.map(q => Math.hypot(x - q.x, y - q.y))), ux = (cx - x) / (l || 1), uy = (cy - y) / (l || 1), tight = [[.4, 0], [.7, 0], [1, 0], [1, .3], [1, -.3], [.8, .7], [.8, -.7], [1.2, .9], [1.2, -.9], [1.4, 0], [1.4, .45], [1.4, -.45]].filter(([t, q]) => t < l && !G.free(x + ux * t - uy * q, y + uy * t + ux * q)).length, e = l - .5 * tight - 2 * Math.max(0, 2 - door); if (e > d) { d = e; best = [x, y]; } } return best || G.near(cx, cy, 4) || [cx, cy];
}
$('go').onclick = async () => { const n = S.pick; if (n === null || n === 0) { try { if (!holds.has('ground')) { loading('Opening the doors'); put(await hotel.floor('ground'), 0); loaded(); } enter(0, ...START()); S.pitch = .24; hint(touch ? 'Drag to look, use the round pad to walk, or tap the floor' : 'Drag to look, walk with W A S D, or click the floor'); } catch (e) { fail(e); } } else if (holds.has(kindOf(n))) { enter(n, 0, 1.6, 0); stand(S.F.info.zones.findIndex(z => z.cell === 'lobby')); S.yaw = Math.PI; hint('Tap the floor to walk, or open Rooms'); } };
const tour = guide({ S, cam, size: () => [W, H], calm, change, enter, leave, shut, near: (x, y) => S.ground.near(x, y, 4), sleep, redraw, hint, fail }); $('start').onclick = tour.start;
{ const f = $('floors'); for (const n of ['all', ...LEVELS]) { const b = document.createElement('button'); b.dataset.n = n; b.textContent = n === 'all' ? 'Whole hotel' : n || 'G'; if (n !== 'all') b.setAttribute('aria-label', say[n]); b.onclick = () => show(n === 'all' ? null : n).catch(fail); f.append(b); } }

// ---- fingers, mouse and keys. The view turns to the side you drag to; the button with two arrows turns that round, for who prefers to pull the picture along.
let way = 1; try { if (localStorage.getItem('hotel-drag') === 'pull') way = -1; } catch {}
$('flip').onclick = () => { way = -way; try { localStorage.setItem('hotel-drag', way < 0 ? 'pull' : 'turn'); } catch {} $('flip').setAttribute('aria-pressed', String(way < 0)); hint(way < 0 ? 'Dragging now pulls the picture along' : 'You now look to the side you drag to'); }; $('flip').setAttribute('aria-pressed', String(way < 0));
const ray = new THREE.Raycaster(), P = new THREE.Vector2(), fingers = new Map(); let gone = 0, gap = 0;
canvas.addEventListener('pointerdown', e => { try { canvas.setPointerCapture(e.pointerId); } catch {} fingers.set(e.pointerId, [e.clientX, e.clientY]); if (fingers.size === 1) gone = 0; else gone = 99; gap = 0; S.held = true; if (S.tour) tour.pause(); O.idle = -1e9; canvas.focus({ preventScroll: true }); });
canvas.addEventListener('pointermove', e => {
  const l = fingers.get(e.pointerId); if (!l) return; const dx = e.clientX - l[0], dy = e.clientY - l[1]; l[0] = e.clientX; l[1] = e.clientY; gone += Math.abs(dx) + Math.abs(dy);
  if (fingers.size === 2 && S.mode === 'over') { const [a, b] = [...fingers.values()], g = Math.hypot(a[0] - b[0], a[1] - b[1]); if (gap) O.far = clamp(O.far * gap / g, .3, 1.35); gap = g; O.to = null; redraw(); return; }
  if (S.mode === 'over') { if (O.to) { O.at.y = O.to.y; O.to = null; } O.yaw -= dx * .006; O.pitch = clamp(O.pitch + dy * .005, .1, 1.45); } else { const v = touch ? .0052 : .0038; turning = null; S.yaw += way * dx * v; S.pitch = clamp(S.pitch - way * dy * v, -1.2, 1.2); } redraw();
});
const up = e => { if (!fingers.delete(e.pointerId)) return; if (!fingers.size) S.held = false; if (e.type === 'pointerup' && gone < 9) tap(e.clientX, e.clientY); gap = 0; redraw(); }; canvas.addEventListener('pointerup', up); canvas.addEventListener('pointercancel', up);
canvas.addEventListener('wheel', e => { e.preventDefault(); if (S.mode === 'over') { O.far = clamp(O.far * Math.exp(e.deltaY * .001), .3, 1.35); redraw(); } }, { passive: false });
function tap(px, py) {
  P.set(px / W * 2 - 1, 1 - py / H * 2); ray.setFromCamera(P, cam); const o = ray.ray.origin, d = ray.ray.direction;
  if (S.mode === 'over') { if (S.pick === null || !holds.has(kindOf(S.pick))) return; const t = (heightOf(S.pick) + .4 - o.y) / d.y; if (t < 0) return; const x = o.x + d.x * t, y = -(o.z + d.z * t), F = holds.get(kindOf(S.pick)), G = F.ground ||= new Ground(F.info, S.pick === 0 ? hotel.grid : null), i = F.info.zones.findIndex(z => x > z.x0 - .06 && x < z.x1 + .06 && y > z.y0 - .06 && y < z.y1 + .06); if (i < 0) return; const p = G.near(x, y, 2) || spot(F, i), z = F.info.zones[i]; enter(S.pick, p[0], p[1], Math.atan2((z.x0 + z.x1) / 2 - p[0], (z.y0 + z.y1) / 2 - p[1])); hint(touch ? 'Drag to look, use the round pad to walk, or tap the floor' : 'Drag to look, walk with W A S D, or click the floor'); return; }
  if (S.ride || S.tour) return; if (S.zone >= 0) { const hit = ray.intersectObjects(S.F.tvs.filter(t => t.m.parent.visible).map(t => t.m), false)[0]; if (hit && hit.distance < 7) { turnTv(S.F.tvs.find(t => t.m === hit.object)); return; } }
  const base = heightOf(S.level); for (const h of S.level === 0 && S.y < -8 ? [0, -PLATFORM] : [0]) { const t = (base + h - o.y) / d.y; if (d.y < -.02 && t > 0 && t < (S.zone < 0 ? 45 : 26)) { const x = o.x + d.x * t, y = -(o.z + d.z * t); if ((h === 0 && S.level === 0 && y < -8.9)) continue; go(x, y); return; } }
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
    if (O.to) { const k = calm ? 1 : 1 - Math.exp(-dt * 4.5), a = Math.atan2(Math.sin(O.to.yaw - O.yaw), Math.cos(O.to.yaw - O.yaw)); O.at.y += (O.to.y - O.at.y) * k; O.pitch += (O.to.pitch - O.pitch) * k; O.yaw += a * k; O.far += (O.to.far - O.far) * k; if (Math.abs(O.to.y - O.at.y) + Math.abs(O.to.pitch - O.pitch) + Math.abs(a) < .004) O.to = null; redraw(); }
    if (shade && now - shade > 160 && !O.to) { shade = 0; renderer.shadowMap.needsUpdate = true; redraw(); }      // new shadows once the houses have settled
    if (S.dirty <= 0) return; placeOver();
  } else {
    let on = false; for (let t = dt; t > 0; t -= .04) on = step(Math.min(t, .04)) || on; if (S.tour) on = tour.tick(dt) || on; if (turning !== null) { const a = Math.atan2(Math.sin(turning - S.yaw), Math.cos(turning - S.yaw)); S.yaw += a * Math.min(1, dt * 5); S.pitch *= 1 - Math.min(1, dt * 5); if (Math.abs(a) < .01) turning = null; on = true; }
    const z = zoneAt(S.F, S.x, S.y), was = S.zone; S.zone = z; if (doors(dt)) on = true; if (on || z !== was) redraw(); if (S.dirty <= 0) return; see(); here(); placeWalk();
  }
  S.dirty--; drawn = true; sky.position.copy(cam.position); const both = [hotel.outside, hotel.road].filter(g => g?.visible); cam.updateMatrixWorld(); view.setFromProjectionMatrix(turned.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse));
  // New shadows need every piece. three.js takes over changed places only one picture after it has drawn shadows, so the next picture shows every piece too.
  if (renderer.shadowMap.needsUpdate) { full = 2; S.dirty = Math.max(S.dirty, 2); }
  if (full > 0) { full--; both.forEach(g => g.userData.whole()); } else both.forEach(g => g.userData.inView(view)); renderer.render(scene, cam);
}
(async () => {
  size(); loading('Building the hotel', 2.4e6); placeOver(); requestAnimationFrame(draw);
  const first = g => { g.children.forEach(m => { m.renderOrder = 5; }); scene.add(g); };
  first(await hotel.building()); await show(null); if (hotel.grid.street) first(await hotel.street()); await Promise.all(hotel.wait); lamps(); await show(null); loaded(); $('go').disabled = $('start').disabled = false; S.busy = false;
  window.HOTEL = { S, ready, quality: r => { ratio = r; rest = -1e9; size(); }, O, hotel, holds, scene, cam, renderer, enter, show, stand, spot, go, ride, climb, tap, Ground, THREE, kindOf, zoneAt, draw, evening, tour, sound };
  const g = await hotel.floor('ground'); await Promise.all(hotel.wait); ready.add('ground');                     // the lobby behind the windows comes in while you look at the outside
  if (S.mode === 'over') { const to = O.to; if (!holds.has('ground')) put(g, 0); await show(S.pick); O.to = to; } else if (!holds.has('ground')) { put(g, 0); g.group.visible = false; } await warm(g.group);
  for (const k of window.NO_AHEAD ? [] : ['middle', 'bedroom', 'roof']) { await sleep(300); const F = await hotel.floor(k); await Promise.all(hotel.wait); await warm(F.group); ready.add(k); }      // the other floors come in while you look around, so that the lift doesn't have to wait
})().catch(fail);
