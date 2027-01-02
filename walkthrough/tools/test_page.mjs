// node walkthrough/tools/test_page.mjs OUT_PREFIX WxH STEP...
// Runs the page's own code with a software WebGL and saves what the 3D view shows. A step is JavaScript, or @FILE with it, that can use HOTEL, wait(seconds) and shot(name).
import fs from 'fs'; import path from 'path'; import { createRequire } from 'module';
const here = import.meta.dirname, need = createRequire(path.join(here, '../../_shared/viewer/package.json')), createGL = need('gl'), { JSDOM } = need('jsdom'), sharp = need('sharp'), esbuild = need('esbuild');
const [out, dim, ...steps] = process.argv.slice(2), [W, H] = dim.split('x').map(Number), page = path.join(here, '../page');
const code = (await esbuild.build({ entryPoints: [path.join(page, 'main.js')], bundle: true, format: 'iife', write: false, target: 'es2022' })).outputFiles[0].text;
const errs = [], dom = new JSDOM(fs.readFileSync(path.join(page, 'index.html'), 'utf8').replace(/<script[\s\S]*?<\/script>/g, ''), { pretendToBeVisual: true }), w = dom.window;
const gl = createGL(W, H, { alpha: true, antialias: true, preserveDrawingBuffer: true }, { contextType: 'webgl2', backend: 'swiftshader' }), canvas = w.document.querySelector('#c'); canvas.getContext = () => gl; canvas.setPointerCapture = () => {};
Object.defineProperty(w, 'innerWidth', { value: W }); Object.defineProperty(w, 'innerHeight', { value: H });
let q = [], clock = 0; const put = o => { for (const k in o) Object.defineProperty(w, k, { value: o[k], writable: true, configurable: true }); };
put({ devicePixelRatio: 1, requestAnimationFrame: f => q.push(f), matchMedia: s => ({ matches: /hover: none/.test(s) && !!process.env.TOUCH }), WebGL2RenderingContext: createGL.WebGL2RenderingContext, performance, GL_OPTS: { context: gl }, NO_AHEAD: !process.env.AHEAD,
  fetch: async u => { const b = fs.readFileSync(path.join(page, u)); return { ok: true, arrayBuffer: async () => b.buffer.slice(b.byteOffset, b.byteOffset + b.byteLength) }; }, Blob, TextDecoder, atob, WebAssembly,
  createImageBitmap: async b => { const r = await sharp(Buffer.from(await b.arrayBuffer())).ensureAlpha().raw().toBuffer({ resolveWithObject: true }); return { width: r.info.width, height: r.info.height, data: new Uint8Array(r.data), close() {} }; } });
for (const k of ['Uint8Array', 'Uint8ClampedArray', 'Float32Array', 'Float64Array', 'Uint16Array', 'Uint32Array', 'Int8Array', 'Int16Array', 'Int32Array', 'ArrayBuffer', 'DataView', 'Map', 'Set', 'WeakMap', 'Promise']) put({ [k]: globalThis[k] });
put({ console: { ...console, error: (...a) => errs.push(a.map(String).join(' ') + (a[0]?.stack || '')), warn: (...a) => errs.push('warn: ' + a.join(' ')) } });
// Nobody hears this page: a stand-in for the sound keeps the loudness that the page asks for, in `value`.
const dial = v => ({ value: v, setTargetAtTime(x) { this.value = x; } }), node = o => ({ connect: n => n, start() {}, ...o });
put({ AudioContext: class { constructor() { this.state = 'running'; this.destination = {}; } get currentTime() { return clock / 1000; } createGain() { return node({ gain: dial(1) }); } createBiquadFilter() { return node({ frequency: dial(350) }); } createBufferSource() { const n = node({}); if (this.ready) n.start = () => { w.RANG = (w.RANG || 0) + 1; }; return n; } async decodeAudioData(b) { if (b.byteLength < 5000) throw new Error('empty sound'); return { bytes: b.byteLength }; } async resume() { this.state = 'running'; this.ready = true; } async suspend() { this.state = 'suspended'; } close() {} } });
const g = new Proxy(w, { get: (t, k) => k === 'window' || k === 'self' || k === 'globalThis' ? g : (k in t ? (typeof t[k] === 'function' && /^(addEventListener|removeEventListener|setTimeout|clearTimeout)$/.test(k) ? t[k].bind(w) : t[k]) : globalThis[k]), has: () => true, set: (t, k, v) => { t[k] = v; return true; } });
const real = Date.now(); new Function('window', `with(window){${code}\n}`)(g);
const tick = () => { clock += 33; const f = q; q = []; f.forEach(x => x(clock)); }; let paint = null;
for (let i = 0; i < 1200 && !w.HOTEL && !errs.some(e => !e.startsWith('warn')); i++) await new Promise(r => setTimeout(r, 50));
if (!w.HOTEL) { console.log('FAIL did not open', errs.join('\n').slice(0, 3000)); process.exit(1); }
for (let i = 0; i < 1200 && !process.env.EARLY && !w.HOTEL.ready.has('ground'); i++) await new Promise(r => setTimeout(r, 50));      // EARLY=1 begins as soon as the outside shows
const HOTEL = w.HOTEL, R = HOTEL.renderer, render = R.render.bind(R); R.render = () => { R.info.render.frame++; }; HOTEL.__render = render; console.log('open after', Date.now() - real, 'ms');
const wait = async s => { for (let i = 0; i < s * 30; i++) { tick(); if (i % 6 === 0) await new Promise(r => setTimeout(r, 1)); } };
const shot = async name => { HOTEL.S.dirty = 2; tick(); R.info.reset(); const t = Date.now(); render(HOTEL.scene, HOTEL.cam); gl.finish(); const px = new Uint8Array(W * H * 4); gl.readPixels(0, 0, W, H, gl.RGBA, gl.UNSIGNED_BYTE, px);
  await sharp(Buffer.from(px), { raw: { width: W, height: H, channels: 4 } }).flip().removeAlpha().jpeg({ quality: 88 }).toFile(`${out}${name}.jpg`); console.log(`${name}: ${R.info.render.triangles} triangles, ${R.info.render.calls} draws, ${Date.now() - t} ms; ${w.document.querySelector('#where').textContent}`); };
const $ = s => w.document.querySelector(s), check = (ok, what) => console.log(ok ? 'PASS' : 'FAIL', what);
for (let s of steps) { if (s.startsWith('@')) s = fs.readFileSync(s.slice(1), 'utf8'); await new Function('HOTEL', 'wait', 'shot', '$', 'check', 'sleep', `return (async () => { ${s} })()`)(HOTEL, wait, shot, $, check, ms => new Promise(r => setTimeout(r, ms))); }
console.log('messages', errs.length ? [...new Set(errs)].slice(0, 5).join('\n').slice(0, 2500) : 'none'); process.exit(0);
