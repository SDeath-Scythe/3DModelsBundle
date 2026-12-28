"""Corridor ceiling section, 1.8 x 2.4 m, with a shallow raised middle. The lowest face is z = 0 and it goes up from there."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, L = 1.80, 2.40
BAND, UP, T = .30, .060, .012           # side bands, height of the raised middle, board thickness

a = args()
root = start("ceiling-corridor")
white = mat("paint_ceiling", "#f3f1ec", .9, normal="paint_n.jpg", nstr=.12)
trim = mat("plaster_trim", "#f6f4ef", .7)
for sx, s in ((-1, "left"), (1, "right")):
    box(f"band_{s}", (BAND, L, T), (sx * (W - BAND) / 2, 0, T / 2), root, white, bevel=0, uv=.4)
    box(f"side_{s}", (T, L, UP - .0006), (sx * (W / 2 - BAND + T / 2), 0, T + .0003 + (UP - .0006) / 2), root, white, bevel=0, uv=.4)
    x = sx * (W / 2 - BAND - .0004)
    prism(f"trim_{s}", [(x, .0004), (x, .030), (x - sx * .006, .030), (x - sx * .010, .024), (x - sx * .010, .012), (x - sx * .020, .006), (x - sx * .020, .0004)][::sx], -L / 2, L / 2, root, trim, bevel=0)
box("middle", (W - 2 * BAND + 2 * T, L, T), (0, 0, T + UP + T / 2), root, white, bevel=0, uv=.4)

finish(a, {
    "02_closeup_trim": dict(direction=(-.6, -1, -.8), box=((.35, -1.2, 0), (.9, -.8, .08)), lens=60),
    "03_edge": dict(direction=(-.3, -1, -.25), box=((-.9, -1.2, 0), (.9, -1.1, .085)), lens=60),
}, hero=(-.5, -1, -.55), lift=2.2)
