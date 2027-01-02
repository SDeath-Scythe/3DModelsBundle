// node walkthrough/tools/pack.mjs IN_FOLDER OUT_FOLDER NAME [MODULES]
// Turns an exported floor (floor.glb, floor.json and its light) into what the page loads: one .json with a record on every line, and pictures.
// Every item is stored once. Its plain parts become one mesh with the colour in its corners, so an item costs the phone one draw, or one for each texture.
import { createRequire } from 'module'; import path from 'path'; import fs from 'fs'; import crypto from 'crypto';
const [src, out, name, mods = '/tmp/nm'] = process.argv.slice(2);
const need = createRequire(path.join(import.meta.dirname, '../../_shared/viewer/package.json')), own = createRequire(path.join(mods, 'x.js'));
const { NodeIO } = need('@gltf-transform/core'), { ALL_EXTENSIONS } = need('@gltf-transform/extensions'), sharp = need('sharp'), { MeshoptSimplifier, MeshoptEncoder } = need('meshoptimizer');
const THREE = own('three'), { MeshBVH } = own('three-mesh-bvh');
await MeshoptSimplifier.ready; await MeshoptEncoder.ready;
const info = JSON.parse(fs.readFileSync(path.join(src, 'floor.json'))), inside = !!info.light, t0 = Date.now();
fs.mkdirSync(out, { recursive: true });
const root = (await new NodeIO().registerExtensions(ALL_EXTENSIONS).read(path.join(src, 'floor.glb'))).getRoot();
const nodes = new Map(root.listNodes().map(n => [n.getName(), n])), parent = new Map(); for (const n of root.listNodes()) for (const c of n.listChildren()) parent.set(c, n);
const M4 = a => new THREE.Matrix4().fromArray(a), r4 = v => +v.toFixed(4), hash = s => crypto.createHash('sha1').update(s).digest('hex').slice(0, 10);

// ---- pictures: each one once, by what is in it
const pics = new Map();
async function pic(t, kind) {
  if (!t) return null; const b = t.getImage(), id = `${kind}-${hash(b)}`;
  if (!pics.has(id)) { pics.set(id, 1); const f = path.join(out, `${id}.webp`); if (!fs.existsSync(f)) await sharp(Buffer.from(b)).webp({ quality: kind === 'nor' ? 72 : 84 }).toFile(f); }
  return id;
}

// ---- looks: what can't be written into the corners of a mesh (texture, bumps, glass, both sides)
const looks = [], lookOf = new Map(), matInfo = new Map();
for (const m of root.listMaterials()) {
  const e = k => m.listExtensions().find(x => x.extensionName === 'KHR_materials_' + k), coat = e('clearcoat'), em = m.getEmissiveFactor(), es = e('emissive_strength')?.getEmissiveStrength() ?? 1;
  const base = m.getBaseColorTexture(), nor = m.getNormalTexture(), blend = m.getAlphaMode() === 'BLEND', f = m.getBaseColorFactor(), trans = e('transmission')?.getTransmissionFactor() || 0;
  const L = { map: await pic(base, 'tex'), nor: await pic(nor, 'nor'), ns: nor ? r4(m.getNormalScale()) : 0, blend: +blend, two: +(m.getDoubleSided() && !blend) }, k = JSON.stringify(L);
  if (!lookOf.has(k)) { lookOf.set(k, looks.length); looks.push(L); }
  const c = coat ? coat.getClearcoatFactor() : 0, glow = Math.max(...em) * es;
  matInfo.set(m, { look: lookOf.get(k), rgb: f.slice(0, 3), a: blend ? Math.max(.08, f[3] * (1 - .6 * trans)) : 1, rough: Math.max(.04, m.getRoughnessFactor() * (1 - .35 * c)), metal: m.getMetallicFactor(), glow, em: glow ? em.map(v => v / Math.max(...em)) : null, coat: c, tex: !!(base || nor) });
}

// ---- items: leaves of doors apart, and every different item once
const shapes = new Map(), alike = new Map(), places = [];
function meshesOf(top, stop) {                                       // [mesh, matrix within the item]
  const o = [], inv = M4(top.getWorldMatrix()).invert();
  const go = n => { if (n !== top && stop.has(n)) return; if (n.getMesh()) o.push([n.getMesh(), inv.clone().multiply(M4(n.getWorldMatrix()))]); n.listChildren().forEach(go); }; go(top); return o;
}
const meshId = new Map(root.listMeshes().map((m, i) => [m, i]));
const TURN = new THREE.Matrix4().makeScale(-1, 1, 1), mirrored = n => M4(n.getWorldMatrix()).determinant() < 0;      // a mirrored copy gets a shape of its own: many copies drawn in one go can't be turned inside out
function shape(top, stop, it, extra = '') {
  const parts = meshesOf(top, stop); if (!parts.length) return null;
  if (mirrored(top)) for (const p of parts) p[1] = TURN.clone().multiply(p[1]);
  const made = JSON.stringify([it.key, it.fixed, it.group === 'furniture', extra, parts.map(([m]) => meshId.get(m))]), kin = alike.get(made) || alike.set(made, []).get(made), all = parts.map(([, x]) => x.elements);      // turned copies are never the same to the last digit: a millimetre apart still counts as the same
  const twin = kin.find(k => k.all.every((e, i) => e.every((v, j) => Math.abs(v - all[i][j]) < .0012))); if (twin) return twin.sig;
  const cases = it.key === 'bookcase' ? [...shapes.values()].filter(q => q.key === it.key) : []; if (cases.length > 2) return cases[(shape.turn = (shape.turn ?? -1) + 1) % 3].id;      // three rows of books are enough, six bookcases take turns
  const sig = hash(made + JSON.stringify(all.map(e => e.map(v => +v.toFixed(3))))); kin.push({ sig, all });
  if (!shapes.has(sig)) shapes.set(sig, { id: sig, key: it.key, fixed: it.fixed, stand: it.group === 'furniture', parts }); return sig;
}
const digits = new Map();
for (const it of info.items) {
  const top = nodes.get(it.node); if (!top) { console.log('no node', it.node); continue; }
  const stop = new Set(), m = n => (mirrored(n) ? M4(n.getWorldMatrix()).multiply(TURN) : M4(n.getWorldMatrix())).elements.filter((_, i) => i % 4 < 3).map(r4), base = { z: it.zone, s: it.size };
  if (it.lvl !== undefined) base.l = it.lvl; if (it.block !== undefined) base.b = it.block;
  if (it.group === 'ceiling') base.top = 1;
  if (it.door !== undefined) for (const l of info.doors[it.door].leaves) { const n = nodes.get(l); if (!n) throw 'no leaf ' + l; stop.add(n); }
  if (it.key === 'sign-digits') {                                    // numbers: each digit by itself, so another floor can show its own
    const ds = []; const go = n => { if (/\/digit_/.test(n.getName())) ds.push(n); n.listChildren().forEach(go); }; go(top);
    if (it.node === 'spare_digits') { for (const n of ds) digits.set(n.getName().split('_').pop().split('.')[0], shape(n, new Set([n]), it)); continue; }
    if (ds.length) { for (const n of ds) places.push({ ...base, id: shape(n, new Set([n]), it), m: m(n), ...(n.getName() === it.floor_digit ? { d: 1 } : {}) }); continue; }
  }
  if (it.key === 'floor-number-plate') { const go = n => { if (/digit/.test(n.getName())) { stop.add(n); if (info.floor === 'bedroom') places.push({ ...base, id: shape(n, new Set([n]), it), m: m(n), d: 2 }); else places.push({ ...base, id: shape(n, new Set([n]), it), m: m(n) }); return; } n.listChildren().forEach(go); }; go(top); }
  if (it.key === 'granite-beam' && base.l === 0 && m(top)[11] < 0) base.l = .6;      // these reach into the stairwells, and from there they stay out of sight
  const id = shape(top, stop, it); if (id) places.push({ ...base, id, m: m(top) });
  if (it.door !== undefined) info.doors[it.door].leaves.forEach((l, i) => places.push({ ...base, id: shape(nodes.get(l), new Set(), it), m: m(nodes.get(l)), door: it.door, leaf: i }));
}

// ---- one mesh for each look of each item: fewer triangles, soft shade in the corners, small numbers
const b64 = a => Buffer.from(a.buffer, a.byteOffset, a.byteLength).toString('base64'), clamp = (v, a, b) => Math.min(b, Math.max(a, v));
const dirs = [...Array(28)].map((_, i) => { const u = (i + .5) / 28, a = i * 2.39996323, r = Math.sqrt(u); return [Math.cos(a) * r, Math.sin(a) * r, Math.sqrt(1 - u)]; });
const AS_IT_IS = new Set(['kerb', 'street-bollard', 'drain-grate', 'driveway-ramp', 'pavement', 'road-crossing', 'road-straight', 'road-junction', 'parking-bays', 'pavement-corner', 'yard-slab', 'car-park-lane']), SMALL = new Set(['taxi-sign', 'crossing-sign', 'bus-shelter', 'hotel-totem', 'litter-bin', 'flagpole']);      // on the street you stand right beside these
const FINE = { 'prayer-clock': .12, 'qibla-sign': .2, 'sign-prayer': .3, 'wash-station': .35 };      // small letters and taps that must stay readable
const LESS = { 'plate-setting': 1, 'dining-chair': 1, 'bud-vase': 1, 'cruet-set': 1, 'ceiling-light': 1, 'ceiling-tray': 1, planter: 1, curtains: 1, bathrobe: 1, 'lounge-chair': 1, 'art-woven': 3, 'flower-arch': 1.15, 'flower-stand': 1.3, 'welcome-board': 1.4, 'housekeeping-cart': 1.6, 'laundry-shelf': 1.6, 'bottle-fridge': 1.3, 'wire-shelf': 1.3, 'garnish-tray': 1.2, 'drinks-station': 1, 'hot-dishes': 1, 'lattice-screen': 1 };      // things that may lose a little more
const TOPS = new Set(['pavers', 'flat-roof']);                            // of these only the top can be seen
const OUTSIDE = k => /^facade-|^glass-curtain/.test(k) && !/-(corner|end|crown)$|^facade-(slits|cornice)/.test(k);      // nobody sees the back of an outside wall, except above the roof terrace
const often = new Map(); for (const p of places) often.set(p.id, (often.get(p.id) || 0) + 1);
const lines = []; let before = 0, after = 0, bytes = 0; const heavy = [];
for (const S of shapes.values()) {
  const groups = new Map(); let tris = 0;
  for (const [mesh, X] of S.parts) {
    const N = new THREE.Matrix3().getNormalMatrix(X), flip = X.determinant() < 0;
    for (const p of mesh.listPrimitives()) {
      const P = p.getAttribute('POSITION'), Q = p.getAttribute('NORMAL'), U = p.getAttribute('TEXCOORD_0'), I = p.getIndices(), mi = matInfo.get(p.getMaterial());
      const g = groups.get(mi.look) || groups.set(mi.look, { pos: [], nor: [], uv: [], rgb: [], ext: [], idx: [], at: 0 }).get(mi.look), v = new THREE.Vector3(), e = [];
      const c = mi.glow ? mi.em : mi.rgb, col = [...c.map(x => Math.round(Math.sqrt(clamp(x, 0, 1)) * 255)), 255], ex = [Math.round(mi.rough * 255), Math.round(mi.metal * 255), Math.round(clamp(mi.glow / 16, 0, 1) ** .5 * 255), Math.round(mi.a * 255)];
      for (let i = 0; i < P.getCount(); i++) {
        v.fromArray(P.getElement(i, e)).applyMatrix4(X); g.pos.push(v.x, v.y, v.z); v.fromArray(Q.getElement(i, e)).applyMatrix3(N).normalize(); g.nor.push(v.x, v.y, v.z);
        if (U && mi.tex) { U.getElement(i, e); g.uv.push(e[0], e[1]); } else g.uv.push(0, 0); g.rgb.push(...col); g.ext.push(...ex);
      }
      const n = I ? I.getCount() : P.getCount(); for (let i = 0; i < n; i += 3) { const t = [0, 1, 2].map(k => g.at + (I ? I.getScalar(i + k) : i + k)); if (flip) t.reverse(); if (OUTSIDE(S.key) && t.every(k => g.nor[3 * k + 2] < -.95)) continue; if (TOPS.has(S.key) && !t.every(k => g.nor[3 * k + 1] > .9)) continue; g.idx.push(...t); }
      g.at += P.getCount(); tris += n / 3;
    }
  }
  before += tris; const rec = { t: 'shape', id: S.id, key: S.key, fixed: S.fixed, parts: [] }, made = [];
  for (const [look, g] of groups) {
    // the same corner twice becomes one
    const seen = new Map(), remap = new Uint32Array(g.at), keep = [];
    for (let i = 0; i < g.at; i++) { const k = [g.pos[3 * i], g.pos[3 * i + 1], g.pos[3 * i + 2]].map(x => Math.round(x * 2e4)).join() + '|' + [g.nor[3 * i], g.nor[3 * i + 1], g.nor[3 * i + 2]].map(x => Math.round(x * 60)).join() + '|' + Math.round(g.uv[2 * i] * 2e3) + ',' + Math.round(g.uv[2 * i + 1] * 2e3) + '|' + g.rgb.slice(4 * i, 4 * i + 3) + g.ext.slice(4 * i, 4 * i + 4); let j = seen.get(k); if (j === undefined) { j = keep.length; seen.set(k, j); keep.push(i); } remap[i] = j; }
    let idx = Uint32Array.from(g.idx, i => remap[i]); const n = keep.length, take = (a, w) => { const o = new Float32Array(n * w); keep.forEach((i, j) => { for (let k = 0; k < w; k++) o[j * w + k] = a[i * w + k]; }); return o; };
    const o = { look, pos: take(g.pos, 3), nor: take(g.nor, 3), uv: take(g.uv, 2), rgb: take(g.rgb, 4), ext: take(g.ext, 4), idx };
    if (idx.length > 240 && !AS_IT_IS.has(S.key)) {                                           // small round things lose corners that nobody sees
      const box = new THREE.Box3().setFromArray(o.pos), size = box.getSize(new THREE.Vector3()).length(), at = new Float32Array(n * 6);
      for (let i = 0; i < n; i++) { for (let k = 0; k < 3; k++) at[6 * i + k] = o.nor[3 * i + k]; at[6 * i + 3] = o.rgb[4 * i] / 255; at[6 * i + 4] = o.uv[2 * i]; at[6 * i + 5] = o.uv[2 * i + 1]; }
      const many = LESS[S.key] || (often.get(S.id) || 1) > 12, far = inside ? clamp(.0015 + .003 * size, .002, .006) * (FINE[S.key] || 1) * (many ? 1.5 * (LESS[S.key] || 1) : 1) : SMALL.has(S.key) ? .003 : .012, nw = many ? .08 : .12;      // how far a corner may move: 2 mm on a cup, 6 mm on a wall
      idx = MeshoptSimplifier.simplifyWithAttributes(idx, o.pos, 3, at, 6, [nw, nw, nw, .5, .3, .3], null, 36, Math.min(.04, far / size), ['Permissive', 'Prune'])[0]; o.idx = idx;
    }
    made.push(o);
  }
  // how much of the sky each corner sees, up to 60 cm away
  const solid = made.filter(o => !looks[o.look].blend); let bvh = null;
  if (!S.fixed && solid.length && inside) {
    const g = new THREE.BufferGeometry(), pos = [], ix = []; let at = 0; for (const o of solid) { for (const x of o.pos) pos.push(x); for (const i of o.idx) ix.push(i + at); at += o.pos.length / 3; }
    if (S.stand) { const c = at; for (const [a, b] of [[-9, -9], [9, -9], [9, 9], [-9, 9]]) pos.push(a, -.002, b); ix.push(c, c + 2, c + 1, c, c + 3, c + 2); }
    g.setAttribute('position', new THREE.BufferAttribute(new Float32Array(pos), 3)); g.setIndex(ix); bvh = new MeshBVH(g);
  }
  const ray = new THREE.Ray(), nn = new THREE.Vector3(), tt = new THREE.Vector3(), bb = new THREE.Vector3(), FAR = .6;
  for (const o of made) {
    const used = new Uint8Array(o.pos.length / 3); for (const i of o.idx) used[i] = 1;
    const ix = new Uint32Array(o.idx), [map, n] = MeshoptEncoder.reorderMesh(ix, true, false);      // ix now holds the triangles in the new order
    const ao = new Uint8Array(used.length).fill(255), step = used.length > 9000 ? 2 : 1;
    // the shade is measured a little inside the faces that meet in a corner: the corner itself can stand in a trim strip, and a big face with four corners would go black
    const mid = new Float32Array(used.length * 4), M = new THREE.Vector3(), V = new THREE.Vector3();
    for (let t = 0; t < o.idx.length; t += 3) { const c = [0, 1, 2].map(k => o.idx[t + k]); M.set(0, 0, 0); for (const i of c) M.add(V.fromArray(o.pos, 3 * i)); M.divideScalar(3); for (const i of c) { mid[4 * i] += M.x; mid[4 * i + 1] += M.y; mid[4 * i + 2] += M.z; mid[4 * i + 3]++; } }
    if (bvh) for (let i = 0; i < used.length; i++) if (used[i]) {
      M.fromArray(mid, 4 * i).divideScalar(mid[4 * i + 3]).sub(V.fromArray(o.pos, 3 * i)); const away = M.length(), from = V.addScaledVector(M, away > 1e-6 ? Math.min(.25, .04 / away) : 0);
      nn.fromArray(o.nor, 3 * i); tt.set(Math.abs(nn.x) > .8 ? 0 : 1, Math.abs(nn.x) > .8 ? 1 : 0, 0).cross(nn).normalize(); bb.crossVectors(nn, tt); let open = 0, all = 0;
      for (let k = 0; k < dirs.length; k += step) { const d = dirs[k]; ray.direction.set(0, 0, 0).addScaledVector(tt, d[0]).addScaledVector(bb, d[1]).addScaledVector(nn, d[2]); ray.origin.copy(from).addScaledVector(nn, .003); const h = bvh.raycastFirst(ray, THREE.DoubleSide, 0, FAR); open += h ? (h.distance / FAR) ** .8 : 1; all++; }
      const least = S.key === 'wedding-cake' ? .65 : .12; ao[i] = Math.round(255 * clamp(least + (1 - least) * open / all, 0, 1));      // the rows of icing pearls would turn the white tiers grey
    }
    const lo = [1e9, 1e9, 1e9], hi = [-1e9, -1e9, -1e9]; for (let i = 0; i < used.length; i++) if (used[i]) for (let k = 0; k < 3; k++) { lo[k] = Math.min(lo[k], o.pos[3 * i + k]); hi[k] = Math.max(hi[k], o.pos[3 * i + k]); }
    const sc = lo.map((v, k) => Math.max(1e-6, hi[k] - v)), L = looks[o.look], tex = L.map || L.nor; let us = 0; if (tex) for (const v of o.uv) us = Math.max(us, Math.abs(v)); us = us || 1;
    for (let i = 0; i < ao.length; i++) o.rgb[4 * i + 3] = ao[i];
    // every corner in one row of bytes: place 3 x 16 bits, 2 empty, direction 3 x 8, 1 empty, colour and shade 4 x 8, surface 4 x 8, then the place on the texture 2 x 16
    const wide = tex ? 24 : 20, raw = new ArrayBuffer(n * wide), D = new DataView(raw);
    for (let i = 0; i < used.length; i++) if (used[i]) {
      const q = map[i] * wide; for (let k = 0; k < 3; k++) { D.setUint16(q + 2 * k, Math.round((o.pos[3 * i + k] - lo[k]) / sc[k] * 65535), true); D.setInt8(q + 8 + k, Math.round(clamp(o.nor[3 * i + k], -1, 1) * 127)); }
      for (let k = 0; k < 4; k++) { D.setUint8(q + 12 + k, o.rgb[4 * i + k]); D.setUint8(q + 16 + k, o.ext[4 * i + k]); } if (tex) for (let k = 0; k < 2; k++) D.setInt16(q + 20 + 2 * k, Math.round(o.uv[2 * i + k] / us * 32767), true);
    }
    const part = { l: o.look, n, i: ix.length, w: wide, lo: lo.map(r4), sc: sc.map(v => +v.toFixed(5)), us: +us.toFixed(5),
      v: b64(MeshoptEncoder.encodeVertexBuffer(new Uint8Array(raw), n, wide)), x: b64(MeshoptEncoder.encodeIndexBuffer(new Uint8Array(ix.buffer), ix.length, 4)) };
    rec.parts.push(part); after += ix.length;
  }
  const s = JSON.stringify(rec); bytes += s.length; heavy.push([rec.parts.reduce((a, p) => a + p.i / 3, 0), tris, S.key, s.length]); lines.push(s);
}
const { items, doors, ...head } = info, zones = info.zones;
const count = new Map(); for (const p of places) count.set(p.id, (count.get(p.id) || 0) + 1);
const first = JSON.stringify({ t: 'floor', name, ...head, looks, doors: doors.map(({ node, leaves, ...d }) => d), digits: Object.fromEntries(digits), shapes: shapes.size, places: places.length });
fs.writeFileSync(path.join(out, `${name}.json`), '[\n' + [first, ...lines, ...places.map(p => JSON.stringify({ t: 'place', ...p }))].join(',\n') + '\n]\n');
heavy.sort((a, b) => b[0] - a[0]);
console.log(`${name}: ${shapes.size} shapes, ${places.length} places, ${looks.length} looks, ${pics.size} pictures, ${(fs.statSync(path.join(out, name + '.json')).size / 1e6).toFixed(1)} MB, ${((Date.now() - t0) / 1e3).toFixed(0)} s`);
const by = new Map(lines.map(l => { const r = JSON.parse(l); return [r.id, r.parts.reduce((a, p) => a + p.i / 3, 0)]; }));
const zt = {}; for (const p of places) zt[p.z] = (zt[p.z] || 0) + by.get(p.id); console.log('triangles in a zone', Object.fromEntries(Object.entries(zt).map(([z, n]) => [zones[z]?.cell || 'outside', Math.round(n / 1e3) + 'k'])));
console.log(heavy.slice(0, 14).map(h => `${h[2]} ${h[1]}→${Math.round(h[0])}`).join(', '));

// ---- light, by day and in the evening
if (inside) for (const [tag, eve] of [['', ''], ['eve_', 'eve-']]) {
  if (!fs.existsSync(path.join(src, tag + 'light.png'))) continue;
  for (const [a, b] of [['light', 'full'], ['light_empty', 'bare']]) await sharp(path.join(src, tag + a + '.png')).webp({ quality: 92, smartSubsample: true }).toFile(path.join(out, `${name}-${eve}${b}.webp`));
  // reflections: for each zone a sharp picture all around it and four that are more and more blurred, one under the other
  const W = 512, H = 256, sizes = [[512, 256], [256, 128], [128, 64], [64, 32], [64, 32]], blur = [0, .012, .05, .15, .32], cols = Math.ceil(Math.sqrt(zones.length * (H * 2 + 40) / (W + 4))), TW = W + 4, TH = 256 + 128 + 10, rows = Math.ceil(zones.length / cols), tiles = [];
  for (let i = 0; i < zones.length; i++) {
    const f = path.join(src, `${tag}round_${String(i).padStart(2, '0')}.png`), { data } = await sharp(f).resize(W, H).removeAlpha().raw().toBuffer({ resolveWithObject: true });
    let cur = Float32Array.from(data, v => (v / 255) ** 2 * 8); const X = (i % cols) * TW, Y = Math.floor(i / cols) * TH; let ox = 0;
    const small = await (async () => { const o = new Float32Array(64 * 32 * 3); for (let y = 0; y < 32; y++) for (let x = 0; x < 64; x++) for (let c = 0; c < 3; c++) { let s = 0; for (let b = 0; b < 8; b++) for (let a = 0; a < 8; a++) s += cur[((y * 8 + b) * W + x * 8 + a) * 3 + c]; o[(y * 64 + x) * 3 + c] = s / 64; } return o; })();
    for (let l = 0; l < 5; l++) {
      const [w, h] = sizes[l], o = new Float32Array(w * h * 3);
      if (l === 0) o.set(cur); else {
        const base = l < 3 ? cur : small, bw = l < 3 ? W : 64, bh = l < 3 ? H : 32, r = Math.PI * blur[l], sm = l < 3 ? 40 : 160;
        for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {        // look around each direction, in a cone that grows
          const th = (y + .5) / h * Math.PI, ph = (x + .5) / w * 2 * Math.PI, d = [Math.sin(th) * Math.cos(ph), Math.cos(th), Math.sin(th) * Math.sin(ph)], t = Math.abs(d[1]) > .9 ? [1, 0, 0] : [0, 1, 0];
          const a = [t[1] * d[2] - t[2] * d[1], t[2] * d[0] - t[0] * d[2], t[0] * d[1] - t[1] * d[0]], al = Math.hypot(...a); a.forEach((_, k) => a[k] /= al); const b = [d[1] * a[2] - d[2] * a[1], d[2] * a[0] - d[0] * a[2], d[0] * a[1] - d[1] * a[0]];
          const s = [0, 0, 0]; let ws = 0;
          for (let k = 0; k < sm; k++) { const q = Math.sqrt((k + .5) / sm) * r * 1.6, an = k * 2.39996, cw = Math.exp(-1.2 * (q / r) ** 2), sn = Math.sin(q), v = [0, 1, 2].map(j => d[j] * Math.cos(q) + (a[j] * Math.cos(an) + b[j] * Math.sin(an)) * sn);
            const yy = clamp(Math.floor(Math.acos(clamp(v[1], -1, 1)) / Math.PI * bh), 0, bh - 1), xx = (Math.floor((Math.atan2(v[2], v[0]) / (2 * Math.PI) + 1) * bw)) % bw, p = (yy * bw + xx) * 3; for (let c = 0; c < 3; c++) s[c] += base[p + c] * cw; ws += cw; }
          for (let c = 0; c < 3; c++) o[(y * w + x) * 3 + c] = s[c] / ws;
        }
      }
      const px = Buffer.alloc((w + 4) * (h + 2) * 3);                    // two columns run on around the back, one row at the poles
      for (let y = -1; y <= h; y++) for (let x = -2; x < w + 2; x++) for (let c = 0; c < 3; c++) px[((y + 1) * (w + 4) + x + 2) * 3 + c] = Math.round(Math.sqrt(clamp(o[(clamp(y, 0, h - 1) * w + (x + w) % w) * 3 + c] / 8, 0, 1)) * 255);
      const px0 = l === 0 ? 0 : ox; if (l && l < 3) ox += w + 4; tiles.push({ input: px, raw: { width: w + 4, height: h + 2, channels: 3 }, left: X + px0, top: Y + (l === 0 ? 0 : H + 2) + (l === 4 ? 34 : 0) });
    }
  }
  const RW = cols * TW, RH = rows * TH; await sharp({ create: { width: RW, height: RH, channels: 3, background: '#000' } }).composite(tiles).webp({ quality: 86, smartSubsample: true }).toFile(path.join(out, `${name}-${eve}round.webp`));
  console.log('reflections', RW, RH, cols, 'in a row');
  if (eve) continue;
  const j = fs.readFileSync(path.join(out, name + '.json'), 'utf8').replace('"t":"floor",', `"t":"floor","round":${JSON.stringify({ w: RW, h: RH, cols, tw: TW, th: TH })},`); fs.writeFileSync(path.join(out, name + '.json'), j);
}
