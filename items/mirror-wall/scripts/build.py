"""Gym mirror wall section, 1.2 m wide: wood boards below, a big mirror above, thin wood trims. The boards' face is a little in front of y = 0 and the wall goes back from it."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

a = args()
root = start("mirror-wall")
W, H, T = 1.20, 2.70, .12
B, M0, M1 = .750, .782, 2.150                           # top of the boards, bottom and top of the mirror
wall = mat("paint_wall", "#c9c1b6", .88, normal="paint_n.jpg", nstr=.25)
wood = mat("wood_orange", "#ffffff", .42, tex="wood_orange.jpg", normal="wood_orange_n.jpg", nstr=.25)
trim = mat("wood_trim", "#ffffff", .40, tex="wood_orange.jpg", normal="wood_orange_n.jpg", nstr=.2)
groove = mat("groove_light", "#d8c9b0", .8)
dark = mat("backing_dark", "#2a1a10", .8)
mirror = mat("mirror", "#e6e9ea", .02, metal=1)
white = mat("paint_white", "#e8e6e1", .45)
plate = mat("plastic_white", "#eeeeec", .4)
hole = mat("socket_hole", "#26262a", .7)
slab("wall", (-W / 2, W / 2), (0, H), 0, T, root, wall, bevel=0, uv=.40, grain="z")
box("skirting", (W, .0220, .100), (0, -.0115, .050), root, white, bevel=0)
box("groove_board", (W, .0060, B - .1005), (0, -.0035, (B + .1005) / 2), root, groove, bevel=0)
n = 8; s = W / n
for i in range(n):
    o = box(f"board_{i+1}", (s - .008, .0120, B - .1010), (-W / 2 + s * (i + .5), -.0130, (B + .1010) / 2), root, wood, bevel=.002, uv=1.1, grain="z")
    for l in o.data.uv_layers[0].data: l.uv.x += .37 * i; l.uv.y += .23 * i
box("cap_rail", (W, .040, .030), (0, -.0205, B + .0155), root, trim, bevel=0, uv=.8, grain="x")
box("mirror_backing", (W, .0040, M1 - M0), (0, -.0025, (M0 + M1) / 2), root, dark, bevel=0)
box("mirror_panel", (W - .002, .0050, M1 - M0 - .001), (0, -.0075, (M0 + M1) / 2), root, mirror, bevel=0)
box("top_trim", (W, .028, .045), (0, -.0145, M1 + .0232), root, trim, bevel=0, uv=.8, grain="x")
# double socket on the boards; a room can leave it out by its one parent
sk = empty("socket", root)
box("socket_plate", (.146, .010, .086), (.300, -.0243, .520), root, plate, bevel=.003, parent=sk)
for sx in (-1, 1):
    k = "left" if sx < 0 else "right"; x = .300 + sx * .036
    box(f"socket_switch_{k}", (.012, .004, .020), (.300 + sx * .012, -.0308, .547), root, plate, bevel=.001, parent=sk)
    for j, (dx, dz, w_, h_) in enumerate(((0, .012, .005, .010), (-.011, -.010, .008, .005), (.011, -.010, .008, .005))): box(f"socket_hole_{k}_{j+1}", (w_, .001, h_), (x + dx, -.0296, .515 + dz), root, hole, bevel=0, parent=sk)
finish(a, {
    "02_closeup_rail": dict(direction=(-.7, -1, .4), box=((-.3, -.04, .60), (.1, 0, .90)), lens=70),
    "03_socket": dict(direction=(-.5, -1, .2), box=((.15, -.04, .40), (.45, 0, .65)), lens=75),
}, hero=(-.6, -1, .15))
