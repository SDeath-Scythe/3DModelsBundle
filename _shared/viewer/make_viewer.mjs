// node make_viewer.mjs ITEM_DIR   -> ITEM_DIR/<key>.html, one file with the model, three.js and fonts inside
import { buildSync } from 'esbuild';
import fs from 'fs'; import path from 'path'; import { fileURLToPath } from 'url';
const here = path.dirname(fileURLToPath(import.meta.url)), dir = path.resolve(process.argv[2]);
const info = JSON.parse(fs.readFileSync(path.join(dir, 'item.json'))), key = info.key;
const size = JSON.parse(fs.readFileSync(path.join(dir, key + '.json')));
const glb = fs.readFileSync(path.join(dir, key + '.glb'));
const js = buildSync({ entryPoints: [path.join(here, 'main.js')], bundle: true, minify: true, write: false, format: 'iife', legalComments: 'none' }).outputFiles[0].text;
const font = w => fs.readFileSync(path.join(here, `node_modules/@fontsource/poppins/files/poppins-latin-${w}-normal.woff2`)).toString('base64');
const cm = v => v >= 1 ? v.toFixed(2) + ' m' : Math.round(v * 100) + ' cm';
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;');
const model = { swatches: info.swatches, hero: info.hero, exposure: info.exposure, fromBelow: info.fromBelow, noContact: info.noContact, moves: info.moves, cutaway: info.cutaway, inside: info.inside, outside: info.outside, floors: info.floors, instance: info.instance, mirror: info.mirror, glb: glb.toString('base64') };
const html = `<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>${esc(info.title)} 3D model</title>
<style>
@font-face{font-family:Poppins;font-weight:400;src:url(data:font/woff2;base64,${font(400)})}
@font-face{font-family:Poppins;font-weight:600;src:url(data:font/woff2;base64,${font(600)})}
*{box-sizing:border-box;margin:0}
html,body{height:100%;overflow:hidden;background:#e6e1d8;color:#24211d;font:400 14px/1.55 Poppins,Montserrat,system-ui,sans-serif}
#c{position:fixed;inset:0;width:100%;height:100%;display:block;cursor:grab;touch-action:none}#c:active{cursor:grabbing}
#panel{position:fixed;left:clamp(16px,4vw,56px);bottom:clamp(16px,6vh,56px);width:min(290px,calc(100vw - 32px));pointer-events:none}
#panel>*{pointer-events:auto}
h1{font-size:clamp(26px,3.4vw,44px);line-height:1.08;font-weight:600;letter-spacing:-.02em;text-wrap:balance}
h1 span{display:block;color:${info.accent || '#6b7f3a'}}
p{margin:12px 0 16px;color:#5f5a52;max-width:34ch}
.size{display:flex;gap:18px;margin-bottom:16px}.size b{display:block;font-weight:600;font-size:16px;font-variant-numeric:tabular-nums}.size span{color:#7a746a;font-size:12px}
.row{display:flex;align-items:center;gap:8px;margin-bottom:10px}.row span{color:#5f5a52;font-size:12px;min-width:64px}
button{font:inherit;color:inherit;cursor:pointer;border:0}
.dot{width:24px;height:24px;border-radius:50%;box-shadow:inset 0 0 0 1px #0002;outline:2px solid transparent;outline-offset:2px}.dot[aria-pressed=true]{outline-color:#24211d}
#bar{position:fixed;right:clamp(16px,4vw,56px);bottom:clamp(16px,6vh,56px);display:flex;gap:8px;flex-wrap:wrap;justify-content:flex-end}
#moves{display:flex;gap:8px}.move{background:${info.accent || '#6b7f3a'};color:#fffdf9;border-radius:99px;padding:8px 18px;font-size:13px;box-shadow:0 6px 24px #3b2f2230}
#views{display:flex;background:#fffdf9;border-radius:99px;padding:4px;box-shadow:0 6px 24px #3b2f2218}
#views button,#spin{background:none;border-radius:99px;padding:8px 14px;font-size:13px}#views button:hover{background:#e6e1d8}
#spin{background:#24211d;color:#fffdf9;padding:8px 18px;box-shadow:0 6px 24px #3b2f2230}#spin[aria-pressed=false]{background:#fffdf9;color:#24211d}
button:focus-visible{outline:2px solid ${info.accent || '#6b7f3a'};outline-offset:2px}
#views .go{font-weight:600;color:${info.accent || '#6b7f3a'}}.in #panel p,.in .size,.in #swatches{display:none}.in h1{font-size:20px;background:#fffdf9e6;border-radius:18px;padding:10px 18px;width:max-content;max-width:100%}.in h1 span{display:inline;margin-left:6px}
#hint{display:none;position:fixed;top:clamp(14px,4vh,32px);left:50%;transform:translateX(-50%);background:#fffdf9e6;border-radius:99px;padding:8px 18px;font-size:13px;color:#5f5a52;white-space:nowrap}.in #hint{display:block}
#msg{position:fixed;inset:0;display:grid;place-items:center;color:#7a746a}.ready #msg{display:none}
@media(max-width:900px){.in #panel{top:62px}#panel{top:16px;bottom:auto}p{display:none}.size{margin:10px 0}#bar{left:16px;right:16px;bottom:16px;justify-content:center}}
</style></head><body>
<canvas id="c" aria-label="3D view of the ${esc(info.title)}. Drag to turn, scroll or pinch to zoom."></canvas>
<div id="msg">Loading the model…</div>
${info.inside ? '<div id="hint">Tap the floor to walk, drag to look</div>' : ''}<section id="panel"><h1>${esc(info.title_a)}<span>${esc(info.title_b)}</span></h1><p>${esc(info.text)}</p>
<div class="size"><div><b>${cm(size.w)}</b><span>wide</span></div><div><b>${cm(size.d)}</b><span>deep</span></div><div><b>${cm(size.h)}</b><span>high</span></div></div>
<div id="swatches"></div></section>
<div id="bar"><div id="moves"></div><div id="views"></div><button id="spin" aria-pressed="true">Spin</button></div>
<script>window.MODEL=${JSON.stringify(model).replace(/</g, '\\u003c')}</script>
<script>${js.replace(/<\/script/g, '<\\/script')}</script>
</body></html>`;
fs.writeFileSync(path.join(dir, key + '.html'), html);
console.log(key + '.html', (html.length / 1e6).toFixed(2), 'MB');
