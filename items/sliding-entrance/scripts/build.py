"""A glass entrance with two sliding doors, 2.4 m wide and 3.4 m high: silver frame, a motor box over the doors, a cream panel and a glass strip on top. The outer face is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("sliding-entrance")
W, H, B, D = 2.40, 3.40, .06, .16
DH = 2.25                                         # door height
m, g = silver(), mat("glass_tint", "#a9c3cf", .03, alpha=.28)
for s, x in (("left", -1), ("right", 1)): box(f"jamb_{s}", (B, D, H), (x * (W / 2 - B / 2), D / 2, H / 2), root, m, bevel=.002)
IN = W / 2 - B
box("head", (2 * IN - .001, D, B), (0, D / 2, H - B / 2), root, m, bevel=.002)
box("motor_box", (2 * IN - .001, D + .06, .16), (0, D / 2, DH + .08), root, m, bevel=.004)
box("panel", (2 * IN - .001, .06, .50), (0, .07, DH + .16 + .25), root, plaster(), bevel=0)
box("rail_upper", (2 * IN - .001, D, B), (0, D / 2, DH + .66 + B / 2), root, m, bevel=.002)
box("glass_top", (2 * IN + .008, .012, H - DH - .66 - 2 * B + .010), (0, .08, (DH + .66 + H) / 2), root, blue(), bevel=0)
box("threshold", (2 * IN - .001, D, .012), (0, D / 2, .006), root, m, bevel=.002)
cyl("sensor", .035, .05, (0, -.0798, DH + .08), root, dark(), 24, bev=.006, axis="y")
FW = IN / 2                                       # two fixed panes behind, two sliding panes in front
def pane(n, x0, x1, y, p=None, z0=.016, z1=DH - .004):
    frame(f"{n}_frame", x0, x1, z0, z1, .045, y - .018, y + .018, root, m, bevel=.002, parent=p)
    box(f"{n}_glass", (x1 - x0 - .080, .010, z1 - z0 - .080), ((x0 + x1) / 2, y, (z0 + z1) / 2), root, g, bevel=0, parent=p)
for s, x in (("left", -1), ("right", 1)):
    pane(f"side_{s}", *sorted((x * (FW - .03), x * (IN + .002))), .115, z0=.010, z1=DH + .002)
    q = empty(f"door_{s}", root, (x * FW / 2, 0, 0))
    pane(f"door_{s}", *sorted((x * (-FW / 2 + .001), x * (FW / 2 + .015))), .045, q)
    for k, yy in enumerate((.013,)): box(f"door_{s}_handle", (.022, .028, .60), (x * (-FW / 2 + .024), yy, 1.05), root, dark(), bevel=.005, parent=q)

finish(a, {
    "02_closeup_motor_box": dict(direction=(-.5, -1, -.15), box=((-.6, -.1, 2.0), (.6, .2, 3.0)), lens=60),
    "03_doors": dict(direction=(-.6, -1, .15), box=((-.6, -.05, .7), (.6, .2, 1.7)), lens=60),
}, hero=(-.55, -1, .2))
