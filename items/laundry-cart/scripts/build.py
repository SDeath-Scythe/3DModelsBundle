"""Laundry cart: a canvas bag on a steel frame with four wheels, full of sheets."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
from mathutils import noise
a = args()
root = start("laundry-cart")
canvas = mat("fabric_canvas", "#d9d3c4", .92, normal="linen_n.jpg", nstr=.35); sheet = mat("fabric_sheet", "#f4f2ec", .95, normal="linen_n.jpg", nstr=.25, sheen=.3)
steel = mat("metal_silver", "#cfcfce", .24, metal=1); rubber = mat("rubber_grey", "#5c5f61", .8); grey = mat("plastic_grey", "#c6c8c8", .5)
W, D, H = .840, .560, .860; r = .0125
def caster(n, x, y, r=.050):
    cyl(f"caster_{n}_stem", .0070, .030, (x, y, 2 * r + .014), root, steel, 16)
    box(f"caster_{n}_top", (.044, .044, .006), (x, y, 2 * r + .016), root, steel, bevel=.001)
    for s in (-1, 1): prism(f"caster_{n}_fork_{'left' if s < 0 else 'right'}", [(-.018, 2 * r + .0132), (.020, 2 * r + .0132), (.034, r + .008), (.030, r - .010), (.018, r - .010)], s * .0150 - .0012, s * .0150 + .0012, root, steel, plane="yz", loc=(x, y, 0))
    cyl(f"caster_{n}_tyre", r, .022, (x - .011, y + .024, r), root, rubber, 36, bev=.004, axis="x"); cyl(f"caster_{n}_hub", r * .56, .0236, (x - .0118, y + .024, r), root, grey, 24, bev=.001, axis="x"); cyl(f"caster_{n}_axle", .0045, .040, (x - .020, y + .024, r), root, steel, 12, axis="x")

def rect(z, w, d, c, n=8): return [Vector((x, y, z)) for x, y in rounded_rect(w, d, c, n)]
tube("frame_top", rect(H - r, W - 2 * r, D - 2 * r, .060), r, root, steel, 18, closed=True); tube("frame_low", rect(.150, W - 2 * r, D - 2 * r, .060), r, root, steel, 18, closed=True)
PX, PY = W / 2 - r, D / 2 - r
for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
    q = .060 * (1 - 1 / math.sqrt(2)); cyl(f"post_{i+1}", .0110, H - .162 - r * 2 + .024, (sx * (PX - q), sy * (PY - q), .150), root, steel, 18); caster(i + 1, sx * (PX - .040), sy * (PY - .012) - (.0 if sy < 0 else .0))
for i, x in enumerate((-.24, 0, .24)): cyl(f"floor_bar_{i+1}", .0080, D - 4 * r + .010, (x, -(D - 4 * r) / 2 - .005, .150), root, steel, 14, axis="y")
# bag: hangs inside the frame, its hem is folded over the top tube
def bag(z, g, sag=0):
    out = []
    P = rounded_rect(W - 2 * g, D - 2 * g, max(.075 - g * .5, .02), 8); n = len(P)
    full = []
    for i in range(n):                                       # more points on the straight sides
        p, q = Vector(P[i]), Vector(P[(i + 1) % n]); m = max(1, round((q - p).length / .035)); full += [p.lerp(q, k / m) for k in range(m)]
    for p in full:
        d = Vector((p.x / W, p.y / D)); f = sag * (1 - min(1, (abs(abs(p.x) - W / 2 + g) + abs(abs(p.y) - D / 2 + g)) and max(0, 1 - 9 * min(W / 2 - g - abs(p.x) + D / 2 - g - abs(p.y), .111))))
        wv = .0022 * math.sin(p.x * 60 + z * 14) * math.sin(p.y * 55 + 1) + .0030 * math.sin((p.x + p.y) * 34 + z * 9)
        u = p.normalized(); o = u * (f + wv * (1 if sag else 0)); out.append(Vector((p.x + o.x, p.y + o.y, z)))
    return out
rings = [bag(.172, .075), bag(.166, .055), bag(.170, .045), bag(.190, .036, .001)]
rings += [bag(.190 + (H - .075 - .190) * t, .036 - .006 * t, .012 * math.sin(math.pi * min(1, t * 1.15)) + .001) for t in (.12, .25, .4, .55, .7, .85, 1)]
rings += [bag(H - .030, .0270), bag(H - .012, .0262)]
rings += [bag(H - r + (r + .0022) * math.sin(q), r - (r + .0022) * math.cos(q) * -1) for q in (math.radians(b) for b in (30, 60, 90, 120, 150))]
rings += [bag(H - r, -.0030), bag(H - .050, -.0036), bag(H - .092, -.0030)]
rings += [bag(H - .092, -.0008), bag(H - .050, -.0012), bag(H - r, -.0008)]
rings += [bag(H - r + (r + .0003) * math.sin(q), r + (r + .0003) * math.cos(q)) for q in (math.radians(b) for b in (150, 120, 90, 60, 30))]
rings += [bag(H - .014, .0290), bag(H - .032, .0296)]
rings += [bag(.190 + (H - .075 - .190) * t, .0385 - .006 * t, .012 * math.sin(math.pi * min(1, t * 1.15)) + .001) for t in (1, .85, .7, .55, .4, .25, .12)]
rings += [bag(.193, .0385), bag(.1750, .047), bag(.1700, .056), bag(.1750, .075)]
n = min(len(q) for q in rings); full = []
def same(q, n):                                              # every ring gets the same number of points
    L = [0]
    for i in range(len(q)): L.append(L[-1] + (q[(i + 1) % len(q)] - q[i]).length)
    out = []; j = 0
    for k in range(n):
        s = L[-1] * k / n
        while L[j + 1] < s: j += 1
        out.append(q[j].lerp(q[(j + 1) % len(q)], (s - L[j]) / max(1e-9, L[j + 1] - L[j])))
    return out
loft("bag", [same(q, 120) for q in rings], root, canvas, smooth=60, uv=.12)
# sheets: a heap with soft ridges
bm = bmesh.new(); G = {}; nx, ny = 130, 90; w, d = W - .066, D - .072
for i in range(nx + 1):
    for j in range(ny + 1):
        u, v = 2 * i / nx - 1, 2 * j / ny - 1; x, y = u * w / 2 * (1 - .046 * (u * v) ** 8), v * d / 2 * (1 - .072 * (u * v) ** 8)
        p = Vector((x * 3.2, y * 3.2, .7)); q = p + noise.noise_vector(p * .9) * .9
        rid = 1 - math.sqrt(noise.noise(q * 1.5) ** 2 + .012) * 2; fine = 1 - math.sqrt(noise.noise(q * 3.6 + Vector((4, 1, 0))) ** 2 + .012) * 2
        e = (1 - u ** 12) * (1 - v ** 12)
        G[i, j] = bm.verts.new((x, y, .640 + .150 * e * (1 - .35 * (u * u + v * v)) + e * (.075 * rid + .026 * fine) - (1 - e) * .015))
for i in range(nx):
    for j in range(ny): bm.faces.new([G[i, j], G[i + 1, j], G[i + 1, j + 1], G[i, j + 1]])
rim = [G[i, 0] for i in range(nx)] + [G[nx, j] for j in range(ny)] + [G[i, ny] for i in range(nx, 0, -1)] + [G[0, j] for j in range(ny, 0, -1)]
low = [bm.verts.new((v.co.x * .97, v.co.y * .97, .500)) for v in rim]
for i in range(len(rim)): k = (i + 1) % len(rim); bm.faces.new([rim[k], rim[i], low[i], low[k]])
bm.faces.new(low); from_bm("sheets", bm, root, sheet, smooth=80, uv=.4)
both_sides("bag")
finish(a, {
    "02_closeup_sheets": dict(direction=(-.3, -1, .9), box=((-.36, -.24, .72), (.20, .20, .92)), lens=65),
    "03_closeup_wheel": dict(direction=(-.7, -1, .30), box=((-.44, -.30, 0), (-.24, -.16, .24)), lens=70),
}, hero=(-.60, -1, .55))
