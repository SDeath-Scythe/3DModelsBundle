"""Tall steel cooking pot with a lid and two handles. The lid lifts off. Stands on z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
import food as F, random
a = args(); root = start("stock-pot")
steel = mat("metal_steel", "#d5d7d8", .16, metal=1); soup = mat("soup", "#b5541e", .25, tex="food_skin.jpg", coat=.4)
R, H = .160, .255
lathe("pot", [(0, 0), (R - .006, 0), (R, .006), (R, H - .003), (R + .004, H), (R + .003, H + .002), (R - .003, H), (R - .003, .010), (R - .008, .006), (0, .006)], root, steel, 72, smooth=35)
cyl("base", R - .008, .0002, (0, 0, .0001), root, steel, 64); lathe("soup", [(0, .180), (R - .0032, .180), (R - .0032, .1835), (0, .1845)], root, soup, 56, smooth=30)
for s, n in ((-1, "left"), (1, "right")):
    tube(f"handle_{n}", smooth_path([(s * (R - .0065), -.045, H - .055), (s * (R + .026), -.044, H - .052), (s * (R + .040), 0, H - .050), (s * (R + .026), .044, H - .052), (s * (R - .0065), .045, H - .055)], 6), .0060, root, steel, 12)
    ang = math.asin(.045 / R)
    for q in (-1, 1): o = prism(f"handle_{n}_plate_{'ab'[q > 0]}", rounded_rect(.026, .030, .006, 4), min(-.001 * s, .003 * s), max(-.001 * s, .003 * s), root, steel, plane="yz", bevel=.0006); o.location = (s * R * math.cos(ang), q * R * math.sin(ang), H - .055); o.rotation_euler.z = s * q * ang
l = empty("lid", root, (0, 0, H + .0022)); lathe("lid_shell", [(0, .0220), (.060, .0195), (R - .030, .0100), (R - .012, .0030), (R + .004, .0025), (R + .004, 0), (R - .013, .0005), (R - .031, .0078), (.060, .0172), (0, .0197)], root, steel, 72, smooth=40, parent=l)
tube("lid_handle", smooth_path([(-.044, 0, .0195), (-.040, 0, .044), (0, 0, .052), (.040, 0, .044), (.044, 0, .0195)], 6), .0056, root, steel, 12, parent=l)
finish(a, {"02_lid": dict(direction=(-.4, -1, .5), box=((-.17, -.17, .20), (.17, .17, .32)), lens=65)}, hero=(-.45, -1, .45))
