"""Wall section 2.4 m wide with an opening for a double door. Room face on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
W, H, T = 2.40, 2.70, .12
DOOR_W, DOOR_H = 1.690, 2.094          # structural opening: the frame of the double door fits inside with 3 mm each side
a = args()
root = start("wall-door-double")
wall = mat("paint_wall", "#c9c1b6", .88, normal="paint_n.jpg", nstr=.25)
slab("wall", (-W / 2, -DOOR_W / 2, DOOR_W / 2, W / 2), (0, DOOR_H, H), 0, T, root, wall, holes=[(1, 0)], bevel=0, uv=.40, grain="z")
finish(a, {
    "02_closeup_corner": dict(direction=(-.6, -1, -.35), box=((.55, 0, 1.8), (1.2, .12, 2.4)), lens=75),
    "03_opening_side": dict(direction=(-1, -.8, .2), box=((.6, 0, 0), (1.2, .12, .6)), lens=70),
}, hero=(-.6, -1, .22))
