"""The entrance: two tall glass leaves with slim steel edges and long round pull bars, in a white wall section 2.4 m wide."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("entrance-pull-doors")
from facade import wall
W, H, X, Z, Y = 2.40, WALL_H, .96, 2.95, .125
wall("wall", W, H, root, white(), [(-X, X, 0, Z)])
frame = slab("frame", [-X + .0005, -X + .045, X - .045, X - .0005], [0, Z - .045, Z - .0005], Y - .05, Y + .05, root, black(), [(1, 0)], bevel=.002)
box("threshold", (2 * X - .0910, .100, .010), (0, Y, .0050), root, steel(), bevel=.002)
L, LH = X - .045 - .004, Z - .045 - .020
for s, n in ((-1, "left"), (1, "right")):
    p = empty(f"door_{n}", root, (s * (X - .049), Y, 0)); k = dict(parent=p); c = -s * L / 2
    box(f"glass_{n}", (L - .006, .012, LH - .060), (c, 0, .014 + LH / 2), root, clear(), bevel=0, **k)
    for z, q in ((.014 + .050, "low"), (.014 + LH - .030, "high")): box(f"rail_{n}_{q}", (L - .004, .034, .100 if q == "low" else .060), (c, 0, z), root, black(), bevel=.002, **k)
    x = -s * (L - .085)
    for side, d in (("outside", -1), ("inside", 1)):
        rod(f"bar_{n}_{side}", .016, 1.50, (x, d * .062, 1.25), root, steel(), 24, .003, **k)
        for z in (.70, 1.80): rod(f"bar_{n}_{side}_foot_{'low' if z < 1 else 'high'}", .009, .0450, (x, d * .0285, z), root, steel(), 16, axis="y", **k)
    rod(f"pivot_{n}", .014, .0040, (0, 0, .0121), root, steel(), 20, **k)
finish(a, {"02_closeup_bars": dict(direction=(-.7, -1, .25), box=((-.3, 0, .9), (.3, .2, 1.6)), lens=70),
           "03_closeup_foot": dict(direction=(-.5, -1, .6), box=((-.5, 0, 0), (.5, .25, .5)), lens=65)}, hero=(-.5, -1, .18))
