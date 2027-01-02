"""One 1.2 m section of the order counter: a front of upright half-round white ribs, a pale stone top, a dark foot strip and open shelves on the staff side."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("order-counter")
W, D, H = 1.20, .70, 1.05; m, o = paint("#ece6da"), oak(); st = mat("stone_grey", "#d9d4ca", .35, tex="marble_cream.jpg"); y0 = -D / 2 + .030
n = 24; P = []
for i in range(n):
    for j in range(8 + (i == n - 1)): t = math.pi * j / 8; P.append((-W / 2 + W / n * (i + .5 - .485 * math.cos(t)), y0 + .0248 * (1 - math.sin(t))))
prism("ribs", P + [(W / 2, y0 + .0700), (-W / 2, y0 + .0700)], .0802, H - .0402, root, m, plane="xy", smooth=40)
box("foot", (W, .0225, .080), (0, y0 + .0588, .040), root, mat("foot_dark", "#4b4742", .7), bevel=0)
for s, k_ in ((-1, "left"), (1, "right")): box(f"side_{k_}", (.022, D - .1302, H - .0404), (s * (W / 2 - .011), y0 + .0703 + (D - .1302) / 2, (H - .0404) / 2), root, o, bevel=.001)
for i, z in enumerate((.090, .400, .720)): box(f"shelf_{i+1}", (W - .0444, D - .1400, .022), (0, y0 + .0706 + (D - .1400) / 2, z), root, o, bevel=.001)
box("shelf_foot", (W - .0444, .018, .0785), (0, D / 2 - .100, .0393), root, o, bevel=.001)
box("stone_top", (W, D + .020, .040), (0, -.010, H - .0200), root, st, bevel=.004, uv=1.2)
finish(a, {"02_closeup_ribs": dict(direction=(-.5, -1, .5), box=((-.6, -.38, .78), (-.2, -.1, 1.05)), lens=60),
           "03_staff_side": dict(direction=(.5, 1, .45), box=((-.6, -.1, 0), (.6, .35, 1.05)), lens=50)}, hero=(-.6, -1, .35))
