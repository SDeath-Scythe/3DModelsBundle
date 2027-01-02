"""A section of polished concrete floor, 4.2 m square, with soft clouds, a fine branching crack and a dull shine. The crack runs on from section to section."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("concrete-floor")
W = 4.20; bm = bmesh.new(); bm_box(bm, (W, W, .06), (0, 0, -.03)); uv = bm.loops.layers.uv.new("UVMap"); bm.normal_update()
for f in bm.faces:
    for l in f.loops:
        c = l.vert.co; l[uv].uv = (c.x / W + .5, c.y / W + .5) if abs(f.normal.z) > .5 else ((c.x + c.y) / W + .5, c.z / W)
from_bm("floor", bm, root, beton(), keep_uv=True)
finish(a, {"02_closeup_crack": dict(direction=(-.5, -1, .9), box=((-1.4, -.5, -.01), (-.2, .9, 0)), lens=60),
           "03_low_view": dict(direction=(.3, -1, .22), lens=50)}, hero=(-.6, -1, .75))
