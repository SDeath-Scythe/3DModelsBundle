"""A silver railing for a terrace edge, 2.4 m long and 1 m high, with thin upright bars. Stands on z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("terrace-railing")
W, H = 2.40, 1.00
m = silver()
for i, x in enumerate((-W / 2 + .06, 0, W / 2 - .06)):
    cyl(f"post_{i+1}", .021, H - .05, (x, 0, .005), root, m, 20)
    cyl(f"post_foot_{i+1}", .045, .010, (x, 0, 0), root, m, 28, bev=.003)
cyl("rail_top", .025, W, (-W / 2, 0, H - .025), root, m, 24, axis="x")
cyl("rail_low", .013, W, (-W / 2, 0, .12), root, m, 16, axis="x")
n = 0
for s in (-1, 1):
    for i in range(1, 10): n += 1; cyl(f"bar_{n}", .007, H - .165, (s * (W / 2 - .06) * i / 10, 0, .120), root, m, 10)

finish(a, {
    "02_closeup_top": dict(direction=(-.5, -1, .4), box=((-.3, -.05, .7), (.3, .05, 1.0)), lens=65),
    "03_foot": dict(direction=(-.6, -1, .5), box=((-1.2, -.05, 0), (-.8, .05, .3)), lens=65),
})
