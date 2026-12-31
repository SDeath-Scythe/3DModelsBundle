"""Outside wall section, 4.8 m wide and two floors high: a block of dark stacked stone with three tall window slits. The wall line is y = 0 and the block stands out from it."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("facade-slits")
W, H, P = 4.80, 2 * FL, .14                       # P = how far the block stands out
SW, Z0, Z1 = .46, .75, 5.65
slits = [(c - SW / 2, c + SW / 2, Z0, Z1) for c in (-1.05, 0, 1.05)]
wall("block", W, H, root, ledger(), slits, y0=-P)
for i, (x0, x1, z0, z1) in enumerate(slits):
    window(f"slit_{i+1}", x0, x1, z0, z1, root, 1, 4, y=.02, b=.04)
    box(f"sill_{i+1}", (SW + .12, .27, .05), ((x0 + x1) / 2, -P + .035, z0 - .010), root, white(), bevel=.006)

finish(a, {
    "02_closeup_slits": dict(direction=(-.5, -1, .15), box=((-1.4, -.2, .5), (.4, .2, 2.2)), lens=60),
    "03_top_of_slits": dict(direction=(.5, -1, -.25), box=((-1.4, -.2, 4.6), (1.4, .2, 6.0)), lens=60),
}, hero=(-.6, -1, .15))
