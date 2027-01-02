"""A low two-seat sofa woven from flat brown cane, with low arms, two thick white seat cushions and three loose cushions."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("rattan-sofa")
W, D, A = 1.62, .84, .13; m, cu = rattan(), canvas()
box("seat_box", (W - 2 * A - .002, D - .1310, .235), (0, -.0655, .1575), root, m, bevel=.014, seg=3, uv=.20)
box("back", (W, .130, .680), (0, D / 2 - .065, .3800), root, m, bevel=.022, seg=3, uv=.20)
for s, n in ((-1, "left"), (1, "right")): box(f"arm_{n}", (A, D - .131, .490), (s * (W - A) / 2, -.0655, .2850), root, m, bevel=.022, seg=3, uv=.20)
for i, (x, y) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))): box(f"foot_{i+1}", (.05, .05, .039), (x * (W / 2 - .05), y * (D / 2 - .05), .0195), root, black(), bevel=.003)
w = (W - 2 * A - .010) / 2
for s, n in ((-1, "left"), (1, "right")):
    pad(f"seat_cushion_{n}", w, D - .150, .2755, .420, root, cu, r=.035, c=(s * (w / 2 + .002), -.0685))
    cushion(f"back_cushion_{n}", .60, .48, .19, root, cu, loc=(s * .335, .175, .645), rot=(math.radians(74), 0, 0), n=32, seed=4 + s, wr=.012)
cushion("small_cushion", .40, .40, .13, root, cu, loc=(-.455, -.045, .590), rot=(math.radians(66), 0, math.radians(20)), n=28, seed=9, wr=.010)
for o in root.children_recursive:
    if o.name.split("_")[0] in ("seat", "back", "arm") and "cushion" not in o.name: weave_wide(o)
finish(a, {"02_closeup_arm": dict(direction=(-1, -.8, .45), box=((-.81, -.42, .1), (-.5, .1, .6)), lens=65),
           "03_closeup_cushions": dict(direction=(-.3, -1, .6), box=((-.7, -.2, .38), (.3, .3, .9)), lens=65)}, hero=(-.7, -1, .5))
