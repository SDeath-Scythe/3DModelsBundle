"""A carved stone ball on a square granite plinth, for the side of an entrance."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("stone-ball-plinth")
s = granite(); b = mat("stone_beige", "#c9c0ae", .8, normal="paint_n.jpg", nstr=.8)
box("plinth_foot", (.52, .52, .08), (0, 0, .04), root, s, bevel=.006)
box("plinth", (.42, .42, .70), (0, 0, .43), root, s, bevel=.006)
box("plinth_top", (.50, .50, .06), (0, 0, .81), root, s, bevel=.008)
lathe("collar", [(0, .8395), (.13, .8395), (.14, .85), (.11, .885), (.10, .91), (0, .91)], root, b, 40)
R, C = .235, 1.12
bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=6, radius=R)
for v in bm.verts:                                # a carved net: grooves that cross each other all over the ball
    n = v.co.normalized(); u, w = math.atan2(n.y, n.x), math.asin(max(-1, min(1, n.z)))
    k = min(abs(math.sin(4 * u + 6 * w)), abs(math.sin(4 * u - 6 * w))) * min(1, math.cos(w) * 2.2)
    v.co = n * (R - .014 * math.exp(-(k / .20) ** 2) * min(1, math.cos(w) * 3))
from_bm("ball", bm, root, b, loc=(0, 0, C), smooth=60, uv=.5)

finish(a, {
    "02_closeup_ball": dict(direction=(-.5, -1, .2), box=((-.24, -.24, .88), (.24, .24, 1.36)), lens=65),
    "03_plinth": dict(direction=(-.7, -1, .4), box=((-.26, -.26, 0), (.26, .26, .86)), lens=65),
})
