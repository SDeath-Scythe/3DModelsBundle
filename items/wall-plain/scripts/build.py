"""Plain wall section. The room face is on y = 0 and the wall is behind it, so sections side by side meet flush."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, H, T = 1.20, 2.70, .12              # one grid step wide

a = args()
root = start("wall-plain")
wall = mat("paint_wall", "#c9c1b6", .88, normal="paint_n.jpg", nstr=.25)

slab("wall", (-W / 2, W / 2), (0, H), 0, T, root, wall, bevel=0, uv=.40, grain="z")

finish(a, {
    "02_closeup_edge": dict(direction=(-.8, -1, .35), box=((-.62, 0, 2.35), (-.2, .12, 2.70)), lens=75),
    "03_surface": dict(direction=(-1, -.35, .1), box=((-.3, 0, 1.2), (.3, 0, 1.6)), lens=70),
}, hero=(-.6, -1, .22))
