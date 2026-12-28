"""Wall section with a window opening and a stone sill. Room face on y = 0. The window itself is a separate item."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, H, T = 2.40, 2.70, .20              # outside wall, thicker than the inside ones
WIN_W, WIN_H, SILL_Z = 1.80, 1.70, .60

a = args()
root = start("wall-window")
wall = mat("paint_wall", "#c9c1b6", .88, normal="paint_n.jpg", nstr=.25)
core = mat("plaster_edge", "#dcd8d0", .9)

slab("wall", (-W / 2, -WIN_W / 2, WIN_W / 2, W / 2), (0, SILL_Z, SILL_Z + WIN_H, H), 0, T, root, wall, holes=[(1, 1)], bevel=0, uv=.40, grain="z")
stone = mat("stone_sill", "#e4dfd6", .25, coat=.3)
box("sill", (WIN_W - .002, .220, .020), (0, .0895, SILL_Z + .0105), root, stone, bevel=.004, seg=3)

finish(a, {
    "02_closeup_sill": dict(direction=(-.7, -1, .5), box=((.45, -.03, .45), (1.0, .2, .85)), lens=75),
    "03_opening_corner": dict(direction=(-.6, -1, -.3), box=((.45, 0, 2.0), (1.05, .2, 2.45)), lens=70),
}, hero=(-.6, -1, .22))
