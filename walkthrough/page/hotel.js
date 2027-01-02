// Loads the building and one floor at a time, and puts them together as three.js objects.
// Plan directions in the files: x across the front, y into the building, z up. three.js has y up, so plan (x, y) is three.js (x, -z).
import * as THREE from './lib/three.module.min.js';
import { MeshoptDecoder } from './lib/meshopt_decoder.js';
import { roomMaterial, setZone, openAirMaterial, windowsOf } from './light.js';

export const RISE = 3.2, FIRST = 5, PLATFORM = .8, LEVELS = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], ALL = 12;
export const heightOf = n => n ? FIRST + RISE * (n - 1) : PLATFORM;          // how high the floor of each level lies
export const kindOf = n => n === 0 ? 'ground' : n === 1 ? 'middle' : n === 9 ? 'roof' : 'bedroom';
const SMALL = .38, OUT = new Set(['window', 'shopfront-glass', 'glass-curtain-wall', 'sliding-entrance']);

// the stairs under the roof floor: the same room without its ceiling, its walls drawn up to the floor above
function roofless(g, top = 2.66) {
  const p = g.attributes.position, P = new Float32Array(p.count * 3), X = []; for (let i = 0; i < p.count; i++) { P[3 * i] = p.getX(i); P[3 * i + 1] = p.getY(i) > top ? RISE + .01 : p.getY(i); P[3 * i + 2] = p.getZ(i); }
  const x = g.index.array; for (let i = 0; i < x.length; i += 3) if (Math.min(p.getY(x[i]), p.getY(x[i + 1]), p.getY(x[i + 2])) < top - .1) X.push(x[i], x[i + 1], x[i + 2]);
  const n = new THREE.BufferGeometry(); for (const [a, b] of Object.entries(g.attributes)) n.setAttribute(a, a === 'position' ? new THREE.BufferAttribute(P, 3) : b); n.setIndex(X); n.computeBoundingSphere(); return n;
}
async function get(url, onBytes) {                                          // a file, with word on how much has come in
  const r = await fetch(url); if (!r.ok) throw new Error(`${url} did not load`);
  if (!r.body || !r.body.getReader || !onBytes) { const b = await r.arrayBuffer(); onBytes?.(b.byteLength); return b; }
  const bits = [], rd = r.body.getReader(); let n = 0; for (;;) { const { done, value } = await rd.read(); if (done) break; bits.push(value); n += value.length; onBytes(value.length); }
  const o = new Uint8Array(n); let at = 0; for (const b of bits) { o.set(b, at); at += b.length; } return o.buffer;
}
let since = 0; const breathe = async () => { const n = performance.now(); if (n - since > 40) since = n; else if (n - since > 7) { await new Promise(r => setTimeout(r, 0)); since = performance.now(); } };      // never keep the page busy for more than a few thousandths of a second
const bytes = s => Uint8Array.from(atob(s), c => c.charCodeAt(0));

export class Hotel {
  constructor(renderer, base = './data/') { this.r = renderer; this.base = base; this.pics = new Map(); this.wait = []; this.floors = new Map(); this.changed = () => {}; }

  texture(file, colour, plain) {                                            // a picture that fills in when it arrives
    if (this.pics.has(file)) return this.pics.get(file);
    const t = new THREE.Texture(); t.flipY = false; t.wrapS = t.wrapT = plain ? THREE.ClampToEdgeWrapping : THREE.RepeatWrapping; if (colour) t.colorSpace = THREE.SRGBColorSpace;
    t.generateMipmaps = !plain; t.minFilter = plain ? THREE.LinearFilter : THREE.LinearMipmapLinearFilter; t.anisotropy = plain ? 1 : this.sharp || 4; this.pics.set(file, t);
    const p = get(this.base + file, this.onBytes).then(b => createImageBitmap(new Blob([b], { type: 'image/webp' }), { colorSpaceConversion: 'none', premultiplyAlpha: 'none' })).then(i => { t.image = i; t.needsUpdate = true; this.changed(); });
    this.wait.push(p); return t;
  }
  pic = id => this.texture(id + '.webp', id.startsWith('tex'));

  async read(name) {
    await MeshoptDecoder.ready; const rows = JSON.parse(new TextDecoder().decode(await get(`${this.base}${name}.json`, this.onBytes))), info = rows[0], shapes = new Map(), places = [];
    for (const r of rows) if (r.t === 'shape') shapes.set(r.id, r); else if (r.t === 'place') places.push(r);
    return { info, shapes, places };
  }
  parts(s) {                                                                // the corners of a shape, unpacked once
    if (s.open) return s.open;
    return s.open = s.parts.map(p => {
      const v = new Uint8Array(p.n * p.w), x = new Uint32Array(p.i); MeshoptDecoder.decodeVertexBuffer(v, p.n, p.w, bytes(p.v)); MeshoptDecoder.decodeIndexBuffer(new Uint8Array(x.buffer), p.i, 4, bytes(p.x));
      const u16 = new Uint16Array(v.buffer), i8 = new Int8Array(v.buffer), i16 = new Int16Array(v.buffer), W = p.w, pos = new Float32Array(p.n * 3), nor = new Int8Array(p.n * 4), col = new Uint8Array(p.n * 4), ext = new Uint8Array(p.n * 4), uv = W > 20 ? new Float32Array(p.n * 2) : null;
      for (let i = 0; i < p.n; i++) { const a = i * W; for (let k = 0; k < 3; k++) { pos[3 * i + k] = p.lo[k] + u16[a / 2 + k] / 65535 * p.sc[k]; nor[4 * i + k] = i8[a + 8 + k]; } for (let k = 0; k < 4; k++) { col[4 * i + k] = v[a + 12 + k]; ext[4 * i + k] = v[a + 16 + k]; } if (uv) for (let k = 0; k < 2; k++) uv[2 * i + k] = i16[a / 2 + 10 + k] / 32767 * p.us; }
      return { look: p.l, n: p.n, i: p.i, pos, nor, col, ext, uv, x };
    });
  }

  async building() { this.outside = await this.pieces('building'); this.grid = this.outside.userData.info.grid; return this.outside; }
  async street() { return this.road = await this.pieces('street'); }

  /** The building or the street. Every different piece is drawn once for all its places, sorted by floor, so that the top can be taken off. */
  async pieces(name) {
    const { info, shapes, places } = await this.read(name), g = new THREE.Group(), looks = info.looks.map(L => openAirMaterial(L, this.pic, name === 'building')), all = [], by = new Map(), low = (info.blocks || []).map(() => 0); g.userData.info = info; g.userData.at = key => places.filter(p => shapes.get(p.id).key === key).map(p => p.m);
    for (const p of places) (by.get(p.id) || by.set(p.id, []).get(p.id)).push(p);
    for (const [id, ps] of by) {
      ps.sort((a, b) => a.l - b.l); const at = new THREE.Matrix4();
      for (const q of this.parts(shapes.get(id))) {
        const geo = new THREE.BufferGeometry(); geo.setAttribute('position', new THREE.BufferAttribute(q.pos, 3)); geo.setAttribute('normal', new THREE.BufferAttribute(q.nor, 4, true)); geo.setAttribute('color', new THREE.BufferAttribute(rgb(q.col, q.n), 3, true)); geo.setAttribute('ext', new THREE.BufferAttribute(q.ext, 4, true)); if (q.uv) geo.setAttribute('uv', new THREE.BufferAttribute(q.uv, 2)); geo.setIndex(new THREE.BufferAttribute(q.x, 1)); const lit = windowsOf(shapes.get(id).key, q); if (lit) geo.setAttribute('win', new THREE.BufferAttribute(lit, 1));
        const m = new THREE.InstancedMesh(geo, looks[q.look], ps.length); ps.forEach((p, i) => m.setMatrixAt(i, matrix(at, p.m))); m.castShadow = !info.looks[q.look].blend; m.receiveShadow = true; m.computeBoundingSphere(); geo.computeBoundingSphere(); g.add(m); all.push({ m, ps, low: ps.map(p => p.b === undefined ? 0 : low[p.b]), full: m.instanceMatrix.array.slice(), n: 0, cut: false, balls: ps.map((p, i) => { m.getMatrixAt(i, at); return geo.boundingSphere.clone().applyMatrix4(at); }) });
      }
      shapes.get(id).open = null;
    }
    const fill = a => { if (a.cut) { a.m.instanceMatrix.array.set(a.full); a.m.instanceMatrix.needsUpdate = true; a.cut = false; } a.m.count = a.n; a.m.visible = a.n > 0; };
    g.userData.upTo = n => { for (const a of all) { a.n = a.ps.filter(p => p.l < n).length; fill(a); } };        // only what lies lower than level n
    g.userData.whole = () => all.forEach(fill);                                                                   // everything, for the shadows
    g.userData.inView = view => {                                                                                 // leave out the pieces that are not in the picture
      for (const a of all) {
        if (!a.n) continue; const see = []; for (let i = 0; i < a.n; i++) if (a.low[i] < .995 && view.intersectsSphere(a.balls[i])) see.push(i);
        if (see.length === a.n) { fill(a); continue; } const to = a.m.instanceMatrix.array; let same = a.cut && a.m.count === see.length && a.see.every((v, i) => v === see[i]);
        if (!same) { see.forEach((i, k) => { for (let q = 0; q < 16; q++) to[16 * k + q] = a.full[16 * i + q]; }); a.m.instanceMatrix.needsUpdate = true; } a.cut = true; a.see = see; a.m.count = see.length; a.m.visible = see.length > 0;
      }
    };
    g.userData.lower = f => {                                                                                     // houses in the way go down into the ground: f says how far, 0 to 1. Tells whether any of them moved
      let moved = false; (info.blocks || []).forEach((b, i) => { const v = f(b); if (Math.abs(v - low[i]) > (v === 0 || v === 1 ? 1e-6 : .004)) { low[i] = v; moved = true; } }); if (!moved) return false;
      for (const a of all) { let own = false; a.ps.forEach((p, i) => { if (p.b === undefined || a.low[i] === low[p.b]) return; const d = (a.low[i] - low[p.b]) * (info.blocks[p.b][4] + .3); a.full[16 * i + 13] += d; a.balls[i].center.y += d; a.low[i] = low[p.b]; own = true; }); if (own) { a.cut = true; a.see = []; a.m.count = -1; } }
      return true;
    };
    return g;
  }

  /** One kind of floor: everything in a room that looks alike is one object. */
  async floor(kind) {
    if (this.floors.has(kind)) return this.floors.get(kind);
    const p = this.#floor(kind); this.floors.set(kind, p); p.catch(() => this.floors.delete(kind)); return p;
  }
  async #floor(kind) {
    const { info, shapes, places } = await this.read(kind), group = new THREE.Group(), F = { kind, info, group, zones: [], doors: [], digits: [], pic: this.pic };
    F.full = this.texture(kind + '-full.webp', false, true); F.bare = this.texture(kind + '-bare.webp', false, true); F.round = this.texture(kind + '-round.webp', false, true);
    F.eve = { full: { value: F.full }, bare: { value: F.bare }, round: { value: F.round }, on: { value: 0 } };              // the evening light comes in when somebody first asks for it
    F.evening = () => F.eve.asked ||= info.zones[0].dim === undefined ? Promise.resolve() : (async () => { const from = this.wait.length, t = ['full', 'bare', 'round'].map(k => this.texture(`${kind}-eve-${k}.webp`, false, true)); await Promise.all(this.wait.slice(from)); [F.eve.full.value, F.eve.bare.value, F.eve.round.value] = t; F.eve.on.value = 1; this.changed(); })().catch(e => { F.eve.asked = null; console.warn(e); });
    const bags = new Map(), at = new THREE.Matrix4(), out = new Set(), glass = [];
    const add = (p, id = p.id) => { const s = shapes.get(id), z = Math.max(0, p.z), c = p.top ? 'top' : p.s < SMALL ? 'small' : 'base'; if (OUT.has(s.key) || F.info.zones[z].cell === 'courtyard' || F.info.zones[z].open) out.add(z);
      for (const q of this.parts(s)) { const k = [z, q.look, +!!s.fixed, c].join(); (bags.get(k) || bags.set(k, { z, look: q.look, fixed: s.fixed, c, list: [] }).get(k)).list.push([q, p.m]); } };
    F.shapeMesh = (id, z, m) => { const o = new THREE.Group(), s = shapes.get(id); for (const q of this.parts(s)) { const geo = join([[q, null]]), mat = roomMaterial(info.looks[q.look], z, F, s.fixed); mat.uniforms.uAt.value = m; const e = new THREE.Mesh(geo, mat); e.frustumCulled = false; e.renderOrder = 1; o.add(e); } return o; };
    F.doors = info.doors.map((d, i) => ({ ...d, i, open: 0, want: 0, leaves: [], mats: [] }));
    for (const s of shapes.values()) { this.parts(s); await breathe(); }
    for (const p of places) {
      if (p.door !== undefined) { const d = F.doors[p.door], rest = matrix(new THREE.Matrix4(), p.m), m = rest.clone(), z = Math.max(0, d.zones[0]), o = F.shapeMesh(p.id, z, m); d.leaves.push({ rest, m, side: p.leaf, o }); const sh = shapes.get(p.id);
        this.parts(sh).forEach((q, k) => { const c = o.children[k]; if (!info.looks[q.look].blend || OUT.has(sh.key)) { d.mats.push(c.material); return; }      // the small window in a door is frosted: the room behind it is not drawn while the door is shut
          c.material.dispose(); const f = c.material = new THREE.MeshBasicMaterial({ side: THREE.DoubleSide }); c.matrixAutoUpdate = false; c.matrix = m; c.onBeforeRender = () => f.color.set(F.eve.on.value ? '#a39480' : '#c6c2b8'); }); group.add(o); d.z = z; }
      else if (p.d) F.digits.push({ ...p, o: null }); else {
        const key = shapes.get(p.id).key, e = matrix(at, p.m).elements, d = F.doors.find(d => d.key === key && Math.hypot(d.x - e[12], d.y + e[14]) < 1.2), far = d && d.zones.find(q => q >= 0 && q !== Math.max(0, p.z));
        add(p); if (far >= 0) add({ ...p, z: far });                           // a door frame is seen from both rooms
      }
    }
    for (let z = 0; z < info.zones.length; z++) { const g = new THREE.Group(); g.userData = { z, base: [], small: [], top: [] }; F.zones.push(g); group.add(g); }
    for (const b of bags.values()) { await breathe(); const m = new THREE.Mesh(join(b.list), roomMaterial(info.looks[b.look], b.z, F, b.fixed)); if (info.looks[b.look].blend) { m.renderOrder = 9; } m.userData.fixed = b.fixed; F.zones[b.z].add(m); F.zones[b.z].userData[b.c].push(m); }
    F.more = []; if (kind !== 'ground') info.zones.forEach((q, z) => {          // the stairs go on: the same flight again one floor up and one floor down, so nobody looks into the open air there
      if (!/stairs$/.test(q.cell)) return; const g = new THREE.Group(), k = 1.002, cx = (q.x0 + q.x1) / 2, cz = -(q.y0 + q.y1) / 2; for (const c of [...F.zones[z].children]) for (const up of kind === 'roof' ? [-1] : [-1, 1]) { const m = new THREE.Mesh(kind === 'roof' ? roofless(c.geometry) : c.geometry, c.material); m.renderOrder = c.renderOrder; m.matrixAutoUpdate = false; m.matrix.makeScale(k, 1, k).setPosition(cx * (1 - k), up * (RISE + .002), cz * (1 - k)); g.add(m); } g.visible = false; F.zones[z].add(g); F.more.push(g); });
    if (kind === 'ground' || kind === 'roof') info.zones.forEach((q, z) => {       // the ground floor's stairs end at a plain wall and ceiling higher up; under the roof floor the same plain wall stands behind the stairs
      if (!/stairs$/.test(q.cell)) return; const h = kind === 'roof' ? 4.4 : 5.3, m = new THREE.Mesh(new THREE.BoxGeometry(q.x1 - q.x0 + .2, h, q.y1 - q.y0 + .2), new THREE.MeshBasicMaterial({ side: THREE.BackSide })), warm = q.cell === 'stairs'; m.position.set((q.x0 + q.x1) / 2, kind === 'roof' ? -.12 - h / 2 : FIRST - 2.6 + h / 2, -(q.y0 + q.y1) / 2); m.updateMatrix(); m.matrixAutoUpdate = false;
      m.onBeforeRender = () => m.material.color.set(kind === 'roof' && warm ? (F.eve.on.value ? '#7d6650' : '#a08a72') : !F.eve.on.value ? '#9a9288' : warm ? '#75614d' : '#8c857a'); m.visible = false; F.zones[z].add(m); F.more.push(m); });
    for (const s of shapes.values()) if (!Object.values(info.digits || {}).includes(s.id)) s.open = null;
    F.tvs = places.filter(p => shapes.get(p.id).key === 'tv').map((p, i) => { const z = Math.max(0, p.z), m = new THREE.Mesh(panel(), new THREE.MeshBasicMaterial({ map: this.texture(i % 2 ? 'tv-sea.webp' : 'tv-welcome.webp', true), toneMapped: false, color: '#dcdcdc' })); matrix(m.matrix, p.m).multiply(new THREE.Matrix4().makeTranslation(0, .286, .0635)); m.matrixAutoUpdate = false; m.visible = false; F.zones[z].add(m); const e = m.matrix.elements; return { m, z, x: e[12], y: -e[14], on: null }; });
    F.out = out; F.digit = null; F.setLevel = n => {                         // the same floor plan serves floors 2 to 8, with its own numbers
      if (F.digit === n || !F.digits.length || kind !== 'bedroom') return; F.digit = n;
      for (const d of F.digits) { if (d.o) { d.o.parent.remove(d.o); d.o.children.forEach(c => { c.geometry.dispose(); c.material.dispose(); }); } d.o = F.shapeMesh(d.d === 1 ? info.digits[n] : d.id, Math.max(0, d.z), matrix(new THREE.Matrix4(), d.m)); F.zones[Math.max(0, d.z)].add(d.o); F.zones[Math.max(0, d.z)].userData.small.push(d.o); }
    };
    if (kind !== 'bedroom') for (const d of F.digits) { d.o = F.shapeMesh(d.id, Math.max(0, d.z), matrix(new THREE.Matrix4(), d.m)); F.zones[Math.max(0, d.z)].add(d.o); F.zones[Math.max(0, d.z)].userData.small.push(d.o); }
    F.turn = () => F.doors.forEach(turnDoor); F.turn(); F.lightFrom = (d, z) => { if (d.z !== z && z >= 0) { d.z = z; d.mats.forEach(m => setZone(m, z, info)); } };
    return F;
  }
}
const matrix = (m, a) => m.set(a[0], a[3], a[6], a[9], a[1], a[4], a[7], a[10], a[2], a[5], a[8], a[11], 0, 0, 0, 1);
const panel = () => { const g = new THREE.PlaneGeometry(.966, .562), u = g.attributes.uv; for (let i = 0; i < 4; i++) u.setY(i, 1 - u.getY(i)); return g; };       // the glass of a television, with the picture the right way up
function rgb(c, n) { const o = new Uint8Array(n * 3); for (let i = 0; i < n; i++) for (let k = 0; k < 3; k++) o[3 * i + k] = c[4 * i + k]; return o; }

function join(list) {                                                       // many small meshes become one
  let n = 0, k = 0; const uv = list.some(([q]) => q.uv); for (const [q] of list) { n += q.n; k += q.i; }
  const P = new Float32Array(n * 3), N = new Int8Array(n * 4), C = new Uint8Array(n * 4), E = new Uint8Array(n * 4), U = uv ? new Float32Array(n * 2) : null, X = n > 65535 ? new Uint32Array(k) : new Uint16Array(k); let a = 0, b = 0;
  for (const [q, m] of list) {
    if (!m) { P.set(q.pos, a * 3); N.set(q.nor, a * 4); } else for (let i = 0; i < q.n; i++) {
      const x = q.pos[3 * i], y = q.pos[3 * i + 1], z = q.pos[3 * i + 2], u = q.nor[4 * i], v = q.nor[4 * i + 1], w = q.nor[4 * i + 2], o = 3 * (a + i), j = 4 * (a + i);
      for (let r = 0; r < 3; r++) P[o + r] = m[r] * x + m[3 + r] * y + m[6 + r] * z + m[9 + r];
      let nx = m[0] * u + m[3] * v + m[6] * w, ny = m[1] * u + m[4] * v + m[7] * w, nz = m[2] * u + m[5] * v + m[8] * w; const l = 127 / (Math.hypot(nx, ny, nz) || 1); N[j] = Math.round(nx * l); N[j + 1] = Math.round(ny * l); N[j + 2] = Math.round(nz * l);
    }
    C.set(q.col, a * 4); E.set(q.ext, a * 4); if (U && q.uv) U.set(q.uv, a * 2); for (let i = 0; i < q.i; i++) X[b + i] = q.x[i] + a; a += q.n; b += q.i;
  }
  const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('normal', new THREE.BufferAttribute(N, 4, true)); g.setAttribute('col', new THREE.BufferAttribute(C, 4, true)); g.setAttribute('ext', new THREE.BufferAttribute(E, 4, true)); if (U) g.setAttribute('uv', new THREE.BufferAttribute(U, 2)); g.setIndex(new THREE.BufferAttribute(X, 1)); g.computeBoundingSphere(); return g;
}

const T = new THREE.Matrix4();
export function turnDoor(d) {                                               // d.open runs from 0 to 1
  const e = d.open * d.open * (3 - 2 * d.open);
  for (const l of d.leaves) {
    if (d.key === 'lift-doors') T.makeTranslation((l.side ? 1 : -1) * .46 * e, 0, 0); else if (d.key === 'sliding-door') T.makeTranslation(1.03 * e, 0, 0); else if (d.key === 'sliding-entrance') T.makeTranslation((l.side ? 1 : -1) * .5 * e, 0, 0); else T.makeRotationY((l.side ? -1 : 1) * (d.turn ?? 1) * 80 * Math.PI / 180 * e);
    l.m.multiplyMatrices(l.rest, T);
  }
}

/** Where a person can stand: 5 cm squares for the floor, 10 cm squares outside. */
export class Ground {
  constructor(info, outside) { this.a = open(info.grid); this.o = outside ? open(outside) : null; const G = info.grid; this.x0 = outside ? outside.x : G.x; this.y0 = outside ? outside.y : G.y; this.nx = Math.ceil(((outside ? outside.x + outside.nx * outside.step : G.x + G.nx * G.step) - this.x0) / .1); this.ny = Math.ceil((G.y + G.ny * G.step - this.y0) / .1); }
  free(x, y) { if (this.o) { if (Math.abs(x) < .62 && y > -7.15 && y < -5.9) return true; if (y < -6.5) return look(this.o, x, y); } return look(this.a, x, y); }
  height(x, y) { if (!this.o) return 0; for (const [a, b, c, d, p, q] of this.o.ramps || []) if (x >= a && x <= b && y >= c && y <= d) return p + (q - p) * (x - a) / (b - a) - PLATFORM; if (y > this.o.steps.y1) return 0; const { y0, y1 } = this.o.steps; return y < y0 ? -PLATFORM : -PLATFORM * (y1 - y) / (y1 - y0); }
  near(x, y, far = 1.5) { if (this.free(x, y)) return [x, y]; for (let r = .1; r < far; r += .1) for (let k = 0; k < 16; k++) { const a = k * Math.PI / 8, p = [x + r * Math.cos(a), y + r * Math.sin(a)]; if (this.free(...p)) return p; } return null; }
  clear(ax, ay, bx, by) { const l = Math.hypot(bx - ax, by - ay), n = Math.ceil(l / .06); for (let i = 1; i <= n; i++) if (!this.free(ax + (bx - ax) * i / n, ay + (by - ay) * i / n)) return false; return true; }
  path(ax, ay, bx, by) {                                                    // the shortest way round the furniture, as a few straight lines
    if (this.clear(ax, ay, bx, by)) return [[bx, by]];
    const { nx, ny, x0, y0 } = this, cell = (x, y) => Math.floor((y - y0) / .1) * nx + Math.floor((x - x0) / .1), mid = c => [x0 + (c % nx + .5) * .1, y0 + (Math.floor(c / nx) + .5) * .1], from = cell(ax, ay), to = cell(bx, by), g = new Float32Array(nx * ny).fill(1e9), prev = new Int32Array(nx * ny).fill(-1), done = new Uint8Array(nx * ny), heap = [], tx = to % nx, ty = Math.floor(to / nx);
    const push = (c, f) => { let i = heap.length; heap.push([f, c]); while (i) { const p = (i - 1) >> 1; if (heap[p][0] <= heap[i][0]) break; [heap[p], heap[i]] = [heap[i], heap[p]]; i = p; } }, pop = () => { const o = heap[0], l = heap.pop(); if (heap.length) { heap[0] = l; let i = 0; for (;;) { let k = 2 * i + 1; if (k >= heap.length) break; if (k + 1 < heap.length && heap[k + 1][0] < heap[k][0]) k++; if (heap[i][0] <= heap[k][0]) break; [heap[k], heap[i]] = [heap[i], heap[k]]; i = k; } } return o[1]; };
    g[from] = 0; push(from, 0); let found = false;
    while (heap.length) {
      const c = pop(); if (done[c]) continue; done[c] = 1; if (c === to) { found = true; break; } const cx = c % nx, cy = Math.floor(c / nx);
      for (let k = 0; k < 8; k++) { const dx = [1, -1, 0, 0, 1, 1, -1, -1][k], dy = [0, 0, 1, -1, 1, -1, 1, -1][k], X = cx + dx, Y = cy + dy; if (X < 0 || Y < 0 || X >= nx || Y >= ny) continue; const e = Y * nx + X; if (done[e] || (e !== to && !this.free(...mid(e)))) continue; const w = g[c] + (k < 4 ? 1 : 1.4142); if (w < g[e]) { g[e] = w; prev[e] = c; push(e, w + Math.hypot(X - tx, Y - ty)); } }
    }
    if (!found) return null; const way = [[bx, by]]; for (let c = prev[to]; c >= 0 && c !== from; c = prev[c]) way.push(mid(c)); way.reverse();
    const o = []; let p = [ax, ay], i = 0; while (i < way.length) { let j = way.length - 1; while (j > i && !this.clear(...p, ...way[j])) j--; o.push(way[j]); p = way[j]; i = j + 1; } return o;
  }
}
const open = g => ({ ...g, bits: bytes(g.free) });
const look = (g, x, y) => { const i = Math.floor((x - g.x) / g.step), j = Math.floor((y - g.y) / g.step); if (i < 0 || j < 0 || i >= g.nx || j >= g.ny) return false; const k = j * g.nx + i; return (g.bits[k >> 3] >> (k & 7) & 1) === 1; };
