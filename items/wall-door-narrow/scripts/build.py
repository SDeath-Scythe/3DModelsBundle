"""Wall section with a door opening, sized for the narrower bathroom door and its frame. Room face on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, H, T = 1.20, 2.70, .12
DOOR_W, DOOR_H = .826, 2.094           # structural opening: the door frame fits inside with 3 mm each side
DOOR_X = 0.0

a = args()
root = start("wall-door-narrow")
wall = mat("paint_wall", "#c9c1b6", .88, normal="paint_n.jpg", nstr=.25)

slab("wall", (-W / 2, DOOR_X - DOOR_W / 2, DOOR_X + DOOR_W / 2, W / 2), (0, DOOR_H, H), 0, T, root, wall, holes=[(1, 0)], bevel=0, uv=.40, grain="z")

finish(a, {
    "02_closeup_corner": dict(direction=(-.6, -1, -.35), box=((.1, 0, 1.9), (.7, .12, 2.3)), lens=75),
    "03_opening_side": dict(direction=(-1, -.8, .2), box=((.3, 0, 0), (.7, .12, .5)), lens=70),
}, hero=(-.6, -1, .22))
