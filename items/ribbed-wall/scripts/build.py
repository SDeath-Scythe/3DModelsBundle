"""A wall section, 2.4 m wide, with cream boards up to 2.7 m. Fine upright grooves divide the boards, and plain limewash is above."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("ribbed-wall")
from facade import wall
W, H, n = 2.40, 2.70, 40; p = W / n; g, d = .0045, .007
wall("wall", W, WALL_H, root, lime(), y0=0, y1=.12, uv=2.4)
P = [(-W / 2, d - .022)]
for i in range(n):                                                                       # the boards with their grooves, seen from above; half a groove at each end
    x = -W / 2 + i * p; P += [(x + g, -.022), (x + p - g, -.022), (x + p, d - .022)]
P += [(W / 2, -.0004), (-W / 2, -.0004)]
cream = mat("panel_cream", "#e6e0d2", .55, coat=.1)
prism("boards", P, .081, H, root, cream, plane="xy", smooth=20, uv=1.2)
box("skirting", (W, .0290, .080), (0, -.0151, .040), root, cream, bevel=0)
box("top_strip", (W, .0270, .018), (0, -.0140, H + .0092), root, cream, bevel=0)
finish(a, {"02_closeup_grooves": dict(direction=(-.8, -1, .25), box=((-1.2, -.01, 2.35), (-.6, .1, 2.85)), lens=70),
           "03_closeup_foot": dict(direction=(-.8, -1, .35), box=((-1.2, -.01, 0), (-.7, .1, .40)), lens=70)}, hero=(-.55, -1, .12))
