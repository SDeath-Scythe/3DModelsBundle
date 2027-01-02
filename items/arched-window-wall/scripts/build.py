"""A limewashed wall section, 2.4 m wide, with a large arched window almost down to the floor. Its deep surround and its bars are white."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("arched-window-wall")
A, B, S, F = .97, 1.05, 1.70, .10
lime_wall(2.40, root, arches=[arch_pts(B, F, S)])
w = plaster()
arch_band("surround", A, B + .002, F, S, -.014, .134, root, w)
box("surround_foot", (2 * A + .002, .1476, .050), (0, .060, F + .0252), root, w, bevel=0)
box("sill", (2 * B + .03, .175, .022), (0, .0595, F - .0112 + .0001), root, stone(), bevel=.003)
f = mat("frame_white", "#f4f2ec", .40, coat=.15); y0, y1 = .050, .095; b = .045; G = F + .0502; a2 = A - b
arch_band("frame", a2, A + .001, G, S, y0, y1, root, f)
box("frame_foot", (2 * a2 + .002, y1 - y0 - .0008, b), (0, (y0 + y1) / 2, G + b / 2 + .0003), root, f, bevel=0)
H = 2.16; box("bar_cross", (2 * math.sqrt(a2 ** 2 - (H - S) ** 2) + .016, y1 - y0 - .0016, b), (0, (y0 + y1) / 2, H), root, f, bevel=.002)
X = (-.50, .24)                                                                          # the bars stand as in the picture: one narrow pane, one wide, one middle
for i, x in enumerate(X): box(f"bar_{i+1}", (b, y1 - y0 - .0024, H - G - b * 1.5 + .004), (x, (y0 + y1) / 2, (G + b + H - b / 2) / 2), root, f, bevel=.002)
prism("glass", arch_pts(a2 + .006, G + b - .006, S), .068, .078, root, clear(), plane="xz", uv=1.2)
finish(a, {"02_closeup_bars": dict(direction=(-.6, -1, .1), box=((-1.1, 0, 1.75), (-.1, .1, 2.75)), lens=65),
           "03_closeup_sill": dict(direction=(-.7, -1, .45), box=((-1.15, 0, 0), (-.4, .12, .55)), lens=65)}, hero=(-.5, -1, .08))
