// node test_viewer.mjs FILE.html OUT.png [view] [WxH]
// Runs the finished HTML's own scripts against a software WebGL 2 and saves what the canvas shows.
import fs from 'fs'; import vm from 'vm'; import { createRequire } from 'module';
const require = createRequire(import.meta.url), createGL = require('gl'), { JSDOM } = require('jsdom'), sharp = require('sharp');
const [, , file, out, view, dim] = process.argv, [W, H] = (dim || '1200x750').split('x').map(Number);
const errs = [], dom = new JSDOM(fs.readFileSync(file, 'utf8').replace(/<script>[\s\S]*<\/script>/, ''), { pretendToBeVisual: true });
const w = dom.window, gl = createGL(W, H, { alpha: true, antialias: true, preserveDrawingBuffer: true }, { contextType: 'webgl2', backend: 'swiftshader' });
if (!gl) throw new Error('no WebGL');
const canvas = w.document.querySelector('#c');
canvas.getContext = () => gl; canvas.setPointerCapture = () => {}; 
Object.defineProperty(w, 'innerWidth', { value: W }); Object.defineProperty(w, 'innerHeight', { value: H });
const { WebGL2RenderingContext } = createGL;
const q = [];
const put = o => { for (const k in o) Object.defineProperty(w, k, { value: o[k], writable: true, configurable: true }); };
put({ devicePixelRatio: 1, requestAnimationFrame: f => q.push(f), WebGL2RenderingContext, TextDecoder, TextEncoder, performance,
  Uint8Array, Float32Array, Uint16Array, Uint32Array, Int8Array, Int16Array, Int32Array, ArrayBuffer, DataView, Uint8ClampedArray, atob,
  Blob, fetch: async u => fetch(u), URL: Object.assign(URL, {}), GL_OPTS: { context: gl },
  createImageBitmap: async b => { const r = await sharp(Buffer.from(await b.arrayBuffer())).ensureAlpha().raw().toBuffer({ resolveWithObject: true });
    return { width: r.info.width, height: r.info.height, data: new Uint8Array(r.data), close() {} }; } });
const con = { ...console, error: (...a) => { errs.push(a.join(' ')); }, warn: (...a) => errs.push('warn: ' + a.join(' ')) };
put({ console: con });
const g = new Proxy(w, { get: (t, k) => k === 'window' || k === 'self' || k === 'globalThis' ? g : (k in t ? (typeof t[k] === 'function' && /^(addEventListener|removeEventListener|setTimeout|clearTimeout)$/.test(k) ? t[k].bind(w) : t[k]) : globalThis[k]), has: () => true, set: (t, k, v) => { t[k] = v; return true; } });
const src = [...fs.readFileSync(file, 'utf8').matchAll(/<script>([\s\S]*?)<\/script>/g)].map(m => m[1]);
for (const s of src) new Function('window', `with(window){${s}\n}`)(g);
for (let i = 0; i < 200 && !w.VIEWER; i++) await new Promise(r => setTimeout(r, 50));
if (!w.VIEWER) { console.log('FAIL', w.document.querySelector('#msg').textContent, errs); process.exit(1); }
w.VIEWER.ctl.autoRotate = false;
if (view && view !== 'hero') [...w.document.querySelectorAll('#views button')].find(b => b.textContent === view).click();
for (let i = 0; i < (view ? 90 : 3); i++) { if (i > 2 && i < 87) { w.STOP = true; } const f = q.splice(0); f.forEach(x => x(0)); if (view && view !== 'hero') w.VIEWER.place(w.VIEWER.VIEWS[view], true); if (!q.length) break; }
w.VIEWER.renderer.render(w.VIEWER.scene, w.VIEWER.cam);
const px = new Uint8Array(W * H * 4); gl.readPixels(0, 0, W, H, gl.RGBA, gl.UNSIGNED_BYTE, px);
await sharp(Buffer.from(px), { raw: { width: W, height: H, channels: 4 } }).flip().removeAlpha().png().toFile(out);
const seen = new Set(); let diff = 0; for (let i = 0; i < px.length; i += 4) { const d = Math.abs(px[i] - px[0]) + Math.abs(px[i + 1] - px[1]) + Math.abs(px[i + 2] - px[2]); if (d > 24) diff++; }
console.log(`${diff / (W * H) > .02 ? 'PASS' : 'FAIL'} model covers ${(100 * diff / W / H).toFixed(0)}% of the view, triangles ${w.VIEWER.renderer.info.render.triangles}, meshes ${Object.keys(w.VIEWER.mats).length} materials, buttons ${w.document.querySelectorAll('button').length}, messages ${errs.length ? errs.slice(0, 4).join(' | ').slice(0, 600) : 'none'}`);
process.exit(0);
