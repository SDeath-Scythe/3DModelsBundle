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
if (view === 'walk') {   // a room: tap the floor from every spot, tap every door, and see that both answer
  const V = w.VIEWER, frame = () => { q.splice(0).forEach(x => x(0)); }, bad = [];
  V.renderer.render = () => {};
  for (const p of V.spots) {
    V.enter(p); frame(); const a = V.cam.position.clone(); let best = 0;
    for (const [x, y] of [[.5, .9], [.35, .92], [.65, .92], [.5, .75], [.5, .68], [.1, .92], [.9, .92], [.2, .8], [.8, .8], [.95, .7], [.05, .7]]) {   // furniture may hide the floor in front, so try the sides too
      if (best > 1) break; V.enter(p); frame(); V.tap(W * x, H * y); for (let i = 0; i < 200; i++) frame(); best = Math.max(best, a.distanceTo(V.cam.position)); if (!V.box.containsPoint(V.cam.position)) bad.push(p.label + ' leaves the room'); }
    console.log(`walk from "${p.label}": ${best.toFixed(2)} m`); if (best < .3) bad.push(p.label + ' cannot walk');
  }
  for (const s of V.moving) s.to = 0;                          // a tap on the way may have opened one
  for (let i = 0; i < 80; i++) frame();
  for (const d of V.doors) {
    const c = new V.THREE.Box3().setFromObject(d.nodes[0]).getCenter(new V.THREE.Vector3()), st = V.moving[V.doors.indexOf(d)], lab = d.b.textContent; let ok = false;
    for (let k = 0; k < 8 && !ok; k++) {
      const e = c.clone().add(new V.THREE.Vector3(Math.cos(k * Math.PI / 4), .3, Math.sin(k * Math.PI / 4)).multiplyScalar(1.1));
      if (!V.box.containsPoint(e)) continue;
      V.enter({ eye: e.toArray(), look: c.toArray() }); frame(); V.tap(W / 2, H / 2); ok = st.to === 1; if (!ok && st.to) st.to = 0;
    }
    for (let i = 0; i < 60; i++) frame();
    console.log(`door "${lab}": ${ok && st.t === 1 ? 'opens and closes on a tap, now "' + d.b.textContent + '"' : 'no answer'}`); if (!(ok && st.t === 1)) bad.push(lab);
  }
  console.log(bad.length ? 'FAIL ' + bad.join(', ') : 'PASS walking and doors'); process.exit(bad.length ? 1 : 0);
}
if (view && view !== 'hero') [...w.document.querySelectorAll('#views button')].find(b => b.textContent === view).click();
const moving = view && (view === 'hero' || w.VIEWER.VIEWS[view]);
for (let i = 0; i < (moving ? 90 : 3); i++) { if (i > 2 && i < 87) { w.STOP = true; } const f = q.splice(0); f.forEach(x => x(0)); if (w.VIEWER.VIEWS[view]) w.VIEWER.place(w.VIEWER.VIEWS[view], true); if (!q.length) break; }
w.VIEWER.renderer.render(w.VIEWER.scene, w.VIEWER.cam);
const px = new Uint8Array(W * H * 4); gl.readPixels(0, 0, W, H, gl.RGBA, gl.UNSIGNED_BYTE, px);
await sharp(Buffer.from(px), { raw: { width: W, height: H, channels: 4 } }).flip().removeAlpha().png().toFile(out);
const seen = new Set(); let diff = 0; for (let i = 0; i < px.length; i += 4) { const d = Math.abs(px[i] - px[0]) + Math.abs(px[i + 1] - px[1]) + Math.abs(px[i + 2] - px[2]); if (d > 12) diff++; }
const side = w.VIEWER.box.max.clone().sub(w.VIEWER.box.min), slim = Math.max(side.x, side.z) < side.y / 8;       // a cord on a wall fills almost nothing
console.log(`${diff / (W * H) > (slim ? .001 : .02) ? 'PASS' : 'FAIL'} model covers ${(100 * diff / W / H).toFixed(slim ? 1 : 0)}% of the view, triangles ${w.VIEWER.renderer.info.render.triangles}, meshes ${Object.keys(w.VIEWER.mats).length} materials, buttons ${w.document.querySelectorAll('button').length}, messages ${errs.length ? errs.slice(0, 4).join(' | ').slice(0, 600) : 'none'}`);
process.exit(0);
