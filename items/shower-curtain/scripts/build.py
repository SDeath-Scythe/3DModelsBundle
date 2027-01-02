"""A shower curtain on a rail that goes round a corner, 1.20 x 1.20 m, hung from rings. It lets a wheelchair through where a glass screen would not. The corner of the room is at x = 0, y = 0; it runs to x - and y -."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from ramp import *

a = args()
root = start("shower-curtain")
from cloth import *
m = steel(); cl = mat("curtain_white", "#eef0ee", .7, normal="linen_n.jpg", nstr=.4, sheen=.3); S, H, r = 1.20, 2.02, .22
handrail("rail", [(-S, -.006, H), (-S, -S, H), (-.006, -S, H)], root, m, .0125) if False else None
path = bend([(-S, -.008, H), (-S, -S, H), (-.008, -S, H)], r); bm = bmesh.new(); bm_tube(bm, path, .0125, 16); from_bm("rail", bm, root, m, smooth=60)
for i, (x, y, ax) in enumerate(((-S, 0, "y"), (0, -S, "x")), 1):
    rod(f"wall_plate_{i}", .0300, .008, (x, -.004, H) if ax == "y" else (-.004, y, H), root, m, 32, .002, axis=ax)
# the curtain is drawn to the wall at the back: thick folds over the first 0.50 m of the rail
pts = []; K = 150
for k in range(K + 1): u = k / K; y = -.05 - .50 * u; pts.append((u, y))
Z = 26; bm = bmesh.new(); lay = bm.loops.layers.uv.new("UVMap"); V = []
for j in range(Z + 1):
    t = j / Z; z = .045 + (H - .075) * t; row = []
    for u, y in pts:
        am = .050 * (1 - .45 * t) * (.8 + .2 * math.sin(u * 9)); row.append(bm.verts.new((-S + am * math.sin(u * 2 * math.pi * 10 + .5 * math.sin(t * 3)), y * (1 + .02 * (1 - t) * math.sin(u * 40)), z)))
    V.append(row)
for j in range(Z):
    for k in range(K):
        f = bm.faces.new((V[j][k], V[j][k + 1], V[j + 1][k + 1], V[j + 1][k]))
        for l, (jj, kk) in zip(f.loops, ((j, k), (j, k + 1), (j + 1, k + 1), (j + 1, k))): l[lay].uv = (kk * .012 / .25, jj * .075 / .25)
o = from_bm("curtain", bm, root, cl, keep_uv=True, smooth=80); md = o.modifiers.new("thick", "SOLIDIFY"); md.thickness = .0022; apply_mods(o)
for i in range(10):
    y = -.05 - .50 * (i + .5) / 10; bm = bmesh.new(); bm_tube(bm, [(-S + .024 * math.cos(t), y, H - .010 + .024 * math.sin(t)) for t in (2 * math.pi * k / 20 for k in range(20))], .0022, 6, closed=True); from_bm(f"ring_{i+1}", bm, root, m, smooth=60)
finish(a, {"02_rings": dict(direction=(-1, -.8, -.1), box=((-1.25, -.6, 1.75), (-1.1, 0, 2.05)), lens=65)}, hero=(-1, -.9, .2))
