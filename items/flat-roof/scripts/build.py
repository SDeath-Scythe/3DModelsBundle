"""A flat roof section, 2.4 x 4.8 m, in light concrete tiles on a slab. The walking surface is z = 0. It repeats in both directions."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("flat-roof")
S = .60
bm = bmesh.new()
for i in range(4):
    for j in range(8): bm_box(bm, (S - .010, S - .010, .035), (-1.2 + S * (i + .5), -2.4 + S * (j + .5), -.0175), .004, 1)
from_bm("tiles", bm, root, mat("tile_concrete", "#b9b5ad", .92, normal="paint_n.jpg", nstr=.6), uv=.8)
box("slab", (2.40, 4.80, .20), (0, 0, -.108), root, mat("concrete_dark", "#8b8883", .95), bevel=0, uv=1.2)

finish(a, {
    "02_closeup_joints": dict(direction=(-.6, -1, .6), box=((-.7, -.7, -.05), (.1, .1, 0)), lens=65),
    "03_edge": dict(direction=(-.8, -1, .3), box=((-1.2, -2.4, -.2), (-.2, -1.6, 0)), lens=65),
}, hero=(-.7, -1, .7))
