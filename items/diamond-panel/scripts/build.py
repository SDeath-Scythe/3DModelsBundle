"""A white outside wall section with a raised lattice of tall diamonds, 1.2 m wide and 3.9 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("diamond-panel")
W, H = 1.20, WALL_H
box("wall", (W, .245, H), (0, .005 + .245 / 2, H / 2), root, white(), bevel=0, uv=1.2)
box("foot", (W, .030, .2998), (0, -.0102, .1499), root, white(), bevel=0, uv=1.2)
relief("lattice", -W / 2, W / 2, .30, H, 4, 6, .030, root, white(), y=.002, a1=.09, a2=.20)
finish(a, {"02_closeup_lattice": dict(direction=(-.9, -1, .35), box=((-.6, -.03, 1.4), (.1, 0, 2.2)), lens=70),
           "03_closeup_foot": dict(direction=(-.7, -1, .3), box=((-.6, -.03, 0), (0, 0, .7)), lens=70)}, hero=(-.7, -1, .15))
