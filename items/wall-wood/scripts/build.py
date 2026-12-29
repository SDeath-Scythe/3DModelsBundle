"""Wood panel wall with thin black inlay lines. The wood face is on y = 0 and the wall is behind it."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, H, T = 1.20, 2.70, .12                                # each board is 2 mm longer than W, so two sections meet with no light line
ROWS = (0, .10, .55, 1.00, 1.45, 1.90, 2.35, 2.70)      # heights of the horizontal lines
J = .008

a = args()
root = start("wall-wood")
teak = mat("wood_orange", "#e2cdbb", .40, tex="wood_orange.jpg", normal="wood_orange_n.jpg", nstr=.3)
black = mat("inlay_black", "#171412", .45)
wall = mat("paint_wall", "#c9c1b6", .88, normal="paint_n.jpg", nstr=.25)
for i, (z0, z1) in enumerate(zip(ROWS, ROWS[1:])):
    a0, a1 = z0 + (J / 2 if i else .0005), z1 - (J / 2 if i < len(ROWS) - 2 else .0005)
    o = box(f"panel_{i+1}", (W, .018, a1 - a0), (0, .009, (a0 + a1) / 2), root, teak, bevel=0, uv=1.2, grain="x")
    for l in o.data.uv_layers[0].data: l.uv.x += .31 * i; l.uv.y += .17 * i
for i, z in enumerate(ROWS[1:-1]): box(f"inlay_{i+1}", (W, .014, J - .0006), (0, .0095, z), root, black, bevel=0)
slab("wall", (-W / 2, W / 2), (0, H), .0183, T, root, wall, bevel=0, uv=.40, grain="z")

finish(a, {
    "02_closeup_inlay": dict(direction=(-.7, -1, .3), box=((-.4, 0, 1.2), (.2, .02, 1.6)), lens=70),
    "03_edge": dict(direction=(-1, -.8, .3), box=((-.62, 0, 2.2), (-.3, .12, 2.70)), lens=75),
}, hero=(-.6, -1, .22))
