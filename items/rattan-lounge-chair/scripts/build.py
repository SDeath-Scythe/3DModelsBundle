"""A low armless lounge chair woven from flat brown cane, with a thick white seat cushion and a loose square back cushion."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("rattan-lounge-chair")
W, D = .78, .86; m, cu = rattan(), canvas()
box("seat_box", (W, D - .1410, .245), (0, -.0705, .1625), root, m, bevel=.018, seg=3, uv=.20)
box("back", (W, .140, .625), (0, D / 2 - .070, .3525), root, m, bevel=.022, seg=3, uv=.20)
for i, (x, y) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))): box(f"foot_{i+1}", (.05, .05, .039), (x * (W / 2 - .05), y * (D / 2 - .05), .0195), root, black(), bevel=.003)
pad("seat_cushion", W - .006, D - .150, .2855, .425, root, cu, r=.035, c=(0, -.0725))
cushion("back_cushion", .62, .50, .20, root, cu, loc=(0, .175, .655), rot=(math.radians(74), 0, 0), n=32, seed=4, wr=.012)
for o in root.children_recursive:
    if o.name.split("_")[0] in ("seat", "back", "arm") and "cushion" not in o.name: weave_wide(o)
finish(a, {"02_closeup_weave": dict(direction=(-1, -.6, .25), box=((-.39, .1, .1), (-.2, .43, .5)), lens=70),
           "03_closeup_cushions": dict(direction=(-.5, -1, .6), box=((-.35, -.3, .35), (.35, .3, .85)), lens=65)}, hero=(-.7, -1, .5))
