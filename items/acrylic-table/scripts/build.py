"""A square table with a thick oak top that seems to float on two clear panels."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("acrylic-table")
m, c = oak(), mat("acrylic_clear", "#e6f1f2", .03, alpha=.13, coat=.5); W = .80
box("top", (W, W, .060), (0, 0, .7150), root, m, bevel=.004, seg=3, uv=.9)
box("panel_long", (.60, .020, .6848), (0, 0, .3424), root, c, bevel=.002)
for n, s in (("front", -1), ("back", 1)): box(f"panel_cross_{n}", (.020, .2898, .6848), (0, s * .1550, .3424), root, c, bevel=.002)
e_ = mat("acrylic_edge", "#f3fbfb", .2, alpha=.65)
for n, x, y, w, d in (("left", -.3012, 0, .0024, .0196), ("right", .3012, 0, .0024, .0196), ("front", 0, -.3012, .0196, .0024), ("back", 0, .3012, .0196, .0024)): box(f"bright_edge_{n}", (w, d, .6840), (x, y, .3424), root, e_, bevel=0)
finish(a, {"02_closeup_panels": dict(direction=(-.7, -1, .2), box=((-.35, -.35, .2), (.35, .35, .7)), lens=60),
           "03_closeup_edge": dict(direction=(-.8, -1, .6), box=((-.4, -.4, .65), (0, 0, .75)), lens=65)}, hero=(-.7, -1, .38))
