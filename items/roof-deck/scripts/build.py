"""A section of brown deck boards, 2.4 by 1.8 m, with staggered joints and dark gaps. It repeats in both directions."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("roof-deck")
W, D, n, g = 2.40, 1.80, 12, .006; p = D / n; m = mat("wood_deck", "#ab9c78", .66, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.45); box("under", (W, D, .020), (0, 0, -.0355), root, mat("deck_gap", "#16130f", .95), bevel=0)
bm = bmesh.new()
for i in range(n):
    y = -D / 2 + p * (i + .5); j = (0, 1.44, .48, 1.92, .96)[i % 5]; X = [-W / 2] + ([-W / 2 + j] if j else []) + [W / 2]
    for a_, b_ in zip(X, X[1:]): e0, e1 = [.05 * (j > 0 and abs(abs(q) - W / 2) < 1e-6) for q in (a_, b_)]; bm_box(bm, (b_ - a_ - .003 + e0 + e1, p - g, .025), ((a_ + b_ + e1 - e0) / 2, y, -.0125), .0022, 2)
for s in (-1, 1):                                                                                     # most boards run on into the next section: cut them straight, with no gap and no round end
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(s * W / 2, 0, 0), plane_no=(s, 0, 0), clear_outer=True); bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if len(e.link_faces) == 1])
from_bm("boards", bm, root, m, smooth=40, uv=1.2, grain="x")
S = bmesh.new()
for i in range(n):
    y = -D / 2 + p * (i + .5); j = (0, 1.44, .48, 1.92, .96)[i % 5]
    for x in (([-W / 2 + .03, W / 2 - .03] if not j else []) + ([-W / 2 + j - .03, -W / 2 + j + .03] if j else [])):
        for s in (-1, 1): bm_cyl(S, .0045, -.001, .0005, 12, (x, y + s * .045, 0))
from_bm("screws", S, root, mat("steel_dull", "#8d8a86", .45, metal=.9), smooth=40)
finish(a, {"02_closeup_joint": dict(direction=(-.4, -1, .9), box=((.0, -.9, -.03), (.5, -.5, .0)), lens=65),
           "03_low_view": dict(direction=(.4, -1, .22), lens=50)}, hero=(-.6, -1, .75))
