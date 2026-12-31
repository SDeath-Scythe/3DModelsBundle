"""A tall white pillar in front of an outside wall, 1.6 m wide and one floor high. Sections stack without a break. The wall line is y = 0 and the pillar stands out from it."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("facade-pilaster")
wall("pillar", 1.60, FL, root, panels(), y0=-.55)

finish(a, {
    "02_closeup_surface": dict(direction=(-.6, -1, .3), box=((-.8, -.55, 1.3), (-.2, -.3, 1.9)), lens=70),
    "03_top_corner": dict(direction=(-.7, -1, .5), box=((-.8, -.55, 2.5), (.2, .25, 3.2)), lens=65),
}, hero=(-.6, -1, .2))
