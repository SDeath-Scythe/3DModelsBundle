"""Corridor end wall, 1.8 m wide, with a dark framed mirror panel. The room face is on y = 0 and the wall goes back from it."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, H, T = 1.80, 2.78, .12              # a little higher than the other walls: it closes the raised middle of the corridor ceiling
PW, PH, PZ, F = .90, 1.90, .25, .060    # panel size, height above the floor, frame bar

a = args()
root = start("wall-end")
wall = mat("paint_wall", "#c9c1b6", .88, normal="paint_n.jpg", nstr=.25)
wood = mat("wood_dark", "#5b4336", .38, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.25)
mirror = mat("mirror", "#e6e9ea", .02, metal=1)
marble = mat("marble_red", "#ffffff", .14, tex="marble_red.jpg", coat=.4)
box("skirting", (W - .0284, .0140, .100), (0, -.0073, .050), root, marble, bevel=.002, uv=.8)
slab("wall", (-W / 2, W / 2), (0, H), 0, T, root, wall, bevel=0, uv=.40, grain="z")
w, z0, z1 = PW / 2, PZ, PZ + PH
for n, pts in (("bottom", [(-w, z0), (w, z0), (w - F, z0 + F), (-w + F, z0 + F)]), ("top", [(-w + F, z1 - F), (w - F, z1 - F), (w, z1), (-w, z1)]),
               ("left", [(-w, z0 + .0003), (-w + F, z0 + F + .0003), (-w + F, z1 - F - .0003), (-w, z1 - .0003)]), ("right", [(w, z0 + .0003), (w, z1 - .0003), (w - F, z1 - F - .0003), (w - F, z0 + F + .0003)])):
    prism(f"frame_{n}", pts, -.030, -.0005, root, wood, bevel=.0025, uv=.5)
box("mirror_panel", (PW - 2 * F + .010, .006, PH - 2 * F + .010), (0, -.0140, (z0 + z1) / 2), root, mirror, bevel=0)

finish(a, {
    "02_closeup_frame": dict(direction=(-.6, -1, .3), box=((-.46, -.03, 1.8), (-.15, 0, 2.16)), lens=70),
    "03_edge": dict(direction=(-1, -.8, .3), box=((-.92, 0, 2.40), (-.6, .12, 2.78)), lens=75),
}, hero=(-.55, -1, .2))
