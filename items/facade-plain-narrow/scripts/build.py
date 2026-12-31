"""Narrow plain outside wall section, 0.8 m wide and one floor high. Its stones carry on from `facade-plain`. The outer face is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("facade-plain-narrow")
wall("wall", 0.8, FL, root, stone(), start=1.2)

finish(a, {
    "02_closeup_surface": dict(direction=(-.6, -1, .3), box=((-.3, 0, 1.3), (.3, .1, 1.8)), lens=70),
    "03_top_corner": dict(direction=(-.7, -1, .5), box=((-0.4, 0, 2.7), (.2, .25, 3.2)), lens=65),
}, hero=(-.55, -1, .2))
