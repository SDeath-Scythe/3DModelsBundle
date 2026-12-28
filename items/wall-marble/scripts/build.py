"""Marble feature wall: three tall veined slabs with thin metal joints. The stone face is on y = 0 and the wall is behind it."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, H, T = 2.40, 2.70, .12
N = 3
J = .004

a = args()
root = start("wall-marble")
marble = mat("marble_grey", "#ffffff", .12, tex="marble_grey.jpg", coat=.4)
joint = mat("metal_joint", "#a9a195", .3, metal=1)
wall = mat("paint_wall", "#c9c1b6", .88, normal="paint_n.jpg", nstr=.25)
w = W / N
for i in range(N):
    o = box(f"slab_{i+1}", (w - J, .018, H - .001), (-W / 2 + w * (i + .5), .009, H / 2), root, marble, bevel=.0010, uv=1.9, grain="z")
    for l in o.data.uv_layers[0].data: l.uv.x += .37 * i; l.uv.y += .21 * i
for i in range(N - 1): box(f"joint_{i+1}", (J - .0006, .012, H - .002), (-W / 2 + w * (i + 1), .0085, H / 2), root, joint, bevel=0)
slab("wall", (-W / 2, W / 2), (0, H), .0183, T, root, wall, bevel=0, uv=.40, grain="z")

finish(a, {
    "02_closeup_joint": dict(direction=(-.7, -1, .2), box=((-.7, 0, 1.1), (-.1, .02, 1.5)), lens=70),
    "03_edge": dict(direction=(-1, -.8, .3), box=((-1.22, 0, 2.35), (-.9, .12, 2.70)), lens=75),
}, hero=(-.55, -1, .2))
