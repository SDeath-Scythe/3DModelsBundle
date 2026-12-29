"""A wall of blue glass, 3.2 m wide and one floor high, three panes across. Sections stack without a break. The outer face of the glass is just behind y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("glass-curtain-wall")
W, B = 3.20, .055
m, g = dark(), blue()
box("rail_low", (W - .004, .12, B), (0, .06, B / 2), root, m, bevel=0)
box("rail_middle", (W - .004, .12, B), (0, .06, FL / 2), root, m, bevel=0)
xs = [-W / 2 + B / 2, -W / 6, W / 6, W / 2 - B / 2]
for i, x in enumerate(xs): box(f"post_{i+1}", (B, .15, FL), (x, .055, FL / 2), root, m, bevel=0)
for i in range(3):
    for k in range(2):
        a0, a1 = xs[i] + B / 2 - .005, xs[i + 1] - B / 2 + .005
        z0, z1 = (B - .005, FL / 2 - B / 2 + .005) if k == 0 else (FL / 2 + B / 2 - .005, FL + .005)
        box(f"pane_{i+1}_{k+1}", (a1 - a0, .024, z1 - z0), ((a0 + a1) / 2, .030, (z0 + z1) / 2), root, g, bevel=0)

finish(a, {
    "02_closeup_bars": dict(direction=(-.6, -1, .3), box=((-.9, -.05, 1.2), (.1, .1, 2.0)), lens=65),
    "03_from_below": dict(direction=(.4, -1, -.5), lens=60),
}, hero=(-.55, -1, .2), lift=1.6)
