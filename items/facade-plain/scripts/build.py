"""Plain outside wall section, 1.2 m wide and one floor high. The outer face is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("facade-plain")
wall("wall", 1.20, FL, root, stone())

finish(a, {
    "02_closeup_surface": dict(direction=(-.6, -1, .3), box=((-.3, 0, 1.3), (.3, .1, 1.8)), lens=70),
    "03_top_corner": dict(direction=(-.7, -1, .5), box=((-.6, 0, 2.7), (.2, .25, 3.2)), lens=65),
}, hero=(-.55, -1, .2))
