"""A shop window section, 2.4 m wide and 3.4 m high: blue glass in a silver frame on a granite foot. The outer face is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("shopfront-glass")
W, H, Z = 2.40, 3.40, .30
box("foot", (W, .20, Z), (0, .12, Z / 2), root, granite(), bevel=0)
m, g, B = silver(), blue(), .055
frame("frame", -W / 2, W / 2, Z, H, B, .05, .15, root, m, bevel=.002)
box("bar_middle", (B, .096, H - Z - 2 * B), (0, .10, (H + Z) / 2), root, m, bevel=.002)
box("bar_top", (W - 2 * B, .090, B), (0, .10, 2.60), root, m, bevel=.002)
for i, s in enumerate((-1, 1)):
    a0, a1 = sorted((s * (B / 2 - .005), s * (W / 2 - B + .005)))
    for k, (z0, z1) in enumerate(((Z + B - .005, 2.60 - B / 2 + .005), (2.60 + B / 2 - .005, H - B + .005))):
        box(f"pane_{i+1}_{k+1}", (a1 - a0, .012, z1 - z0), ((a0 + a1) / 2, .10, (z0 + z1) / 2), root, g, bevel=0)

finish(a, {
    "02_closeup_frame": dict(direction=(-.6, -1, .3), box=((-.3, 0, 2.3), (.4, .2, 2.9)), lens=65),
    "03_foot": dict(direction=(-.7, -1, .4), box=((-1.2, 0, 0), (-.4, .2, .6)), lens=65),
}, hero=(-.55, -1, .2))
