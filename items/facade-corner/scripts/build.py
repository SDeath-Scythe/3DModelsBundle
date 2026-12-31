"""White corner blocks that wrap round the outer corner of a building, one floor high. The corner of the walls is at x = 0, y = 0: one wall runs to -X and faces -Y, the other runs to +Y and faces +X. Sections stack."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("facade-corner")
N, T0, GAP = 8, .055, .022                         # blocks on a floor, how far they stand out, the joint between them
P = FL / N
for i in range(N):                                # long on one side, then long on the other
    a1, b1 = (.62, .18) if i % 2 else (.38, .30)                   # the short legs keep clear of a window close to the corner
    prism(f"block_{i+1}", [(-a1, -T0), (T0, -T0), (T0, b1), (-.012, b1), (-.012, .012), (-a1, .012)], P * i + GAP / 2, P * (i + 1) - GAP / 2, root, white(), plane="xy", bevel=.012, seg=1, uv=1.2)

finish(a, {
    "02_closeup_blocks": dict(direction=(.8, -1, .3), box=((-.6, -.1, 1.2), (.1, .6, 2.1)), lens=65),
    "03_from_below": dict(direction=(.7, -1, -.4), lens=60),
}, hero=(.8, -1, .25), lift=4)
