"""A square column in polished dark granite, 1 m wide and 3.4 m high, clad in slabs with fine joints."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("granite-column")
W, H, J, K = 1.00, 3.40, .006, .030               # joint, slab thickness
s = granite()
box("core", (W - 2 * K + .004, W - 2 * K + .004, H - .004), (0, 0, H / 2), root, dark(), bevel=0)
zs = [-J / 2, .30, 1.85, H + J / 2]
for k, (z0, z1) in enumerate(zip(zs, zs[1:])):
    h = z1 - z0 - J
    for n, (dx, dy) in enumerate(((0, -1), (1, 0), (0, 1), (-1, 0))):
        w = W if dx == 0 else W - 2 * K - .001
        size = (w, K, h) if dx == 0 else (K, w, h)
        o = box(f"slab_{k+1}_{'front right back left'.split()[n]}", size, (dx * (W - K) / 2, dy * (W - K) / 2, z0 + J / 2 + h / 2), root, s, bevel=.002)
        for l in o.data.uv_layers[0].data: l.uv = (l.uv[0] + .23 * n + .11 * k, l.uv[1] + .37 * k)

finish(a, {
    "02_closeup_joint": dict(direction=(-.7, -1, .3), box=((-.5, -.5, 1.6), (0, -.2, 2.1)), lens=65),
    "03_foot": dict(direction=(-.7, -1, .4), box=((-.5, -.5, 0), (.3, 0, .6)), lens=65),
})
