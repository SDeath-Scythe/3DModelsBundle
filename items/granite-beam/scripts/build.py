"""A polished dark granite band, 2.4 m long, .80 m high and 1 m deep. It lies on the columns over an entrance, and it also works as the foot of a wall. The outer face is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("granite-beam")
W, H, D, K, J = 2.40, .80, 1.00, .030, .006
s = granite()
box("core", (W, D - 2 * K + .004, H - .004), (0, D / 2, H / 2), root, s, bevel=0)
for i in range(2):
    x = -W / 4 + i * W / 2; w = W / 2 - J
    parts = (("front", (w, K, H), (x, K / 2, H / 2)), ("back", (w, K, H), (x, D - K / 2, H / 2)),
             ("under", (w, D - 2 * K - .002, .012), (x, D / 2, .0045)), ("top", (w, D - 2 * K - .002, .012), (x, D / 2, H - .0045)))
    for n, (q, size, c) in enumerate(parts):
        o = box(f"slab_{q}_{i+1}", size, c, root, s, bevel=.002)
        for l in o.data.uv_layers[0].data: l.uv = (l.uv[0] + .29 * n + .41 * i, l.uv[1] + .17 * n)

finish(a, {
    "02_closeup_joint": dict(direction=(-.6, -1, .4), box=((-.3, 0, .4), (.3, .2, .8)), lens=65),
    "03_from_below": dict(direction=(-.6, -1, -.6), lens=60),
}, hero=(-.65, -1, .4), lift=1.6)
