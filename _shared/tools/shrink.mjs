// node _shared/tools/shrink.mjs FILE.glb   makes a room's GLB smaller: shared data once, compact numbers. Needs no decoder in the browser.
import { createRequire } from 'module'; import path from 'path'; import fs from 'fs';
const require = createRequire(path.join(import.meta.dirname, '../viewer/package.json'));
const { NodeIO, Logger } = require('@gltf-transform/core'), { ALL_EXTENSIONS } = require('@gltf-transform/extensions'), { dedup, prune, quantize, weld } = require('@gltf-transform/functions');
const f = process.argv[2], io = new NodeIO().registerExtensions(ALL_EXTENSIONS), before = fs.statSync(f).size, doc = await io.read(f);
doc.setLogger(new Logger(Logger.Verbosity.ERROR));
await doc.transform(dedup(), weld(), quantize({ quantizePosition: 14, quantizeNormal: 10, quantizeTexcoord: 14 }), prune({ keepLeaves: true, keepExtras: true }));
await io.write(f, doc);
console.log(`${path.basename(f)} ${(before / 1e6).toFixed(2)} MB to ${(fs.statSync(f).size / 1e6).toFixed(2)} MB`);
