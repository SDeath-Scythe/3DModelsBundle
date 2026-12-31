// How the rooms are lit. The light was worked out beforehand, on the floor, ceiling and four walls of every room;
// everything that stands in a room takes its light from those six pictures, by the way each surface faces.
import * as THREE from './lib/three.module.min.js';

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
uniform vec4 uRect[6]; uniform vec2 uMap; uniform sampler2D uLight, uRound; uniform vec4 uTile; uniform vec2 uRoundSize; uniform float uFixed;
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
  vec4 r = uRect[i]; vec2 p = r.xy + clamp(at * r.zw, vec2(.5), r.zw - .5); vec3 v = textureLod(uLight, vec2(p.x, uMap.y - p.y) / uMap, 0.).rgb; return v * v * 4.;
}
vec3 seen(vec3 d, float level) {        // the room as a mirror sees it, from sharp (0) to very blurred (4)
  vec2 at = vec2(atan(d.x, -d.z) / (2. * PI) + .5, acos(clamp(d.y, -1., 1.)) / PI); float l = clamp(level, 0., 4.), a = floor(l), b = min(a + 1., 4.);
  vec3 o = vec3(0.);
  for (int k = 0; k < 2; k++) {
    float n = k == 0 ? a : b, w = k == 0 ? 1. - (l - a) : l - a; if (w < .03) continue; vec2 s = n < .5 ? vec2(512., 256.) : n < 1.5 ? vec2(256., 128.) : n < 2.5 ? vec2(128., 64.) : vec2(64., 32.);
    vec2 c = n < .5 ? vec2(0.) : vec2(n < 1.5 ? 0. : n < 2.5 ? 260. : 392., n > 3.5 ? 292. : 258.);
    vec3 v = textureLod(uRound, (uTile.xy + c + vec2(2., 1.) + at * s) / uRoundSize, 0.).rgb; o += v * v * 8. * w;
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
  vec4 pic = texture(uBase, vU); if (glow <= 0.) base *= pic.rgb;
#endif
  // the six pictures, in the plan's own directions: x across, y into the building, z up
  vec3 p = vec3(vP.x, -vP.z, vP.y), m = vec3(n.x, -n.z, n.y), f = clamp((p - uLo) / uSize, 0., 1.), w = m * m;
  vec3 light = vec3(0.);                // a flat wall reads one picture, not three
  if (w.z > .004) light += w.z * (m.z > 0. ? lit(0, f.xy) : lit(1, vec2(f.x, 1. - f.y)));
  if (w.x > .004) light += w.x * (m.x > 0. ? lit(2, f.yz) : lit(3, vec2(1. - f.y, f.z)));
  if (w.y > .004) light += w.y * (m.y > 0. ? lit(4, vec2(1. - f.x, f.z)) : lit(5, f.xz));
  float shade = mix(vC.a, 1., uFixed); light *= shade;
  // what it mirrors: the ray is followed to the wall of the room
  vec3 r = reflect(-eye, n), rp = vec3(r.x, -r.z, r.y), far = (mix(uLo, uLo + uSize, step(0., rp)) - p) / (rp + 1e-5 * sign(rp + 1e-9)); float t = clamp(min(min(far.x, far.y), far.z), 0., 30.);
  vec3 hit = p + rp * t - uEye, d = normalize(mix(vec3(hit.x, hit.z, -hit.y), r, smoothstep(.5, 1., rough) * .6));
  float nv = clamp(dot(n, eye), 0., 1.), level = rough < .1 ? rough * 5. : rough < .3 ? .5 + (rough - .1) * 5. : 1.5 + (rough - .3) * 4.2;
  vec3 mirror = seen(d, level) * mix(1., shade, .85);
  vec4 q = rough * vec4(-1., -.0275, -.572, .022) + vec4(1., .0425, 1.04, -.04); float a4 = min(q.x * q.x, exp2(-9.28 * nv)) * q.x + q.y; vec2 ab = vec2(-1.04, 1.04) * a4 + q.zw;
  vec3 f0 = mix(vec3(.04), base, metal), shine = f0 * ab.x + ab.y;
  vec3 c = base * (1. - metal) * light + mirror * shine + (glow > 0. ? vC.rgb * glow : vec3(0.));
  if (glow > 0.) c = vC.rgb * glow;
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
  const m = new THREE.ShaderMaterial({ vertexShader: vertex, fragmentShader: fragment, defines: d, glslVersion: null, side: L.two ? THREE.DoubleSide : THREE.FrontSide, transparent: !!L.blend, depthWrite: !L.blend,
    uniforms: { uAt: { value: new THREE.Matrix4() }, uLight: { value: fixed ? F.full : F.bare }, uRound: { value: F.round }, uMap: { value: new THREE.Vector2(F.info.light.w, F.info.light.h) }, uRoundSize: { value: new THREE.Vector2(F.info.round.w, F.info.round.h) },
      uFixed: { value: fixed ? 1 : 0 }, uLo: { value: new THREE.Vector3() }, uSize: { value: new THREE.Vector3() }, uEye: { value: new THREE.Vector3() }, uTile: { value: new THREE.Vector4() }, uRect: { value: [0, 1, 2, 3, 4, 5].map(() => new THREE.Vector4()) },
      uBase: { value: L.map ? F.pic(L.map) : null }, uBump: { value: L.nor ? F.pic(L.nor) : null }, uDeep: { value: L.ns } } });
  setZone(m, z, F.info); return m;
}
export function setZone(m, z, info) {
  const Z = info.zones[z], u = m.uniforms, R = info.round; u.uLo.value.set(Z.x0, Z.y0, 0); u.uSize.value.set(Z.x1 - Z.x0, Z.y1 - Z.y0, Z.h); u.uEye.value.set(...Z.eye); u.uTile.value.set((z % R.cols) * R.tw, Math.floor(z / R.cols) * R.th, 0, 0);
  for (const [zone, face, x, y, w, h] of info.light.rects) if (zone === z) u.uRect.value[face].set(x, y, w, h);
}

// What smooth glass and metal show of the sky and the land. Every pane sits a hair off straight, so each one shows another piece of sky.
const SKY = `
vec3 openSky(vec3 n, vec3 v, vec3 c, float rough, float metal, vec3 at) {
  float gloss = 1. - smoothstep(.12, .60, rough); if (gloss <= 0.) return vec3(0.);
  vec3 r = reflect(-v, n), w = (vec4(r, 0.) * viewMatrix).xyz; vec2 pane = floor(vec2((at.x + at.z) / .95, at.y / 1.6)); float k = fract(sin(dot(pane, vec2(12.99, 78.23))) * 43758.5);
  w = normalize(w + metal * (1. - step(.10, rough)) * vec3(.05, .10, .05) * (k - .5)); float h = w.y, cloud = smoothstep(.15, .9, .5 + .32 * sin(w.x * 7. + h * 9. + 1.3) + .28 * sin(w.x * 15. - h * 23. + w.z * 6.));
  vec3 s = mix(vec3(.90, .82, .70), vec3(.26, .46, .74), smoothstep(-.02, .6, h)); s = mix(s, vec3(.98), cloud * .55 * smoothstep(.02, .25, h)); s = mix(vec3(.42, .35, .27), s, smoothstep(-.06, .03, h));
  float f = pow(1. - max(dot(n, v), 0.), 5.); return s * mix(vec3(.022), mix(c, vec3(1.), .25), metal) * gloss * (1. + 1.6 * f) + s * f * .32 * gloss;
}`;

/** Things under the open sky: three.js's own sun and shadow, with the surface read from each corner. */
export function openAirMaterial(L, pic) {
  const m = new THREE.MeshStandardMaterial({ vertexColors: true, map: L.map ? pic(L.map) : null, normalMap: L.nor ? pic(L.nor) : null, transparent: !!L.blend, depthWrite: !L.blend, side: L.two ? THREE.DoubleSide : THREE.FrontSide }); if (L.nor) m.normalScale.setScalar(L.ns);
  m.onBeforeCompile = s => {
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nattribute vec4 ext; varying vec4 vExt; varying vec3 vAt;').replace('#include <color_vertex>', 'vColor = color * color; vExt = ext;')
      .replace('#include <project_vertex>', '#include <project_vertex>\nvec4 at = vec4(transformed, 1.);\n#ifdef USE_INSTANCING\nat = instanceMatrix * at;\n#endif\nvAt = (modelMatrix * at).xyz;');
    s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec4 vExt; varying vec3 vAt;' + SKY).replace('#include <roughnessmap_fragment>', 'float roughnessFactor = max(vExt.x, .05);').replace('#include <metalnessmap_fragment>', 'float metalnessFactor = vExt.y; diffuseColor.a = vExt.w;')
      .replace('#include <emissivemap_fragment>', 'if (vExt.z > 0.) { totalEmissiveRadiance += vColor * vExt.z * vExt.z * 16.; diffuseColor.rgb = vec3(0.); }')
      .replace('#include <opaque_fragment>', 'outgoingLight += openSky(normal, normalize(vViewPosition), vColor, vExt.x, vExt.y, vAt);\n#include <opaque_fragment>');
  };
  return m;
}
