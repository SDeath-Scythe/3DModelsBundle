"""A raised platform section in dark granite, 2.4 x 2.4 m and .80 m high, with a sawn front edge. The front is on y = 0 and the platform goes back from it. The walking surface is z = .80."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("granite-platform")
W, H, J = 2.40, .80, .005
s = granite()
box("body", (W, W - .040, H - .032), (0, W / 2 + .020, (H - .032) / 2), root, s, bevel=0)
for i in range(2):
    x = -W / 4 + i * W / 2
    o = box(f"front_{i+1}", (W / 2 - J, .030, H - .034), (x, .0145 + .010, (H - .034) / 2), root, s, bevel=.002)
    for l in o.data.uv_layers[0].data: l.uv = (l.uv[0] + .43 * i, l.uv[1])
for i in range(3):
    for j in range(3):
        y0 = 0 if j == 0 else .8 * j + J / 2
        o = box(f"top_{i+1}_{j+1}", (.8 - J, .8 * (j + 1) - J / 2 - y0, .034), (-.8 + .8 * i, (y0 + .8 * (j + 1) - J / 2) / 2, H - .017), root, s, bevel=.002)
        for l in o.data.uv_layers[0].data: l.uv = (l.uv[0] + .37 * i + .13 * j, l.uv[1] + .29 * j)

finish(a, {
    "02_closeup_edge": dict(direction=(-.6, -1, .5), box=((-.5, 0, .4), (.3, .5, .8)), lens=65),
    "03_front": dict(direction=(-.4, -1, .15), box=((-1.2, 0, 0), (1.2, .1, .8)), lens=60),
}, hero=(-.7, -1, .6))
