"""A 2.4 m square of brick pavement with a concrete edge under it. The walking surface is z = 0. It repeats in both directions."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *

a = args()
root = start("pavement")
S = 1.2
box("slab", (2.4, 2.4, .10), (0, 0, -.070), root, concrete(), bevel=0)
ground([-S, S], [-S, S], lambda x, y: "bricks", root, {"bricks": (brick(), 1.6)}, .02)
for o in [o for o in root.children if o.name == "bricks"]:                      # the picture starts at the corner, so the bricks run on into the next square
    for l in o.data.uv_layers["UVMap"].data: l.uv = (l.uv[0] + .75, l.uv[1] + .75)

finish(a, {
    "02_closeup_bricks": dict(direction=(-.5, -1, .7), box=((-.5, -.5, 0), (.3, .3, 0)), lens=65),
    "03_edge": dict(direction=(-.8, -1, .35), box=((-1.2, -1.2, -.12), (-.6, -.7, 0)), lens=65),
}, hero=(-.6, -1, .7))
