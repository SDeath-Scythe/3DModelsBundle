"""A work desk with a side wing, drawers, a low divider and a cable tray. 1.6 x 1.4 m, 1.1 m high with the divider."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from plant import *
a = args()
root = start("office-desk")
tp, lg = mat("desk_oak", "#ffffff", .45, tex="wood_honey.jpg", coat=.2), steel("dark"); fl = mat("felt_grey", "#8d9896", .95, normal="linen_n.jpg", nstr=.5); H = .740
P = [(-.80, -.35), (.80, -.35), (.80, .35), (-.20, .35), (-.20, 1.05), (-.80, 1.05)]; P = [(x, -y) for x, y in P][::-1]   # seen from above; the wing comes forward on the left
holed("top", P, [round_(.032, (.55, .26 - .0), 28), round_(.032, (-.70, .26), 28)], H - .026, H, root, tp, plane="xy", bevel=.003)
for i, (x, y) in enumerate(((.55, .26), (-.70, .26))): lathe(f"cable_ring_{i+1}", [(.0312, H - .0100), (.0240, H - .0100), (.0240, H + .0020), (.0380, H + .0020), (.0380, H + .0004), (.0312, H + .0004), (.0312, H - .0100)], root, rubber(), 32, loc=(x, y, 0))
for i, (x, y) in enumerate(((-.755, .30), (.755, .30), (.755, -.30), (-.755, -1.00), (-.245, -1.00))): box(f"leg_{i+1}", (.050, .050, H - .0390), (x, y, (H - .0390) / 2 + .0124), root, lg, bevel=.004); lathe(f"foot_{i+1}", [(0, 0), (.020, 0), (.020, .012), (0, .012)], root, rubber(), 20, loc=(x, y, .0002))
box("beam_back", (1.4592, .030, .060), (0, .30, H - .0572), root, lg, bevel=.002); box("beam_left", (.030, 1.2492, .060), (-.755, -.35, H - .0572), root, lg, bevel=.002); box("beam_wing", (.4592, .030, .060), (-.500, -1.00, H - .0572), root, lg, bevel=.002); box("beam_right", (.030, .5492, .060), (.755, 0, H - .0572), root, lg, bevel=.002)
cx, cw, cd, ch = .500, .400, .560, .600; box("drawer_case", (cw, cd, ch), (cx, -.045, .0950 + ch / 2), root, steel("light"), bevel=.004)
for i, (z, h) in enumerate(((.5960, .170), (.4180, .170), (.1700, .310))[:3]):
    z = (.515, .335, .105)[i]; h = (.172, .172, .222)[i]; p = empty(f"drawer_{i+1}", root, (cx, -.045 - cd / 2 - .0006, z)); box(f"drawer_front_{i+1}", (cw - .012, .018, h), (0, -.0090, h / 2), root, tp, bevel=.003, parent=p); box(f"drawer_pull_{i+1}", (.120, .014, .010), (0, -.0254, h - .040), root, lg, bevel=.003, parent=p)
box("divider", (1.56, .028, .400), (0, .3650 + .0004, H + .1260), root, fl, bevel=.008, seg=3)
for s in (-1, 1): box(f"divider_clamp_{1 if s < 0 else 2}", (.050, .012, .200), (s * .55, .3852 + .0006, H - .060), root, lg, bevel=.002)
box("cable_tray", (1.00, .100, .004), (-.10, .215, .560), root, lg, bevel=0); box("cable_tray_lip", (1.00, .004, .060), (-.10, .1630, .5900), root, lg, bevel=0)
for i, (x, c) in enumerate(((-.40, "#f2cf4a"), (-.30, "#8fc3a6"), (-.21, "#e79a86"))): box(f"note_{i+1}", (.072, .0008, .072), (x, .3650 - .0150, H + .230 - .015 * i), root, mat("note_" + str(i), c, .9), bevel=0)
finish(a, {"02_drawers": dict(direction=(.3, -1, .25), box=((.2, -.4, .05), (.8, -.2, .8)), lens=60)}, hero=(.5, -1, .55))
