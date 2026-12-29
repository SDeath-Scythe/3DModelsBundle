"""A 2.4 m wide section of dark granite steps: four steps up to a platform .80 m high, which makes the fifth step. The back is on y = 0 and the steps come forward. It repeats sideways."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("entrance-steps")
W, N, R, G = 2.40, 5, .16, .32                    # five risers, four treads
s, st = granite(), mat("strip_grip", "#8c9196", .7)
D = (N - 1) * G
poly = [(0, 0)] + [p for i in range(N - 1) for p in ((-D + i * G + .012, i * R - .03 if i else 0), (-D + i * G + .012, (i + 1) * R - .03))] + [(0, (N - 1) * R - .03)]
poly = [p for i, p in enumerate(poly) if i == 0 or p != poly[i - 1]]
prism("body", poly, -W / 2, W / 2, root, s, plane="yz", uv=1.0)
for i in range(N - 1):
    y0 = -D + i * G - .012; y1 = -D + (i + 1) * G + .012 if i < N - 2 else .012; z = (i + 1) * R
    o = box(f"tread_{i+1}", (W, y1 - y0, .030), (0, (y0 + y1) / 2, z - .015), root, s, bevel=0)
    for l in o.data.uv_layers[0].data: l.uv = (l.uv[0] + .37 * i, l.uv[1] + .19 * i)
    box(f"grip_{i+1}", (W, .030, .004), (0, y0 + .055, z + .0012), root, st, bevel=0)

finish(a, {
    "02_closeup_treads": dict(direction=(-.8, -1, .5), box=((-1.2, -1.3, 0), (-.5, -.6, .5)), lens=60),
    "03_side": dict(direction=(-1, -.25, .15), lens=60),
}, hero=(-.7, -1, .5))
