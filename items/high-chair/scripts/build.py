"""A high wooden chair for a small child, with a tray, a foot rest and a safety strap."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("high-chair")
m, p = oak(), paint(); Z = .560; rnd = None
for sx, nx in ((-1, "left"), (1, "right")):
    leg(f"leg_front_{nx}", (sx * .245, -.245, 0), (sx * .165, -.135, .745), .0140, .0160, root, m, n=18); leg(f"leg_back_{nx}", (sx * .245, .265, 0), (sx * .160, .165, .930), .0140, .0160, root, m, n=18)
    tube(f"arm_{nx}", [(sx * .165, -.137, .735), (sx * .174, .1835, .735)], .0110, root, m, 14); tube(f"side_rail_{nx}", [(sx * .185, -.163, Z - .018), (sx * .194, .205, Z - .018)], .0110, root, m, 14); tube(f"stretcher_{nx}", [(sx * .2215, -.213, .215), (sx * .2255, .2415, .215)], .0095, root, m, 12)
tube("rail_front", [(-.185, -.163, Z - .018), (.185, -.163, Z - .018)], .0110, root, m, 14); tube("rail_back", [(-.194, .205, Z - .018), (.194, .205, Z - .018)], .0110, root, m, 14); tube("stretcher_back", [(-.2255, .2415, .215), (.2255, .2415, .215)], .0095, root, m, 12)
top("seat", rounded_rect(.392, .392, .030, 6, (0, .020)), Z - .0065, Z + .0105, root, m, bevel=.004, seg=3, uv=.6)
box("foot_rest", (.440, .085, .014), (0, -.2050, .290), root, m, bevel=.004)
B = [(x / 8 * .167, .165 + .022 * (1 - (x / 8) ** 2), 0) for x in range(-8, 9)]
for i, (z, h) in enumerate(((.895, .050), (.800, .040), (.700, .040))): sweep(f"back_board_{i+1}", [(x * (1 + (.93 - z) * .11), y + (.93 - z) * .1075, z) for x, y, _ in B], flat(.014, h, .005), root, m, uv=.6)
st = mat("webbing_grey", "#6f6c68", .9, normal="linen_n.jpg", nstr=.6)
sweep("strap_middle", smooth_path([(0, -.060, Z + .0125), (0, -.100, Z + .030), (0, -.104, Z + .070), (0, -.0910, Z + .1050)], 6), flat(.0028, .030, .001), root, st, up=(1, 0, 0))
sweep("strap_waist", smooth_path([(-.186, .190, Z + .075), (-.120, -.020, Z + .100), (0, -.085, Z + .110), (.120, -.020, Z + .100), (.186, .190, Z + .075)], 7), flat(.0028, .028, .001), root, st)
box("buckle", (.040, .010, .034), (0, -.0910, Z + .1100), root, black(), bevel=.003)
e = empty("tray", root, (0, -.235, .755))
o = [(x, y) for x, y in rounded_rect(.440, .250, .070, 8)]
top("tray_plate", o, 0, .008, root, p, bevel=.002, parent=e)
tube("tray_rim", [(x * .985, y * .975, .0125) for x, y in o], .0062, root, p, 10, closed=True, parent=e)
for sx, nx in ((-1, "left"), (1, "right")): box(f"tray_clip_{nx}", (.020, .070, .0100), (sx * .1685, .085, -.0052), root, p, bevel=.002, parent=e)
finish(a, {"02_closeup_tray": dict(direction=(-.6, -1, .7), box=((-.23, -.37, .7), (.23, -.05, .8)), lens=60),
           "03_closeup_seat": dict(direction=(-1, -.7, .6), box=((-.2, -.15, .55), (.2, .2, .9)), lens=60)}, hero=(-.75, -1, .45))
