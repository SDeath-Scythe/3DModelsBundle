"""Two steps up to the stage, 90 cm wide, with a carpeted tread, metal nosing and a hand rail. You walk up from the front; the back stands against the stage."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("stage-steps")
carpet = mat("carpet_charcoal", "#4b4a4d", .95, normal="velvet_n.jpg", nstr=.6, sheen=.2)
alu = mat("metal_aluminium", "#c5c8cb", .35, metal=1)
black = mat("wood_black", "#1b1b1d", .5)
rub = mat("rubber_black", "#151516", .7)
W, G, R = .90, .28, .4 / 3
for i in range(2):
    y0 = -2 * G + i * G; h = R * (i + 1)
    box(f"riser_{i+1}", (W - .044, .016, h - .0202 - (R - .0300 if i else .004)), (0, y0 + .022, (h - .0202 + (R - .0300 if i else .004)) / 2), root, black, bevel=0)
    box(f"tread_{i+1}", (W - .002, G + (-.001 if i else .0135), .020), (0, y0 + (G + (-.001 if i else .0135)) / 2, h - .0162), root, black, bevel=.002)
    box(f"tread_carpet_{i+1}", (W - .020, G - (.029 if i else .0136), .006), (0, y0 + .027 + (G - (.029 if i else .0136)) / 2, h - .0030), root, carpet, bevel=.0012, seg=1, uv=.35)
    prism(f"nosing_{i+1}", [(y0 - .004, h - .030), (y0 - .001, h - .030), (y0 - .001, h - .006), (y0 + .0262, h - .006), (y0 + .0262, h + .0004), (y0 + .000, h + .0004), (y0 - .004, h - .003)], -W / 2 + .001, W / 2 - .001, root, alu, plane="yz", bevel=.0008, seg=1)
for sx, s in ((-1, "left"), (1, "right")):
    x = sx * (W / 2 - .011)
    prism(f"side_{s}", [(-2 * G + .014, .004), (-.001, .004), (-.001, 2 * R - .0264), (-G + .014, 2 * R - .0264), (-G + .014, R - .0264), (-2 * G + .014, R - .0264)], x - .0105, x + .0105, root, black, plane="yz", bevel=.001)
    for y in (-2 * G + .05, -.05): lathe(f"foot_{s}_{'front' if y < -.2 else 'back'}", [(0, .0004), (.010, .0004), (.010, .0042), (0, .0042)], root, rub, 16, loc=(x, y, 0))
# rail on the right
x = W / 2 + .0195
p = smooth_path([Vector((x, -2 * G + .06, .055)), Vector((x, -2 * G + .06, .60)), Vector((x, -2 * G + .06, .86)), Vector((x, -2 * G + .10, .925)), Vector((x, -G, 1.03)), Vector((x, -.09, 1.13)), Vector((x, -.05, 1.12)), Vector((x, -.05, 1.06)), Vector((x, -.05, .60)), Vector((x, -.05, .055))], 6)
tube("hand_rail", p, .0165, root, alu, 20, smooth=60)
tube("hand_rail_middle", [(x, -2 * G + .06, .50), (x, -.05, .70)], .010, root, alu, 14)
for y, k in ((-2 * G + .06, "front"), (-.05, "back")):
    cyl(f"rail_cap_{k}", .0165, .004, (x, y, .0512), root, rub, 20)
    for z in (.070, .100) if k == "front" else (.09, .20): cyl(f"rail_bolt_{k}_{1 if z in (.070, .09) else 2}", .007, .046, (W / 2 - .008, y, z), root, alu, 16, axis="x")
finish(a, {
    "02_closeup_nosing": dict(direction=(-.6, -1, .6), box=((-.46, -.58, 0), (-.1, -.2, .28)), lens=60),
    "03_rail_foot": dict(direction=(1, -.8, .3), box=((.3, -.58, 0), (.5, -.2, .35)), lens=60),
}, hero=(-.7, -1, .45))
