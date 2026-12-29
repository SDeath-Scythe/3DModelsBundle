"""Lift doors: a steel frame that fits the opening of the door wall, two steel leaves that slide apart behind the wall, and a floor display above. The wall is centred on y = 0 and the leaves run on its far side."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("lift-doors")
steel = mat("steel_brushed", "#b9bcbf", .34, metal=1)
frame = mat("steel_frame", "#a5a8ab", .30, metal=1)
dark = mat("metal_dark", "#35373a", .45, metal=.8)
black = mat("glass_black", "#0c0d0f", .08, coat=.5)
lit = mat("light_red", "#ff5a3c", .4, emit="#ff5a3c", estr=3)
CW, CH, T = .900, 2.050, .120                              # clear opening, wall thickness
J = .0340                                                  # jamb: the wall opening is .976 x 2.094
for sx, s in ((-1, "left"), (1, "right")):
    box(f"jamb_{s}", (J, T + .002, CH + .036), (sx * (CW / 2 + J / 2), .001, (CH + .036) / 2), root, frame, bevel=.001)
    box(f"trim_{s}", (.070, .012, CH + .0055), (sx * (CW / 2 + .0355), -T / 2 - .0063, (CH + .0055) / 2), root, frame, bevel=.002)
box("jamb_head", (CW - .0006, T + .002, J), (0, .001, CH + J / 2 + .0015), root, frame, bevel=.001)
HH = .150
box("trim_head", (CW + .141, .012, HH), (0, -T / 2 - .0063, CH + .006 + HH / 2), root, frame, bevel=.002)
box("display", (.180, .006, .070), (0, -T / 2 - .0150, CH + .006 + HH / 2), root, black, bevel=.0015)
# seven bar "3" and an arrow that points up
z0, x0 = CH + .006 + HH / 2, .032
for n, (x, z, w, h) in enumerate(((0, .020, .018, .004), (0, 0, .018, .004), (0, -.020, .018, .004), (.0105, .010, .004, .015), (.0105, -.010, .004, .015))): box(f"digit_bar_{n+1}", (w, .001, h), (x0 + x, -T / 2 - .0183, z0 + z), root, lit, bevel=0)
prism("arrow", [(-.034 + x, z0 + z) for x, z in ((0, .020), (.016, .002), (.006, .002), (.006, -.020), (-.006, -.020), (-.006, .002), (-.016, .002))], -T / 2 - .0188, -T / 2 - .0178, root, lit)
# leaves behind the wall: each covers half the opening and a little more
LW, LT = CW / 2 + .030, .028; Y = T / 2 + .010 + LT / 2
for sx, s in ((-1, "left"), (1, "right")):
    k = empty(f"leaf_{s}", root, (sx * (LW / 2 + .0012), Y, 0))
    box(f"leaf_panel_{s}", (LW, LT, CH + .030), (0, 0, .008 + (CH + .030) / 2), root, steel, bevel=.0015, parent=k)
    box(f"leaf_edge_{s}", (.006, .012, CH), (-sx * (LW / 2 - .0022), -LT / 2 - .0002, .010 + CH / 2), root, dark, bevel=0, parent=k)
    box(f"leaf_shoe_{s}", (LW - .08, .010, .0195), (0, 0, .0005), root, dark, bevel=0, parent=k)
    for i, x in enumerate((-.15, .15)): box(f"leaf_hanger_{s}_{i+1}", (.060, .012, .0085), (x, 0, CH + .0405), root, dark, bevel=0, parent=k)
box("sill", (2 * CW + .10, .062, .012), (0, Y, -.0085), root, frame, bevel=0)
box("sill_plate", (CW - .001, T + .003, .006), (0, 0, -.0032), root, frame, bevel=.0005)
box("track", (2 * CW + .10, .050, .050), (0, Y, CH + .068), root, dark, bevel=.002)
finish(a, {
    "02_closeup_display": dict(direction=(-.4, -1, .1), box=((-.25, -.09, 1.98), (.25, 0, 2.21)), lens=70),
    "03_back": dict(direction=(.5, 1, .3), box=((-.95, 0, 0), (.95, .15, 2.2)), lens=55),
}, hero=(-.6, -1, .15))
