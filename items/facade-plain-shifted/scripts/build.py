"""Plain outside wall section, 1.2 m wide and one floor high, with the second half of the stone pattern. Put it to the right of `facade-plain` and the stones run on. The outer face is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("facade-plain-shifted")
wall("wall", 1.2, FL, root, stone(), start=1.2)

finish(a, {
    "02_closeup_surface": dict(direction=(-.6, -1, .3), box=((-.3, 0, 1.3), (.3, .1, 1.8)), lens=70),
    "03_top_corner": dict(direction=(-.7, -1, .5), box=((-0.6, 0, 2.7), (.2, .25, 3.2)), lens=65),
}, hero=(-.55, -1, .2))
