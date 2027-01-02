// node _shared/tools/light_items.mjs [ITEM ...]   light copies of the items for whole floors and for the walk through the hotel.
// Parts that never move are joined, fine curves get fewer triangles, and pictures are made smaller. The full items stay as they are.
// The copies go to _shared/light/, which is not kept in the repo: run this once before you build a floor.
import { createRequire } from 'module';
import fs from 'fs'; import path from 'path'; 

const require = createRequire(path.join(import.meta.dirname, '../viewer/package.json'));
const { NodeIO, Logger } = require('@gltf-transform/core'), { ALL_EXTENSIONS } = require('@gltf-transform/extensions'), sharp = require('sharp');
const { dedup, join, prune, weld, simplify, textureCompress } = require('@gltf-transform/functions'), { MeshoptSimplifier } = require('meshoptimizer');
const ROOT = path.join(import.meta.dirname, '..', '..'), OUT = path.join(ROOT, '_shared', 'light');
const KEEP = ['bookcase', 'laundry-shelf', 'long-table', 'meeting-table', 'mirror-wall', 'sign-digits'];      // rooms change single parts of these
const FINE = { 'flower-arch': .004, 'foam-mat': .0005, 'play-house': .0004, 'toy-shelf': .0008 };                              // the largest change allowed, where thin hoops would get corners and flat boards would get creases
const io = new NodeIO().registerExtensions(ALL_EXTENSIONS);
fs.mkdirSync(OUT, { recursive: true });
const tris = d => d.getRoot().listNodes().reduce((n, o) => n + (o.getMesh() ? o.getMesh().listPrimitives().reduce((s, p) => s + p.getIndices().getCount() / 3, 0) : 0), 0);
const want = process.argv.slice(2).length ? process.argv.slice(2) : fs.readdirSync(path.join(ROOT, 'items'));
await MeshoptSimplifier.ready;
let A = 0, B = 0, MB = 0;
for (const k of want) {
  const doc = await io.read(path.join(ROOT, 'items', k, k + '.glb')), a = tris(doc); doc.setLogger(new Logger(Logger.Verbosity.ERROR));
  if (!KEEP.includes(k)) await doc.transform(join({ keepNamed: false, keepMeshes: false }));
  await doc.transform(weld());
  const goal = 2500 + .10 * a;                                     // small items stay as they are, heavy ones keep about a tenth
  for (const [e, r] of [[.0012, 1], [.003, 1.1], [.008, 1.3], [.02, 1.7]]) {
    const t = tris(doc); if (t <= goal * r || e > (FINE[k] || 1)) break;
    await doc.transform(simplify({ simplifier: MeshoptSimplifier, ratio: goal / t, error: e, lockBorder: false }));
  }
  await doc.transform(dedup(), prune(), textureCompress({ encoder: sharp, resize: [512, 512], quality: 82 }));
  const f = path.join(OUT, k + '.glb'); await io.write(f, doc);
  const b = tris(doc); A += a; B += b; MB += fs.statSync(f).size / 1e6;
  console.log(`${k}: ${a} -> ${Math.round(b)} triangles, ${(fs.statSync(f).size / 1e6).toFixed(2)} MB, ${doc.getRoot().listMeshes().length} meshes`);
}
console.log(`all: ${A} -> ${Math.round(B)} triangles, ${MB.toFixed(1)} MB`);
