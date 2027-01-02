"""The flat place where a ramp turns round, in dark granite: 2.64 m wide, 1.50 m deep and 0.40 m high, with a kerb on three sides. Both lanes of the ramp meet it on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from ramp import *

a = args()
root = start("ramp-landing")
s = granite(); w, d = 2 * W, 1.50
box("body", (w, d, RISE - .030), (0, d / 2, (RISE - .030) / 2), root, s, bevel=0)
for i in range(3):
    o = box(f"top_{i+1}", (w / 3 - .005, d, .030), (-w / 3 + w / 3 * i, d / 2, RISE - .015), root, s, bevel=.002)
    for l in o.data.uv_layers[0].data: l.uv = (l.uv[0] + .37 * i, l.uv[1] + .21 * i)
box("kerb_back", (w, KERB, .082), (0, d - KERB / 2, RISE + .039), root, s, bevel=.003)
for i, x in enumerate((-1, 1), 1): box(f"kerb_{i}", (KERB, d - KERB - .002, .082), (x * (w / 2 - KERB / 2), (d - KERB) / 2, RISE + .039), root, s, bevel=.003)
finish(a, {"02_kerb": dict(direction=(-.7, -1, .8), box=((-1.32, .8, .3), (-.6, 1.5, .5)), lens=60)}, hero=(-.7, -1, .8))
