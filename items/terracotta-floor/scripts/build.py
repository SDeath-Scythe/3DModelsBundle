"""Floor of small terracotta bricks laid in a herringbone, 0.90 x 0.90 m."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from moorish import *
a = args()
root = start("terracotta-floor")
import random
rnd = random.Random(4); W, L, G = .075, .150, .004                       # brick 7.5 x 15 cm; the pattern repeats every 30 cm
C = ["#b5643f", "#a95a39", "#c07049", "#94553a"]; M = [mat("mortar", "#b9a58c", .92)] + [mat(f"terracotta_{i+1}", c, .62, normal="paint_n.jpg", nstr=.5) for i, c in enumerate(C)]
bm = bmesh.new(); bm_box(bm, (.90, .90, .024), (0, 0, -.018), mi=0)
SAME = {}
def brick(x, y, w, d, key):
    """key = its place in the 0.90 m pattern, so the two halves of a brick that is cut at the edge look the same"""
    mi, t = SAME.setdefault(key, (rnd.randrange(1, 5), -rnd.random() * .0012)); cl, cr, cf, cb = x < -.4501, x + w > .4501, y < -.4501, y + d > .4501
    x0, x1, y0, y1 = max(-.45, x), min(.45, x + w), max(-.45, y), min(.45, y + d)
    if x1 - x0 < .01 or y1 - y0 < .01: return
    x0 += 0 if cl else G / 2; x1 -= 0 if cr else G / 2; y0 += 0 if cf else G / 2; y1 -= 0 if cb else G / 2; b = .003; bl, br, bf, bb = (0 if c else b for c in (cl, cr, cf, cb))
    lo = [bm.verts.new(p + (-.006,)) for p in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]; mid = [bm.verts.new(p + (t - b,)) for p in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]
    hi = [bm.verts.new(p + (t,)) for p in ((x0 + bl, y0 + bf), (x1 - br, y0 + bf), (x1 - br, y1 - bb), (x0 + bl, y1 - bb))]
    for p, q in ((lo, mid), (mid, hi)):
        for i in range(4): bm.faces.new((p[i], p[(i + 1) % 4], q[(i + 1) % 4], q[i])).material_index = mi
    bm.faces.new(hi).material_index = mi
for i in range(-14, 15):
    for j in range(-14, 15):
        x, y = -.45 + W * i, -.45 + W * j; k = (i + j) % 4; key = (i % 12, j % 12)
        if k == 0: brick(x, y, L, W, key)
        if k == 2: brick(x, y, W, L, key)
from_bm("bricks", bm, root, M, uv=.4, smooth=20)
finish(a, {"02_bricks": dict(direction=(-.3, -1, .8), box=((-.2, -.2, -.03), (.2, .2, 0)), lens=70)}, hero=(-.5, -1, .9))
