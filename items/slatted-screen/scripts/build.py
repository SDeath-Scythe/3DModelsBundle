"""A screen of orange-brown boards between two black posts, for privacy on the roof edge."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("slatted-screen")
W, H = 1.80, 1.10; bk = black(); o = mat("wood_orange", "#ffffff", .55, tex="wood_orange.jpg", normal="wood_orange_n.jpg", nstr=.35); n = 8; z0, z1 = .095, 1.030; p = (z1 - z0) / n
for s, k in ((-1, "left"), (1, "right")):
    x = s * (W / 2 - .035); box(f"post_{k}", (.070, .070, H - .012), (x, 0, .0100 + (H - .012) / 2), root, bk, bevel=.003); box(f"post_cap_{k}", (.080, .080, .010), (x, 0, H + .0025), root, bk, bevel=.003); box(f"foot_{k}", (.150, .150, .010), (x, 0, .005), root, bk, bevel=.002)
    for i, (a_, b_) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))): bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=6, radius1=.0085, radius2=.0080, depth=.007, matrix=Matrix.Translation((x + a_ * .056, b_ * .056, .0134))); from_bm(f"bolt_{k}_{i+1}", bm, root, steel(), smooth=20)
w = W - .140
for k, z in (("bottom", z0 - .0175), ("top", z1 + .0175)): box(f"rail_{k}", (w + .004, .044, .035), (0, 0, z), root, bk, bevel=.002)
for i in range(n):
    u_ = box(f"board_{i+1}", (w + .002, .022, p - .009), (0, 0, z0 + p * (i + .5)), root, o, bevel=.0025, uv=.9, grain="x").data.uv_layers.active.data; k = -1 if i % 3 == 2 else 1                 # each board gets its own piece of wood
    for l in u_: l.uv = (l.uv[0] * k + .137 * i, l.uv[1] * k + .61 * i)
box("backing", (w - .002, .008, z1 - z0 - .002), (0, 0, (z0 + z1) / 2), root, mat("wood_shadow", "#4a2412", .8), bevel=0)
for s, k in ((-1, "front"), (1, "back")): [box(f"strip_{k}_{j}", (.018, .008, z1 - z0 - .002), (t * (w / 2 - .009), s * .0155, (z0 + z1) / 2), root, bk, bevel=.001) for j, t in (("left", -1), ("right", 1))]
finish(a, {"02_closeup_post": dict(direction=(-.5, -1, .4), box=((-.95, -.1, .8), (-.55, .1, 1.1)), lens=65),
           "03_closeup_foot": dict(direction=(-.5, -1, .5), box=((-.99, -.1, 0), (-.6, .1, .25)), lens=65)}, hero=(-.6, -1, .35))
