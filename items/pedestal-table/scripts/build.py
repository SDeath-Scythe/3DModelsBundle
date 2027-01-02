"""A small round white table on one round post that widens to a flat foot."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("pedestal-table")
p = paint()
lathe("top", [(0, .7150), (.318, .7150), (.344, .7240), (.3500, .7330), (.3490, .7410), (.3440, .7450), (0, .7450)], root, p, 96)
lathe("foot", [(0, .0042), (.214, .0042), (.2200, .0075), (.2190, .0120), (.2020, .0165), (.1500, .0230), (.1020, .0370), (.0700, .0650), (.0530, .1150), (.0480, .2000), (.0480, .5400), (.0560, .6200), (.0800, .6780), (.1150, .7080), (.1180, .7148), (0, .7148)], root, p, 72)
lathe("foot_felt", [(0, 0), (.200, 0), (.200, .0040), (0, .0040)], root, black(), 48)
finish(a, {"02_closeup_edge": dict(direction=(-.6, -1, .4), box=((-.35, -.35, .6), (.0, .0, .75)), lens=65),
           "03_closeup_foot": dict(direction=(-.5, -1, .4), box=((-.22, -.22, 0), (.22, .22, .25)), lens=65)}, hero=(-.7, -1, .5))
