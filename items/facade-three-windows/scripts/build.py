"""Outside wall section, 4.8 m wide and one floor high, with a row of three small windows. The outer face is on y = 0. The middle window tilts open."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("facade-three-windows")
W = 4.80
SW, Z0, Z1 = .62, 1.10, 2.25
C = (-1.00, 0, 1.00)
wall("wall", W, FL, root, stone(), [(c - SW / 2, c + SW / 2, Z0, Z1) for c in C])
wall("surround", 2 * C[2] + SW + .30, Z1 - Z0 + .30, root, white(), [(c - SW / 2 + .003, c + SW / 2 - .003, Z0 + .003, Z1 - .003) for c in C], y0=-.055, y1=.119, z0=Z0 - .15)      # white stone round all three
box("hood", (2 * C[2] + SW + .54, .18, .09), (0, -.07, Z1 + .193), root, white(), bevel=.008, seg=1)
box("long_sill", (2 * C[2] + SW + .54, .15, .07), (0, -.055, Z0 - .183), root, white(), bevel=.008, seg=1)
for i in range(3): box(f"under_rib_{i+1}", (2 * C[2] + SW + .20, .03, .035), (0, -.012, Z0 - .30 - .11 * i), root, bronze(), bevel=0)
for i, c in enumerate(C):
    x0, x1 = c - SW / 2, c + SW / 2
    box(f"sill_{i+1}", (SW + .10, .30, .05), (c, .05, Z0 + .024), root, white(), bevel=.006)
    if i != 1: window(f"window_{i+1}", x0, x1, Z0 + .049, Z1, root, y=.12)
e = -.002                                         # the middle one tilts open on hinges at its top edge
x0, x1, z0, z1 = -SW / 2 + e, SW / 2 - e, Z0 + .049 + e, Z1 - e
frame("window_2_frame", x0, x1, z0, z1, .030, .12, .19, root, dark())
frame("window_2_stop", x0, x1, z0, z1, .039, .157, .188, root, dark())
p = empty("window_2_sash", root, (0, .114, z1 - .033))
h, w = z1 - z0 - .066, x1 - x0 - .066
frame("window_2_sash_frame", -w / 2, w / 2, -h, 0, .035, 0, .040, root, dark(), parent=p, bevel=.003)
box("window_2_glass", (w - .060, .010, h - .060), (0, .020, -h / 2), root, blue(), bevel=0, parent=p)
box("window_2_handle", (.10, .030, .018), (0, .054, -h + .018), root, silver(), bevel=.004, parent=p)

finish(a, {
    "02_closeup_window": dict(direction=(-.5, -1, .2), box=((-.5, -.1, 1.0), (.5, .2, 2.35)), lens=60),
    "03_inside": dict(direction=(.5, 1, .15), box=((-1.4, 0, .9), (1.4, .3, 2.4)), lens=60),
}, hero=(-.55, -1, .2))
