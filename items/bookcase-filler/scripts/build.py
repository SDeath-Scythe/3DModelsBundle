"""Filler strip that closes the gap between two bookcases and carries the ladder rail across it."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("bookcase-filler")
wood = mat("wood_walnut", "#ffffff", .42, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.35)
brass = mat("metal_brass", "#c39a55", .26, metal=1)
W = .0826
box("strip_top", (W, .020, 1.473), (0, -.350, 1.5475), root, wood, bevel=.001, grain="z")
box("strip_cupboard", (W, .020, .7785), (0, -.410, .38975), root, wood, bevel=.001, grain="z")
box("cupboard_top", (.0785, .455, .030), (0, -.2275, .795), root, wood, bevel=.003, seg=3, grain="x")
box("cleat_top", (.040, .338, .024), (0, -.170, 2.20), root, wood, bevel=.001, grain="y")          # screwed to the wall
box("cleat_bottom", (.040, .398, .024), (0, -.200, .06), root, wood, bevel=.001, grain="y")
cyl("rail", .0110, W + .0010, (-(W + .0010) / 2, -.422, 1.868), root, brass, 20, axis="x")
cyl("rail_joint", .0128, .030, (-.015, -.422, 1.868), root, brass, 24, axis="x")
tube("rail_arm", [(0, -.360, 1.868), (0, -.412, 1.868)], .0060, root, brass, 12)
box("rail_plate", (.022, .004, .070), (0, -.3622, 1.868), root, brass, bevel=.001)
finish(a, {
    "02_closeup_rail": dict(direction=(-.7, -1, .25), box=((-.05, -.44, 1.75), (.05, -.34, 1.98)), lens=60),
    "03_cupboard_top": dict(direction=(-.8, -1, .7), box=((-.05, -.46, .68), (.05, -.1, .90)), lens=55),
}, hero=(-.75, -1, .16))
