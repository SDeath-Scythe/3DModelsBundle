"""Small food lift that joins the kitchen to the event floor: a full-height casing with a steel hatch at counter height, two doors that part up and down, a cabin with a shelf and a call panel.
It stands in a corner. The hatch faces the front, the back is on y = 0 plus half its depth. The doors slide on the nodes "door_top" and "door_bottom"."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
W, D, H = .90, .90, 2.70
OW, Z0, OHH = .620, .880, .740                    # the hatch: width, sill height, height
a = args()
root = start("food-lift")
case = mat("laminate_white", "#e9e7e1", .45, coat=.1)
steel = mat("steel_brushed", "#b5b9bb", .36, metal=1)
bright = mat("metal_satin", "#c4c4c2", .28, metal=1)
inner = mat("steel_inside", "#a4a9ab", .42, metal=.8)
black = mat("plastic_black", "#1c1b1b", .35)
lit = mat("light_amber", "#e0a040", .4, emit="#ffb64a", estr=2.0)
F = -D / 2                                        # the front face
X = -.040                                         # middle of the hatch, the call panel is on its right
XL, XR, ZT = X - OW / 2, X + OW / 2, Z0 + OHH
# casing: two sides, a back and a front with the hole
box("casing_left", (.030, D - .0306, H), (-W / 2 + .015, .0150, H / 2), root, case, bevel=.001, grain="z")
box("casing_right", (.030, D - .0306, H), (W / 2 - .015, .0150, H / 2), root, case, bevel=.001, grain="z")
box("casing_back", (W - .0604, .020, H), (0, D / 2 - .010, H / 2), root, case, bevel=0, grain="z")
slab("casing_front", (-W / 2, XL, XR, W / 2), (0, Z0, ZT, H), F, F + .030, root, case, holes=[(1, 1)], bevel=.001, grain="z")
box("plinth", (W - .02, .004, .090), (0, F - .0021, .046), root, steel, bevel=.001)
slab("hatch_frame", (XL - .050, XL + .003, XR - .003, XR + .050), (Z0 - .050, Z0 + .003, ZT - .003, ZT + .050), F - .018, F + .034, root, steel, holes=[(1, 1)], bevel=.003, seg=3)
prism("sill", rounded_rect(OW + .10, .030, .006, 4), -.110, 0, root, bright, bevel=.003, seg=3, loc=(X, F - .0182, Z0 - .0150))
# doors: each covers half, they pass behind the casing's front
G, T = .0025, .016; hh = OHH / 2 - G
for n, z, y in (("top", Z0 + OHH / 2 + G + hh / 2, F + .057), ("bottom", Z0 + hh / 2, F + .057)):
    pv = empty(f"door_{n}", root, (X, y, z))
    box(f"panel_{n}", (OW + .030, T, hh), (0, 0, 0), root, steel, bevel=.002, grain="x", parent=pv)
    e = -1 if n == "top" else 1
    box(f"lip_{n}", (OW - .020, .0120, .022), (0, -T / 2 - .0062, e * (hh / 2 - .020)), root, bright, bevel=.003, seg=3, parent=pv)
# cabin
CY0, CY1, CX = F + .067, D / 2 - .050, OW / 2 + .012
box("cabin_floor", (2 * CX, CY1 - CY0, .012), (X, (CY0 + CY1) / 2, Z0 - .0062), root, inner, bevel=0)
box("cabin_top", (2 * CX, CY1 - CY0, .012), (X, (CY0 + CY1) / 2, ZT + .0062), root, inner, bevel=0)
box("cabin_back", (2 * CX, .010, OHH), (X, CY1 - .005, Z0 + OHH / 2), root, inner, bevel=0)
for s, n in ((-1, "left"), (1, "right")):
    box(f"cabin_{n}", (.010, CY1 - CY0 - .0104, OHH), (X + s * (CX - .005), (CY0 + CY1) / 2 - .0052, Z0 + OHH / 2), root, inner, bevel=0)
    box(f"shelf_rail_{n}", (.012, CY1 - CY0 - .06, .010), (X + s * (CX - .0162), (CY0 + CY1) / 2 - .01, Z0 + .360), root, bright, bevel=.001)
box("shelf", (2 * CX - .024, CY1 - CY0 - .04, .010), (X, (CY0 + CY1) / 2 - .005, Z0 + .3706), root, bright, bevel=.002)
# call panel: a floor display and two buttons
PX, PZ = W / 2 - .078, 1.34
prism("panel", rounded_rect(.074, .260, .010, 6), F - .0080, F - .0002, root, steel, bevel=.002, seg=3, loc=(PX, 0, PZ))
prism("display", rounded_rect(.046, .040, .005, 4), F - .0092, F - .0078, root, black, loc=(PX, 0, PZ + .080))
prism("display_arrow", [(-.009, -.007), (.009, -.007), (0, .009)], F - .0099, F - .0090, root, lit, loc=(PX, 0, PZ + .080))
for z, n in ((.005, "up"), (-.060, "down")):
    rod(f"button_ring_{n}", .0175, .0030, (PX, F - .0094, PZ + z), root, bright, 32, bev=.0008, axis="y")
    rod(f"button_{n}", .0130, .0036, (PX, F - .0118, PZ + z), root, black, 32, bev=.0008, axis="y")
    k = 1 if n == "up" else -1; tri = [(-.0055, -k * .0035), (.0055, -k * .0035), (0, k * .0055)]
    prism(f"button_arrow_{n}", tri, F - .0143, F - .0133, root, lit, loc=(PX, 0, PZ + z))
finish(a, {
    "02_closeup_hatch": dict(direction=(-.45, -1, .3), box=((-.40, -.55, .80), (.42, -.4, 1.70)), lens=60),
    "03_closeup_panel": dict(direction=(-.4, -1, .15), box=((.28, -.5, 1.18), (.45, -.4, 1.50)), lens=80),
}, hero=(-.60, -1, .22))
