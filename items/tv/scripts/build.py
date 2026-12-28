"""43 inch television on a flat wall bracket. Back of the bracket on y = 0, origin at the bottom middle of the screen."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, H = .966, .562
T, BZ = .012, .008                      # thin edge depth, bezel width
YB = -.048                              # back of the thin panel

a = args()
root = start("tv")
black = mat("plastic_black", "#151515", .38)
back = mat("plastic_dark", "#232425", .55)
screen = mat("screen", "#07080a", .08, coat=.6)
steel = mat("metal_dark", "#3a3b3d", .4, metal=.9)
led = mat("light_standby", "#b5281f", .3, emit="#ff3b2a", estr=1.2)

prism("panel_frame", rounded_rect(W, H, .006, 5, (0, H / 2)), YB - T, YB, root, black, bevel=.0014, smooth=40)
box("screen", (W - 2 * BZ, .0012, H - 2 * BZ - .010), (0, YB - T - .0002, H / 2 + .005), root, screen, bevel=.0004)
box("chin", (.070, .010, .009), (0, YB - T / 2 - .001, -.0040), root, black, bevel=.002)
cyl("standby_light", .0016, -.0012, (.020, YB - T / 2 - .0055, -.0050), root, led, 12, axis="y")
# electronics housing on the back
rings = []
for y, g, r in ((YB - .0002, .0, .02), (YB + .006, .004, .02), (YB + .028, .030, .03), (YB + .030, .034, .03)):
    rings.append([Vector((x, y, z)) for x, z in rounded_rect(.76 - 2 * g, .36 - 2 * g, r, 5, (0, .22))])
loft("housing", rings, root, back, smooth=30)
bm = bmesh.new()
for i in range(22): bm_box(bm, (.022, .002, .004), (-.33 + i * .0314, YB + .0302, .345), bevel=.0006, seg=1)
from_bm("housing_vents", bm, root, black)
for sx, s in ((-1, "left"), (1, "right")):
    box(f"bracket_arm_{s}", (.028, .008, .30), (sx * .10, YB + .0345, .22), root, steel, bevel=.0012)
box("bracket_plate", (.30, .0095, .16), (0, -.0049, .22), root, steel, bevel=.0012)

finish(a, {
    "02_closeup_corner": dict(direction=(-.6, -1, .3), box=((-.49, -.065, .38), (-.28, 0, .57)), lens=75),
    "03_back": dict(direction=(.5, 1, .25), box=((-.48, -.06, 0), (.48, 0, .57)), lens=60),
}, hero=(-.45, -1, .12), lift=1.2)
