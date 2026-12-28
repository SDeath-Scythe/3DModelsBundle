"""Ribbed white ceramic planter with a gold band and a plant with striped leaves."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

import random
H, R = .44, .19

a = args()
root = start("planter")
china = mat("ceramic_white", "#f1efea", .22, coat=.4)
gold = mat("metal_gold", "#c7a05a", .25, metal=1)
soil = mat("soil", "#3a2b20", .95)
leafm = mat("leaf_green", "#3f6b35", .5, double=True)
stripe = mat("leaf_stripe", "#c9cf8e", .5, double=True)

# pot: 36 soft ribs, plain lip and foot
def ring(z, r, rib, n=36 * 6):
    return [Vector(((r + rib * (math.cos(36 * 2 * math.pi * i / n) - 1) * .5) * math.cos(2 * math.pi * i / n), (r + rib * (math.cos(36 * 2 * math.pi * i / n) - 1) * .5) * math.sin(2 * math.pi * i / n), z)) for i in range(n)]
prof = [(0, .118, 0), (.004, .122, 0), (.020, .124, 0), (.030, .127, .003), (.040, .131, .007)]
for i in range(9): prof.append((.06 + .30 * i / 8, .137 + .050 * math.sin(math.pi / 2 * i / 8), .008))
prof += [(.372, .1875, .004), (.382, .1880, 0)]
loft("pot", [ring(z, r, b) for z, r, b in prof] + [ring(.4120, .1880, 0), ring(.4125, .1905, 0), ring(H - .004, .1920, 0), ring(H, .1890, 0), ring(H, .1780, 0), ring(H - .004, .1745, 0), ring(H - .060, .172, 0), ring(H - .075, .150, 0), ring(H - .075, .02, 0)], root, china, uv=.4, smooth=50)
lathe("gold_band", [(.1882, .3835), (.1905, .3840), (.1912, .3865), (.1912, .4075), (.1905, .4100), (.1882, .4105), (.1882, .3835)], root, gold, 96)
rnd = random.Random(4)
G = [[Vector((r * math.cos(t), r * math.sin(t), H - .040 + .010 * noise.noise(Vector((r * 30 * math.cos(t), r * 30 * math.sin(t), 2))))) for t in [2 * math.pi * i / 40 for i in range(40)]] for r in (.1712, .13, .08, .03)]
loft("soil", [[Vector((p.x, p.y, H - .070)) for p in G[0]]] + G, root, soil, uv=.2, smooth=80)
# leaves: arching blades, a pale stripe on both edges
def leaf(k, t, L, lean, w, m_=9):
    bmg, bms = bmesh.new(), bmesh.new()
    base = Vector((.028 * math.cos(t * 1.7), .028 * math.sin(t * 1.7), H - .050))
    d = Vector((math.cos(t), math.sin(t), 0)); side = Vector((-d.y, d.x, 0))
    rows = []
    for i in range(m_ + 1):
        s = i / m_; an = math.radians(82 - lean * s ** 1.4)
        if i == 0: p = base.copy()
        else: p = rows[-1][0] + (d * math.cos(an) + Vector((0, 0, 1)) * math.sin(an)) * L / m_
        ww = w * (.35 + 1.3 * s) * (1 - s ** 3.2) if i < m_ else .0008
        up = (Vector((0, 0, 1)) * math.cos(an) - d * math.sin(an))
        rows.append((p, max(ww, .0008), up))
    def strip(bm, f0, f1):
        V = []
        for p, ww, up in rows:
            V.append([bm.verts.new(p + side * (ww * f) + up * (abs(f) * ww * .35)) for f in (f0, f1)])
        for q, r in zip(V, V[1:]): bm.faces.new((q[0], q[1], r[1], r[0]))
    strip(bmg, -.62, 0); strip(bmg, 0, .62)
    strip(bms, -1, -.62); strip(bms, .62, 1)
    return bmg, bms
A, B = bmesh.new(), bmesh.new()
def add(dst, src):
    me = bpy.data.meshes.new("t"); src.to_mesh(me); src.free(); dst.from_mesh(me); bpy.data.meshes.remove(me)
for k in range(30):
    g_, s_ = leaf(k, k * 2.399963, rnd.uniform(.34, .58), rnd.uniform(35, 120) if k > 9 else rnd.uniform(12, 40), rnd.uniform(.020, .030))
    add(A, g_); add(B, s_)
for bm, n_, m in ((A, "leaves", leafm), (B, "leaf_stripes", stripe)):
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=.00005)
    from_bm(n_, bm, root, m, uv=.2, smooth=80)

finish(a, {
    "02_closeup_band": dict(direction=(-.5, -1, .5), box=((-.2, -.2, .28), (.2, .1, .52)), lens=70),
    "03_leaves": dict(direction=(-.5, -1, .6), box=((-.35, -.3, .5), (.35, .3, .95)), lens=65),
}, hero=(-.5, -1, .3))
