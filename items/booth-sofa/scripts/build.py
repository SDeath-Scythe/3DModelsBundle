"""A padded grey bench for two with a high back, on a white base, with two loose cushions."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("booth-sofa")
c, k, p = mat("canvas_grey", "#a9a7a2", .92, normal="linen_n.jpg", nstr=.5, sheen=.15), mat("canvas_taupe", "#8f857c", .92, normal="linen_n.jpg", nstr=.5, sheen=.15), paint()
W, D = 1.20, .72
box("base", (W, D, .140), (0, 0, .0700), root, p, bevel=.004); box("base_line", (W + .0016, D + .0016, .003), (0, 0, .1260), root, mat("joint_grey", "#9a968e", .9), bevel=0)
pad("seat_box", W - .008, D - .150, .1405, .290, root, c, r=.018, crown=0, c=(0, -.071)); pad("seat_cushion", W - .008, D - .148, .2910, .455, root, c, r=.035, c=(0, -.072))
pad("back", W - .008, .145, .1405, .900, root, c, r=.040, crown=.010, c=(0, D / 2 - .0735))
for n, x, t, sd in (("left", -.28, 12, 3), ("right", .26, -8, 6)): cushion(f"loose_cushion_{n}", .45, .45, .15, root, k, loc=(x, .105, .655), rot=(math.radians(70), math.radians(t / 2), math.radians(t)), n=30, seed=sd, wr=.010)
finish(a, {"02_closeup_cushions": dict(direction=(-.5, -1, .4), box=((-.55, -.1, .42), (.1, .3, .9)), lens=60),
           "03_closeup_base": dict(direction=(-.8, -1, .25), box=((-.6, -.36, 0), (-.2, .0, .5)), lens=60)}, hero=(-.75, -1, .45))
