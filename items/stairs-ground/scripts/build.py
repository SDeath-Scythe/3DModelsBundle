"""Stairs from the ground floor up to the first floor: 24 steps in two flights, up 4.20 m, because the ground floor of a hotel is higher than the rest."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
from stairs import stairs
a = args()
Y0, YL, Y1, XO, ZL, ZT, G = stairs("stairs-ground", 4.20, 12, G=.262, LAND=1.12)
finish(a, {
    "02_closeup_steps": dict(direction=(-.6, -1, .5), box=((-1.2, Y0 - .1, 0), (-.0, Y0 + .9, .75)), lens=55),
    "03_landing": dict(direction=(-.7, -1, .9), box=((-1.2, YL - .3, 1.9), (1.2, Y1, 3.2)), lens=45),
}, hero=(-.75, -1, .35))
