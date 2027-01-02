"""A dining armchair with a fat woolly roll bent round its open back, a thick woolly seat and four round oak legs that carry the roll."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("roll-back-chair")
m, w = oak(), wool(); P = arc_path(.53, .47, .720, y0=.225, zf=.700, square=2.15, n=7)
bm = bmesh.new(); bm_tube(bm, *ball_ends(P, .058), 22)
from_bm("back_roll", bm, root, w, smooth=80, uv=.35)
puff("seat", .53, .50, .375, .490, .050, root, w, n=60, e=2.8, crown=.016, c=(0, -.010), grow=.05)
for s, n in ((-1, "left"), (1, "right")):
    leg(f"leg_front_{n}", (s * .262, -.215, 0), (s * .262, -.185, .690), .0150, .0190, root, m, n=20); leg(f"leg_back_{n}", (s * .215, .235, 0), (s * .190, .175, .700), .0150, .0190, root, m, n=20)
    sweep(f"side_rail_{n}", [(s * .262, -.199, .340), (s * .206, .206, .340)], flat(.022, .050), root, m)
sweep("front_rail", [(-.262, -.199, .340), (.262, -.199, .340)], flat(.022, .050), root, m); sweep("back_rail", [(-.206, .206, .340), (.206, .206, .340)], flat(.022, .050), root, m)
box("seat_board", (.36, .32, .012), (0, -.003, .3686), root, mat("plywood", "#c9a982", .8, tex="wood_spruce.jpg"), bevel=.002)
finish(a, {"02_closeup_roll": dict(direction=(.8, 1, .5), box=((-.3, .0, .6), (.3, .28, .78)), lens=65),
           "03_closeup_seat": dict(direction=(-.5, -1, .5), box=((-.28, -.28, .3), (.28, .2, .52)), lens=65)}, hero=(-.75, -1, .5))
