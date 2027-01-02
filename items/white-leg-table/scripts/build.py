"""A square outdoor table with light teak slats in a wide edge on a thin white metal frame with four legs."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("white-leg-table")
m, p = oak(), paint(); W = .80
slat_top(W, W, .115, .722, .745, 10, root, m)
for n, s in (("front", -1), ("back", 1)): box(f"rail_{n}", (W - .1204, .030, .040), (0, s * (W / 2 - .040), .7010), root, p, bevel=.002)
for n, s in (("left", -1), ("right", 1)): box(f"rail_{n}", (.030, W - .1204, .040), (s * (W / 2 - .040), 0, .7010), root, p, bevel=.002)
for i, (x, y) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
    box(f"leg_{i+1}", (.050, .050, .7150), (x * (W / 2 - .035), y * (W / 2 - .035), .3635), root, p, bevel=.005, seg=3); rod(f"glide_{i+1}", .016, .0058, (x * (W / 2 - .035), y * (W / 2 - .035), .0029), root, black(), 16)
finish(a, {"02_closeup_corner": dict(direction=(-.8, -1, .6), box=((-.41, -.41, .6), (-.1, -.1, .75)), lens=65),
           "03_closeup_slats": dict(direction=(-.3, -1, 1.3), box=((-.25, -.3, .7), (.25, .2, .75)), lens=65)}, hero=(-.7, -1, .55))
