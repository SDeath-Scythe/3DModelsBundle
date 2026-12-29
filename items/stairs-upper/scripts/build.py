"""Stairs between two upper floors: 18 steps in two flights, up 3.20 m. They carry on above and below, so there is no railing across the top."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
from stairs import stairs
a = args()
Y0, YL, Y1, XO, ZL, ZT, G = stairs("stairs-upper", 3.20, 9)
finish(a, {
    "02_closeup_steps": dict(direction=(-.6, -1, .5), box=((-1.2, Y0 - .1, 0), (-.0, Y0 + .9, .75)), lens=55),
    "03_landing": dict(direction=(-.7, -1, .9), box=((-1.2, YL - .3, 1.4), (1.2, Y1, 2.7)), lens=45),
}, hero=(-.75, -1, .35))
