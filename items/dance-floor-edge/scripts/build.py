"""The sloping edge of the dance floor, 1.2 m long and 0.12 m wide, so nobody trips over the side. 24 mm high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from party import *
a = args()
root = start("dance-floor-edge")
al = mat("metal_aluminium", "#c5c8cb", .35, metal=1); L = 1.20
prism("ramp", [(0, 0), (-.120, 0), (-.120, .0025), (-.012, .0232), (0, .0232)], -L / 2, L / 2, root, al, plane="yz", bevel=.0005)
bm = bmesh.new()
for i in range(7): u = i / 6; y = -.104 + .084 * u; z = .0025 + .0207 * (y + .120) / .108; bm_box(bm, (L - .004, .0040, .0016), (0, y, z + .0006), .0004, 1)
from_bm("grip", bm, root, mat("rubber_black", "#23211f", .75))
finish(a, {"02_side": dict(direction=(-1, -.8, .5), box=((-.62, -.13, 0), (-.4, .01, .03)), lens=75)}, hero=(-.6, -1, .6))
