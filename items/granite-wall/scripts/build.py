"""A wall section clad in polished dark granite slabs, 1.2 m wide and 3.4 m high. The stone face is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("granite-wall")
W, H, K, J = 1.20, 3.40, .025, .006
s = granite()
box("backing", (W, T - K + .002, H), (0, (T + K) / 2 - .001, H / 2), root, dark(), bevel=0)
zs = [0, .85, 1.70, 2.55, H]
for k, (z0, z1) in enumerate(zip(zs, zs[1:])):
    o = box(f"slab_{k+1}", (W - J, K, z1 - z0 - J), (0, K / 2, (z0 + z1) / 2), root, s, bevel=.002)
    for l in o.data.uv_layers[0].data: l.uv = (l.uv[0] + .31 * k, l.uv[1] + .57 * k)

finish(a, {
    "02_closeup_joint": dict(direction=(-.6, -1, .3), box=((-.6, 0, 1.4), (0, .1, 2.0)), lens=65),
    "03_edge": dict(direction=(-1, -.8, .3), box=((-.6, 0, 2.6), (0, .25, 3.4)), lens=65),
}, hero=(-.55, -1, .2))
