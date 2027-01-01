"""The back wall of a bar: a low walnut cabinet with a marble top, and two lit glass shelves for bottles in front of a dark mirror. 2.40 x 0.38 m, 2.25 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from bar import *
a = args()
root = start("back-bar")
wd, br, mb = walnut(), brass(), mat("marble_cream", "#ffffff", .24, tex="marble_cream.jpg", coat=.3); seam = mat("seam_dark", "#1c1613", .7)
mr = mat("mirror_smoked", "#6d6a66", .06, metal=1); gl = mat("glass_shelf", "#dcebe8", .05, alpha=.34, coat=.6); lt = mat("light_warm", "#ffe2b0", .5, emit="#ffc774", estr=5)
W, D, H, C = 2.40, .38, 2.25, .92
box("plinth", (W - .04, D - .06, .0800), (0, -D / 2 + .030, .0400), root, seam, bevel=0)
box("carcass", (W - .004, D - .026, C - .1210), (0, -(D - .026) / 2 - .0002, .0804 + (C - .1210) / 2), root, wd, bevel=.001)
for i in range(4):
    x = -W / 2 + .6 * (i + .5); box(f"door_{i+1}", (.592, .020, C - .1310), (x, -D + .0150, .0850 + (C - .1310) / 2), root, wd, bevel=.002, grain="z")
    s = 1 if i % 2 == 0 else -1; rod(f"pull_{i+1}", .0055, .20, (x + s * .255, -D - .0200, .66), root, br, 16)
    for q in (-1, 1): rod(f"pull_foot_{i+1}_{1 if q < 0 else 2}", .0040, .0250, (x + s * .255, -D - .0075, .66 + q * .075), root, br, 12, axis="y")
box("top", (W + .02, D + .015, .040), (0, -(D + .015) / 2, C - .0200), root, mb, bevel=.004, seg=3, uv=1.4)
Z0 = C + .0004; h = H - .09 - Z0
box("mirror", (W - .0840, .010, h - .0010), (0, -.0262, Z0 + h / 2), root, mr, bevel=0); box("backing", (W - .0840, .0200, h - .0010), (0, -.0102, Z0 + h / 2), root, wd, bevel=0)
for s in (-1, 1): box(f"post_{'left' if s < 0 else 'right'}", (.0410, .300, h - .0004), (s * (W / 2 - .0206), -.1502, Z0 + h / 2), root, wd, bevel=.002, grain="z")
box("beam", (W, .320, .0900), (0, -.1602, H - .0450), root, wd, bevel=.003, grain="x")
box("beam_light", (W - .20, .030, .0060), (0, -.250, H - .0932), root, lt, bevel=.001)
for k, z in ((1, 1.32), (2, 1.72)):
    box(f"shelf_{k}", (W - .0850, .240, .0120), (0, -.1530, z), root, gl, bevel=.001)
    box(f"shelf_edge_{k}", (W - .0850, .0080, .0200), (0, -.2774, z), root, br, bevel=.001); box(f"shelf_light_{k}", (W - .0900, .0060, .0140), (0, -.0350, z + .0210), root, lt, bevel=.001)
    for i, x in enumerate((-.39, .39)): box(f"bracket_{k}_{i+1}", (.016, .200, .0120), (x, -.1330, z - .0124), root, br, bevel=.001)
box("foot_light", (W - .0900, .0060, .0100), (0, -.0350, Z0 + .0060), root, lt, bevel=.001)
finish(a, {"02_shelves": dict(direction=(-.5, -1, .15), box=((-1.2, -.3, 1.2), (-.4, 0, 1.9)), lens=60), "03_cabinet": dict(direction=(.5, -1, .3), box=((.3, -.4, 0), (1.2, 0, 1.0)), lens=60)}, hero=(-.45, -1, .2))
