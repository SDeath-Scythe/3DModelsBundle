"""A section of wide white air duct for an open ceiling, 2.4 m long and 50 cm across. It hangs from two steel straps and has a raised joint at one end."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("round-duct")
L, R, C = 2.40, .25, -.45; m = mat("paint_white", "#f1efea", .55); s = steel()
def skin(x0, x1, r0, r1, n=48): return [(r0, x0), (r1, x0), (r1, x1), (r0, x1), (r0, x0)]
lathe("duct", [(R - .004, -L / 2), (R, -L / 2), (R, 0), (R, L / 2), (R - .004, L / 2), (R - .004, 0), (R - .004, -L / 2)], root, m, 56, (0, 0, C), "x", uv=1.2)
for nm, x, w in (("joint", -L / 2, .055), ("seam", 0, .016)):
    lathe(nm, [(R + .0004, x - w / 2), (R + .007, x - w / 2 + .004), (R + .009, x), (R + .007, x + w / 2 - .004), (R + .0004, x + w / 2), (R + .0004, x - w / 2)], root, m, 56, (0, 0, C), "x", uv=1.2)
for i, x in enumerate((-.72, .72)):
    lathe(f"strap_{i+1}", [(R + .0004, x - .0125), (R + .0024, x - .0125), (R + .0024, x + .0125), (R + .0004, x + .0125), (R + .0004, x - .0125)], root, s, 56, (0, 0, C), "x")
    box(f"strap_tab_{i+1}", (.025, .010, .050), (x, 0, C + R + .0265), root, s, bevel=.001)
    rod(f"strap_bolt_{i+1}", .0055, .026, (x, 0, C + R + .034), root, s, 12, .001, "y")
    z0 = C + R + .046; rod(f"drop_rod_{i+1}", .0045, -z0 - .004, (x, 0, (z0 - .004) / 2), root, s, 12)
    cyl(f"ceiling_cup_{i+1}", .020, .012, (x, 0, -.0124), root, s, 20, .002)
finish(a, {"02_closeup_strap": dict(direction=(-.6, -1, -.15), box=((-1.0, -.25, -.55), (-.4, .1, 0)), lens=65),
           "03_open_end": dict(direction=(-1.4, -.8, -.25), box=((-1.2, -.26, -.72), (-.7, .26, -.15)), lens=60)}, hero=(-.9, -1, -.3), lift=3)
