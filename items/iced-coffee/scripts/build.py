"""A tall glass of iced coffee: milk below, coffee above, ice at the top and a black straw."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from dishes import *

a = args()
root = start("iced-coffee")
H = .142; r0, r1 = .0295, .0360; glass(root, "glass", r0, r1, H); R = lambda q: r0 - .0026 + (r1 - r0) * (q - .010) / (H - .011); zt = .118
turned("coffee", [(0, .0066), (r0 - .0078, .0066), (R(.011), .011)] + [(R(.011 + (zt - .011) * i / 12), .011 + (zt - .011) * i / 12) for i in range(1, 13)] + [(R(zt) - .0014, zt - .0008), (0, zt - .0008)], root, mat("coffee_milk", "#ffffff", .50, tex="coffee_milk.jpg"), 96)
ic = mat("ice_clear", "#c3d6da", .06, alpha=.24)
for i, (x, y, z, rx, rz, s) in enumerate(((-.0145, -.0070, zt - .0010, .35, .5, .0215), (.0125, .0130, zt + .0005, -.30, 1.2, .0205), (.0135, -.0135, zt - .0030, .25, 2.0, .0190))): bm = bmesh.new(); bm_lump(bm, (s, s * .94, s * .9), Matrix.Translation((x, y, z)) @ Matrix.Rotation(rz, 4, "Z") @ Matrix.Rotation(rx, 4, "X"), .12, .0004, 90, 9, i); from_bm(f"ice_{i+1}", bm, root, ic, smooth=180, uv=.05)
E = empty("straw_lift", root); straw(root, mat("straw_black", "#232324", .45), (-.019, .012, .0150), (0, .025, .2000), .0036, E)
finish(a, {"02_closeup_ice": dict(direction=(-.3, -1, .6), box=((-.037, -.037, .095), (.037, .037, .150)), lens=70),
           "03_closeup_streaks": dict(direction=(-.4, -1, .15), box=((-.037, -.037, .02), (.037, .0, .115)), lens=70)}, hero=(-.45, -1, .35))
