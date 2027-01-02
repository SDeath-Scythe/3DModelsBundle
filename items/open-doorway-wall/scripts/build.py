"""A limewashed wall section, 2.4 m wide, with a plain opening 1.2 m wide and 2.5 m high, lined in pale plaster."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("open-doorway-wall")
O, H = .62, 2.52; w = plaster()
lime_wall(2.40, root, holes=[(-O, O, 0, H)])
for s, n in ((-1, "left"), (1, "right")): box(f"lining_{n}", (.0215, .1360, H - .0205), (s * (O - .00975), .060, (H - .0205) / 2), root, w, bevel=0)
box("lining_top", (2 * O + .002, .1360, .0215), (0, .060, H - .00975), root, w, bevel=0)
finish(a, {"02_closeup_corner": dict(direction=(.6, -1, -.1), box=((-.95, 0, 2.15), (-.3, .12, 2.75)), lens=65),
           "03_closeup_foot": dict(direction=(-.7, -1, .4), box=((.3, 0, 0), (.95, .12, .45)), lens=65)}, hero=(-.6, -1, .1))
