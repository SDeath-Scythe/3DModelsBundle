"""Outside wall section for the top of a building, 4.8 m wide and 8 m high: a grey block with three tall slits with round tops. It is higher than two floors, so it rises above the roof."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("facade-slits-round")
W, H, P = 4.80, 2 * FL + 1.60, .14
SW, Z0, Z1 = .42, 1.75, 6.55
b = wall("block", W, H, root, ledger(), y0=-P)
C = (-.95, 0, .95)
cut(b, [arch(c - SW / 2, c + SW / 2, Z0, Z1) for c in C], -1, 1); lay(b, -W / 2)
g, m = blue(), dark()
for i, c in enumerate(C):
    o = prism(f"slit_{i+1}_frame", arch(c - SW / 2 - .002, c + SW / 2 + .002, Z0 - .002, Z1 + .002), .02, .09, root, m, uv=1.2)
    cut(o, [arch(c - SW / 2 + .041, c + SW / 2 - .041, Z0 + .041, Z1 - .041)], -1, 1)
    prism(f"slit_{i+1}_glass", arch(c - SW / 2 + .035, c + SW / 2 - .035, Z0 + .035, Z1 - .035), .060, .072, root, g, uv=1.2)
    for k in range(1, 4): box(f"slit_{i+1}_bar_{k}", (SW - .082, .044, .035), (c, .054, Z0 + (Z1 - Z0) * k / 4), root, m, bevel=.003)
slab("cap", [-W / 2, W / 2], [H, H + .10], -P - .06, T + .06, root, white(), bevel=.006, uv=1.2)
slab("foot_band", [-W / 2, W / 2], [0, .16], -P - .07, -P, root, white(), bevel=.006, uv=1.2)

finish(a, {
    "02_closeup_round_tops": dict(direction=(-.5, -1, -.2), box=((-1.3, -.2, 5.4), (1.3, .2, 7.0)), lens=60),
    "03_cap": dict(direction=(-.7, -1, .4), box=((-2.4, -.2, 7.2), (-1.2, .3, 8.1)), lens=60),
}, hero=(-.6, -1, .12))
