"""A square column, 48 cm thick and 3.9 m high, in grey-green limewash with slightly soft edges and a low shadow gap at the foot."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("plaster-column")
W = .48
box("column", (W, W, WALL_H - .021), (0, 0, .0205 + (WALL_H - .0205) / 2 - .00025), root, lime(), bevel=.007, seg=3, uv=2.4)
box("foot", (W - .030, W - .030, .0200), (0, 0, .0100), root, mat("gap_dark", "#4b4a45", .9), bevel=0)
finish(a, {"02_closeup_foot": dict(direction=(-.7, -1, .4), box=((-.25, -.25, 0), (.25, .25, .45)), lens=65),
           "03_closeup_edge": dict(direction=(-.8, -1, .05), box=((-.25, -.25, 1.3), (.15, .15, 1.8)), lens=65)}, hero=(-.7, -1, .1))
