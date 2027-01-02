// How the rooms are lit. The light was worked out beforehand, on the floor, ceiling and four walls of every room;
// everything that stands in a room takes its light from those six pictures, by the way each surface faces.
import * as THREE from './lib/three.module.min.js';

/** 0 is daylight, 1 is evening. Every surface reads these, so the whole restaurant changes at once. */
export const DUSK = { value: 0 }, POOL = { value: new THREE.DataTexture(new Uint8Array([0, 0, 0, 255]), 1, 1) }, POOL_AT = { value: new THREE.Vector4(-84, -62, 168, 124) };      // POOL is a map of the ground with the lamp light on it: where it begins, and how wide and deep it is

const vertex = /* glsl */`
in vec4 col; in vec4 ext;
uniform mat4 uAt;                       // a door leaf has its own place; everything else is already where it belongs
out vec3 vP, vW, vN; out vec4 vC, vE;
#ifdef TEX
out vec2 vU;
#endif
void main() {
  vec4 p = uAt * vec4(position, 1.); vP = p.xyz; vN = mat3(uAt) * normal; vC = vec4(col.rgb * col.rgb, col.a); vE = vec4(ext.xy, ext.z * ext.z * 16., ext.w);
#ifdef TEX
  vU = uv;
#endif
  vec4 w = modelMatrix * p; vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w;
}`;

const fragment = /* glsl */`
in vec3 vP, vW, vN; in vec4 vC, vE;
uniform vec3 uLo, uSize, uEye;          // the room as a box, and where its reflection was taken
uniform vec4 uRect[6]; uniform vec2 uMap; uniform sampler2D uLight, uRound, uLightE, uRoundE; uniform vec4 uTile; uniform vec2 uRoundSize; uniform float uFixed, uDusk, uEve, uDim;
#ifdef TEX
in vec2 vU;
#endif
#ifdef BASE
uniform sampler2D uBase;
#endif
#ifdef BUMP
uniform sampler2D uBump; uniform float uDeep;
#endif
#define PI 3.14159265
vec3 lit(int i, vec2 at) {              // one of the six pictures of light
  vec4 r = uRect[i]; vec2 p = r.xy + clamp(at * r.zw, vec2(.5), r.zw - .5); p = vec2(p.x, uMap.y - p.y) / uMap; float e = uDusk * uEve; vec3 v = vec3(0.);
  if (e < 1.) { vec3 a = textureLod(uLight, p, 0.).rgb; v = a * a * (1. - e); } if (e > 0.) { vec3 a = textureLod(uLightE, p, 0.).rgb; v += a * a * e; } v *= 4.; return v + .085 * exp(-10. * v);        // the darkest corners keep a little light, as under the stairs
}
vec3 seen(vec3 d, float level) {        // the room as a mirror sees it, from sharp (0) to very blurred (4)
  vec2 at = vec2(atan(d.x, -d.z) / (2. * PI) + .5, acos(clamp(d.y, -1., 1.)) / PI); float l = clamp(level, 0., 4.), a = floor(l), b = min(a + 1., 4.);
  vec3 o = vec3(0.); float e = uDusk * uEve;
  for (int k = 0; k < 2; k++) {
    float n = k == 0 ? a : b, w = k == 0 ? 1. - (l - a) : l - a; if (w < .03) continue; vec2 s = n < .5 ? vec2(512., 256.) : n < 1.5 ? vec2(256., 128.) : n < 2.5 ? vec2(128., 64.) : vec2(64., 32.);
    vec2 c = n < .5 ? vec2(0.) : vec2(n < 1.5 ? 0. : n < 2.5 ? 260. : 392., n > 3.5 ? 292. : 258.);
    c = (uTile.xy + c + vec2(2., 1.) + at * s) / uRoundSize;
    if (e < 1.) { vec3 v = textureLod(uRound, c, 0.).rgb; o += v * v * 8. * w * (1. - e); } if (e > 0.) { vec3 v = textureLod(uRoundE, c, 0.).rgb; o += v * v * 8. * w * e; }
  }
  return o;
}
void main() {
  vec3 n = normalize(vN), eye = normalize(cameraPosition - vW);
#ifdef TWO
  if (!gl_FrontFacing) n = -n;
#endif
#ifdef BUMP
  { vec3 a = dFdx(vP), b = dFdy(vP); vec2 s = dFdx(vU), t = dFdy(vU); vec3 q = cross(b, n), r = cross(n, a), T = q * s.x + r * t.x, B = q * s.y + r * t.y; float m = max(dot(T, T), dot(B, B));
    if (m > 0.) { vec3 g = texture(uBump, vU).xyz * 2. - 1.; g.xy *= uDeep; float k = inversesqrt(m); n = normalize(T * k * g.x + B * k * g.y + n * g.z); } }
#endif
  vec3 base = vC.rgb; float glow = vE.z, rough = vE.x, metal = vE.y, alpha = vE.w;
#ifdef BASE
  vec4 pic = texture(uBase, vU); base *= pic.rgb;
#endif
  // the six pictures, in the plan's own directions: x across, y into the building, z up
  vec3 p = vec3(vP.x, -vP.z, vP.y), m = vec3(n.x, -n.z, n.y), f = clamp((p - uLo) / uSize, 0., 1.), w = m * m;
  vec3 light = vec3(0.);                // a flat wall reads one picture, not three
  if (w.z > .004) light += w.z * (m.z > 0. ? lit(0, f.xy) : lit(1, vec2(f.x, 1. - f.y)));
  if (w.x > .004) light += w.x * (m.x > 0. ? lit(2, f.yz) : lit(3, vec2(1. - f.y, f.z)));
  if (w.y > .004) light += w.y * (m.y > 0. ? lit(4, vec2(1. - f.x, f.z)) : lit(5, f.xz));
  vec3 lamp = mix(vec3(1.), vec3(.93, .80, .62), uDusk * (1. - uEve));      // until the pictures of the evening light have arrived
  if (glow > 0. && p.z > uSize.z - .35) glow *= mix(1., uDim, uDusk);
  float shade = mix(vC.a, 1., uFixed); light *= shade * lamp;
  // what it mirrors: the ray is followed to the wall of the room
  vec3 r = reflect(-eye, n), rp = vec3(r.x, -r.z, r.y), far = (mix(uLo, uLo + uSize, step(0., rp)) - p) / (rp + 1e-5 * sign(rp + 1e-9)); float t = clamp(min(min(far.x, far.y), far.z), 0., 30.);
  vec3 hit = p + rp * t - uEye, d = normalize(mix(vec3(hit.x, hit.z, -hit.y), r, smoothstep(.5, 1., rough) * .6));
  float nv = clamp(dot(n, eye), 0., 1.), level = rough < .1 ? rough * 5. : rough < .3 ? .5 + (rough - .1) * 5. : 1.5 + (rough - .3) * 4.2;
  vec3 mirror = seen(d, level) * mix(1., shade, .85) * lamp;
  vec4 q = rough * vec4(-1., -.0275, -.572, .022) + vec4(1., .0425, 1.04, -.04); float a4 = min(q.x * q.x, exp2(-9.28 * nv)) * q.x + q.y; vec2 ab = vec2(-1.04, 1.04) * a4 + q.zw;
  vec3 f0 = mix(vec3(.04), base, metal), shine = f0 * ab.x + ab.y;
  vec3 c = base * (1. - metal) * light + mirror * shine + (glow > 0. ? vC.rgb * glow : vec3(0.));
#ifdef BASE
  if (glow > 0.) c = base * (light + glow);      // a lit picture: a sign, or the glowing back of a niche
#else
  if (glow > 0.) c = vC.rgb * glow;
#endif
#ifdef GLASS
  float s = clamp(max(shine.x, max(shine.y, shine.z)), 0., 1.); float A = alpha + (1. - alpha) * s; c = (base * light * alpha + mirror * shine) / max(A, .001); alpha = A;
#else
  alpha = 1.;
#endif
  gl_FragColor = vec4(c, alpha);
  #include <tonemapping_fragment>
  #include <colorspace_fragment>
}`;

/** One material for each look in each room. `L` is the look, `z` the room, `F` the floor's shared pictures. */
export function roomMaterial(L, z, F, fixed) {
  const d = {}; if (L.map || L.nor) d.TEX = 1; if (L.map) d.BASE = 1; if (L.nor) d.BUMP = 1; if (L.two) d.TWO = 1; if (L.blend) d.GLASS = 1;
  const m = new THREE.ShaderMaterial({ vertexShader: vertex, fragmentShader: fragment, defines: d, glslVersion: null, side: L.two ? THREE.DoubleSide : THREE.FrontSide, transparent: !!L.blend, depthWrite: !L.blend, polygonOffset: !!L.map, polygonOffsetFactor: 0, polygonOffsetUnits: -3,
    uniforms: { uAt: { value: new THREE.Matrix4() }, uLight: { value: fixed ? F.full : F.bare }, uRound: { value: F.round }, uLightE: fixed ? F.eve.full : F.eve.bare, uRoundE: F.eve.round, uEve: F.eve.on, uDim: { value: 1 }, uMap: { value: new THREE.Vector2(F.info.light.w, F.info.light.h) }, uRoundSize: { value: new THREE.Vector2(F.info.round.w, F.info.round.h) },
      uFixed: { value: fixed ? 1 : 0 }, uDusk: DUSK, uLo: { value: new THREE.Vector3() }, uSize: { value: new THREE.Vector3() }, uEye: { value: new THREE.Vector3() }, uTile: { value: new THREE.Vector4() }, uRect: { value: [0, 1, 2, 3, 4, 5].map(() => new THREE.Vector4()) },
      uBase: { value: L.map ? F.pic(L.map) : null }, uBump: { value: L.nor ? F.pic(L.nor) : null }, uDeep: { value: L.ns } } });
  setZone(m, z, F.info); return m;
}
export function setZone(m, z, info) {
  const Z = info.zones[z], u = m.uniforms, R = info.round; u.uLo.value.set(Z.x0, Z.y0, 0); u.uSize.value.set(Z.x1 - Z.x0, Z.y1 - Z.y0, Z.h); u.uEye.value.set(...Z.eye); u.uDim.value = Z.dim ?? 1; u.uTile.value.set((z % R.cols) * R.tw, Math.floor(z / R.cols) * R.th, 0, 0);
  for (const [zone, face, x, y, w, h] of info.light.rects) if (zone === z) u.uRect.value[face].set(x, y, w, h);
}

// What smooth glass and metal show of the sky and the land. Every pane sits a hair off straight, so each one shows another piece of sky.
const SKY = `
vec3 openSky(vec3 n, vec3 v, vec3 c, float rough, float metal, vec3 at) {
  float gloss = 1. - smoothstep(.12, .60, rough); if (gloss <= 0.) return vec3(0.);
  vec3 r = reflect(-v, n), w = (vec4(r, 0.) * viewMatrix).xyz; vec2 pane = floor(vec2((at.x + at.z) / .95, at.y / 1.6)); float k = fract(sin(dot(pane, vec2(12.99, 78.23))) * 43758.5);
  w = normalize(w + metal * (1. - step(.10, rough)) * vec3(.05, .10, .05) * (k - .5)); float h = w.y, cloud = smoothstep(.15, .9, .5 + .32 * sin(w.x * 7. + h * 9. + 1.3) + .28 * sin(w.x * 15. - h * 23. + w.z * 6.));
  vec3 s = mix(vec3(.90, .82, .70), vec3(.26, .46, .74), smoothstep(-.02, .6, h)); s = mix(s, vec3(.98), cloud * .55 * smoothstep(.02, .25, h)); s = mix(vec3(.42, .35, .27), s, smoothstep(-.06, .03, h));
  vec3 e = mix(vec3(.42, .22, .14), vec3(.035, .06, .15), smoothstep(-.02, .45, h)); e = mix(e, vec3(.30, .16, .15), cloud * .35 * smoothstep(.02, .25, h)); s = mix(s, mix(vec3(.05, .045, .05), e, smoothstep(-.06, .03, h)), uDusk);
  float f = pow(1. - max(dot(n, v), 0.), 5.); return s * mix(vec3(.022), mix(c, vec3(1.), .25), metal) * gloss * (1. + 1.6 * f) + s * f * .32 * gloss;
}`;

// Evening. Behind every window somebody is in or out, lamps make pools of light on the ground, and small lights shine up the walls of the restaurant.
const EVENING = `
varying vec2 vWin; uniform float uDusk; uniform sampler2D uPool; uniform vec4 uPoolAt;
vec3 evening(vec3 n, vec3 c, vec3 own, float rough, float metal, vec3 at) {
  vec3 w = (vec4(n, 0.) * viewMatrix).xyz, o = vec3(0.); bool glass = metal > .5 && rough < .1;
  if (vWin.x > 0.) {
#ifdef UPLIT
    if (!glass) o += vec3(1., .70, .42) * (w.z > .5 ? 1.15 : .45);       // the letters of the name, lit from inside
#else
    if (!glass) o += own * vec3(1., .72, .42) * .85;       // the goods in a shop
#endif
    else { float f = fract((at.y - 5.) / 3.2), a = at.x + at.z; o += mix(vec3(1., .44, .11), vec3(1., .66, .30), vWin.y) * vWin.x * (.35 + .65 * f) * (.90 + .10 * sin(a * 34.)) * .95; }
  } else if (vWin.x < 0.) {                                          // a glass front without separate windows: every few metres is an office of its own
    vec2 q = vec2((abs(w.x) > .5 ? at.z : at.x) / 3., at.y / 3.75), i = floor(q); float k = fract(sin(dot(i, vec2(41.3, 17.7)) + floor(vWin.y * 90. + .5)) * 43758.5); o += mix(vec3(1., .62, .30), vec3(.90, .84, .72), fract(k * 13.)) * step(.62, k) * (.20 + .35 * fract(q.y)) * step(.06, abs(fract(q.x) - .5) * -1. + .5);
  }
  if (!glass) {
    vec2 q = (at.xz - uPoolAt.xy) / uPoolAt.zw; vec3 p = texture2D(uPool, q).rgb; o += c * p * p * 3.2 * (1. - smoothstep(1.5, 8., at.y)) * (.55 + .45 * max(w.y, 0.));
#ifdef UPLIT
    { float h = at.y - .9, k = 0.;       // small lamps at the foot of the two front corners and along the side walls
      if (at.z > -1.2 && at.z < 3.) k = exp(-pow((abs(at.x) - 8.5) / (.30 + .07 * h), 2.));
      else if (abs(at.x) > 8.5 && abs(w.x) > .7) { float d = (fract(at.z / 3.1) - .5) * 3.1; k = exp(-pow(d / (.26 + .08 * h), 2.)); }
      if (at.z > 0. && at.z < 6.6 && abs(at.x) < 9.2 && at.y > .7 && at.y < 5.1) o += c * vec3(1., .72, .44) * (.10 + .22 * max(-w.y, 0.) + .10 * max(-w.z, 0.));      // the small lamps under the canopy
      o += c * vec3(1., .66, .34) * k * (1.15 / (1. + .22 * h)) * step(0., h) * (1. - smoothstep(7., 10., h)); }
#endif
  }
  return o * uDusk;
}`;

/** Things under the open sky: three.js's own sun and shadow, with the surface read from each corner. */
export function openAirMaterial(L, pic, lamps) {
  const m = new THREE.MeshStandardMaterial({ vertexColors: true, map: L.map ? pic(L.map) : null, normalMap: L.nor ? pic(L.nor) : null, transparent: !!L.blend, depthWrite: !L.blend, side: L.two ? THREE.DoubleSide : THREE.FrontSide }); if (L.nor) m.normalScale.setScalar(L.ns);
  if (lamps) m.defines.UPLIT = 1;
  m.onBeforeCompile = s => {
    Object.assign(s.uniforms, { uDusk: DUSK, uPool: POOL, uPoolAt: POOL_AT });
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 ext; attribute float win; varying vec4 vExt; varying vec3 vAt; varying vec2 vWin;').replace('#include <color_vertex>', 'vColor = color * color; vExt = ext;')
      .replace('#include <project_vertex>', '#include <project_vertex>\nvec4 at = vec4(transformed, 1.);\n#ifdef USE_INSTANCING\nat = instanceMatrix * at;\n#endif\nvAt = (modelMatrix * at).xyz; vWin = vec2(0.);\n#ifdef USE_INSTANCING\nif (win < -.5) vWin = vec2(-1., fract(instanceMatrix[3].x * .37)); if (win > .5) { float k = fract(sin(dot(vec4(floor(instanceMatrix[3].xyz * 4. + .5), win), vec4(12.989, 78.233, 37.719, 4.137))) * 43758.5453); vWin = vec2(win > 254.5 ? 1. : win > 253.5 ? .30 + .30 * k : step(.42, k) * (.45 + .55 * fract(k * 17.)), fract(k * 31.)); }\n#endif');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec4 vExt; varying vec3 vAt;' + EVENING + SKY).replace('#include <roughnessmap_fragment>', 'float roughnessFactor = max(vExt.x, .05);').replace('#include <metalnessmap_fragment>', 'float metalnessFactor = vExt.y; diffuseColor.a = vExt.w;')
      .replace('#include <emissivemap_fragment>', 'if (vExt.z > 0.) {\n#ifdef USE_MAP\ntotalEmissiveRadiance += diffuseColor.rgb * vExt.z * vExt.z * 16.;\n#else\ntotalEmissiveRadiance += vColor * vExt.z * vExt.z * 16. * (1. + .6 * uDusk); diffuseColor.rgb = vec3(0.);\n#endif\n}')
      .replace('#include <opaque_fragment>', 'outgoingLight += openSky(normal, normalize(vViewPosition), vColor, vExt.x, vExt.y, vAt); if (uDusk > 0. && vExt.y > .5 && vExt.x < .1) outgoingLight *= 1. - .62 * uDusk; if (uDusk > 0.) outgoingLight += evening(normal, diffuseColor.rgb, vColor, vExt.x, vExt.y, vAt);\n#include <opaque_fragment>');
  };
  return m;
}

/** Which corners glow in the evening: 1 to 253 is a window with its own number, 255 always lit, and below 0 a whole front of glass. */
export function windowsOf(key, q) {
  const shop = key === 'shop-row', name = key === 'front-letters'; if (!(shop || name || /^office-block$|^flats-block$|^arched-house$|^flat-house|^house-terrace$|^corner-flats$|^mosque$/.test(key))) return null;
  const { n, pos, ext, x } = q, o = new Float32Array(n), glass = i => ext[4 * i + 1] > 128 && ext[4 * i] < 26; let any = false; if (key === 'office-block') { for (let i = 0; i < n; i++) if (glass(i)) { o[i] = -1; any = true; } return any ? o : null; }
  if (name) { for (let i = 0; i < n; i++) { o[i] = 255; any = true; } return any ? o : null; }
  if (shop) for (let i = 0; i < n; i++) if (pos[3 * i + 1] < 3 && pos[3 * i + 2] < -.16 && pos[3 * i + 2] > -2 && !glass(i) && Math.abs(pos[3 * i]) < 7.1) { o[i] = 255; any = true; }
  // panes that touch or nearly touch belong to one window
  const up = Int32Array.from({ length: n }, (_, i) => i), top = i => { while (up[i] !== i) i = up[i] = up[up[i]]; return i; }, at = new Map();
  for (let i = 0; i < n; i++) if (glass(i)) { const k = [0, 1, 2].map(a => Math.round(pos[3 * i + a] * 200)).join(); if (at.has(k)) up[top(i)] = top(at.get(k)); else at.set(k, i); }
  for (let t = 0; t < x.length; t += 3) if (glass(x[t])) { up[top(x[t + 1])] = top(x[t]); up[top(x[t + 2])] = top(x[t]); }
  const box = new Map(); for (let i = 0; i < n; i++) if (glass(i)) { const r = top(i), b = box.get(r) || box.set(r, [1e9, 1e9, 1e9, -1e9, -1e9, -1e9]).get(r); for (let a = 0; a < 3; a++) { b[a] = Math.min(b[a], pos[3 * i + a]); b[a + 3] = Math.max(b[a + 3], pos[3 * i + a]); } }
  const all = [...box].map(([r, b]) => ({ r, b, g: 0 })); let g = 0; for (const a of all) { if (a.g) continue; a.g = ++g; const todo = [a]; while (todo.length) { const c = todo.pop(); for (const d of all) if (!d.g && [0, 1, 2].every(k => c.b[k] - .2 < d.b[k + 3] && d.b[k] - .2 < c.b[k + 3])) { d.g = g; todo.push(d); } } }
  const of = new Map(all.map(a => [a.r, (a.g - 1) % 253 + 1])); for (let i = 0; i < n; i++) if (glass(i)) { o[i] = of.get(top(i)); any = true; } return any ? o : null;
}

/** The map of the lamp light on the ground. `lamps` are [x, z, reach, strength, colour], and `along` are lit fronts: [x from, x to, z, way it shines, reach, strength]. */
export function lampLight(lamps, along) {
  const nx = 336, nz = 248, { x: x0, y: z0, z: w, w: d } = POOL_AT.value, sum = new Float32Array(nx * nz * 3), o = new Uint8Array(nx * nz * 4), cell = (v, from, size, n) => Math.min(n - 1, Math.max(0, Math.floor((v - from) / size * n)));
  const near = (xa, xb, za, zb, put) => { for (let b = cell(za, z0, d, nz); b <= cell(zb, z0, d, nz); b++) for (let a = cell(xa, x0, w, nx); a <= cell(xb, x0, w, nx); a++) put((b * nx + a) * 3, x0 + (a + .5) / nx * w, z0 + (b + .5) / nz * d); };
  for (const [X, Z, r, s, k] of lamps) near(X - 4 * r, X + 4 * r, Z - 4 * r, Z + 4 * r, (i, x, z) => { const q = ((x - X) ** 2 + (z - Z) ** 2) / (r * r); if (q < 16) { const v = s * (1 / (1 + q) ** 2 - .00346); for (let j = 0; j < 3; j++) sum[i + j] += v * k[j]; } });
  for (const [a0, a1, Z, way, r, s] of along) near(a0 - 3 * r, a1 + 3 * r, Z - 6 * r, Z + 6 * r, (i, x, z) => { const out = (z - Z) * way, side = Math.max(a0 - x, 0, x - a1); if (out < -2.4) return; const v = s * Math.exp(-Math.max(0, out) / r) * Math.exp(-side * side / (r * r)); sum[i] += v; sum[i + 1] += v * .74; sum[i + 2] += v * .44; });
  for (let i = 0; i < nx * nz; i++) { for (let j = 0; j < 3; j++) o[4 * i + j] = Math.round(255 * Math.min(1, Math.sqrt(sum[3 * i + j] / 3.2))); o[4 * i + 3] = 255; }
  const t = new THREE.DataTexture(o, nx, nz); t.minFilter = t.magFilter = THREE.LinearFilter; t.needsUpdate = true; POOL.value = t;
}
