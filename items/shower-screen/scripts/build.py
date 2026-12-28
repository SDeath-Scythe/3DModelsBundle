"""Shower screen: one fixed glass panel and one sliding glass door, chrome posts, rail and rollers. Stands on the front edge of the shower tray."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, H = 1.20, 1.90
G = .008                                # glass thickness

a = args()
root = start("shower-screen")
glass = mat("glass_clear", "#a9c9c2", .03, alpha=.09)
chrome = mat("metal_chrome", "#dfe1e3", .07, metal=1)
seal = mat("rubber_clear", "#dfe5e4", .4, alpha=.6)

for sx, s in ((-1, "left"), (1, "right")):
    prism(f"post_{s}", rounded_rect(.022, .036, .004, 4), 0, H + .024, root, chrome, plane="xy", bevel=.001, loc=(sx * (W / 2 - .011), 0, 0))
bm = bmesh.new(); bm_cyl(bm, .0125, -(W / 2 - .0225), W / 2 - .0225, 32, axis="x")
from_bm("top_rail", bm, root, chrome, loc=(0, 0, H - .020))
box("bottom_guide", (W - .045, .030, .010), (0, 0, .0050), root, chrome, bevel=.0015)
def pane(n, x0, x1, z0, z1, y, p=None):
    box(f"{n}_glass", (x1 - x0, G, z1 - z0), ((x0 + x1) / 2, y, (z0 + z1) / 2), root, glass, bevel=.0008, seg=1, parent=p)
FX = .06
pane("fixed", -(W / 2 - .0230), FX, .0105, H - .034, .0080)
for i, x in enumerate((-.45, -.10)):
    lathe(f"fixed_clamp_{i+1}", [(0, -.013), (.017, -.013), (.018, -.011), (.018, -.0045), (0, -.0045)], root, chrome, 32, axis="y", loc=(x, .0100, H - .064))
dr = empty("door", root, (.30, -.0155, 0))
pane("door", -.285, .270, .0125, H - .058, 0, dr)
for i, x in enumerate((-.20, .185)):
    lathe(f"roller_{i+1}", [(0, -.0060), (.0228, -.0060), (.0232, -.0050), (.0220, -.0020), (.0220, .0020), (.0232, .0050), (.0228, .0060), (0, .0060)], root, chrome, 40, axis="y", loc=(x, .0155, H + .0147), parent=dr)
    lathe(f"roller_axle_{i+1}", [(0, -.0110), (.0100, -.0110), (.0105, -.0100), (.0105, -.0082), (.0050, -.0080), (.0050, .0092), (0, .0092)], root, chrome, 24, axis="y", loc=(x, 0, H + .0147), parent=dr)
    box(f"roller_plate_{i+1}", (.030, .0040, .150), (x, -.0062, H - .0440), root, chrome, bevel=.001, parent=dr)
bm = bmesh.new(); bm_cyl(bm, .0075, -.17, .17, 24, bev=.002)
from_bm("door_handle", bm, root, chrome, loc=(-.225, -.040, 1.02), parent=dr)
for z, s in ((-.12, "low"), (.12, "high")): cyl(f"door_handle_post_{s}", .005, -.031, (-.225, -.0045, 1.02 + z), root, chrome, 16, axis="y", parent=dr)
box("door_seal", (.006, .012, H - .080), (.2735, 0, (H - .046) / 2), root, seal, bevel=.0015, parent=dr)

finish(a, {
    "02_closeup_rollers": dict(direction=(-.4, -1, .2), box=((.05, -.05, 1.72), (.55, .02, 1.91)), lens=70),
    "03_handle": dict(direction=(-.7, -1, .15), box=((-.02, -.06, .8), (.2, .02, 1.25)), lens=70),
}, hero=(-.55, -1, .18))
