"""One floor-to-ceiling pane of blue-tinted glass, 1.6 m wide, on a low white sill. A thin black joint closes each side."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("front-glass")
W, S, H = 1.60, .40, 3.40
box("sill", (W, .20, S), (0, .10, S / 2), root, white(), bevel=0, uv=1.2)
box("sill_cap", (W, .212, .012), (0, .094, S + .0062), root, steel(), bevel=0)
for z, n in ((S + .0123 + .020, "low"), (H - .020, "high")):
    for y, s in ((.040, "front"), (.076, "back")): box(f"channel_{n}_{s}", (W - .0104, .0158, .040), (0, y + (.0019 if s == "front" else -.0019), z), root, black(), bevel=.001)
box("glass", (W - .010, .016, H - S - .016), (0, .058, (S + .0125 + H - .0015) / 2), root, tint(), bevel=0)
for s, n in ((-1, "left"), (1, "right")): box(f"joint_{n}", (.0048, .020, H - S - .0126), (s * (W / 2 - .0025), .058, (S + H + .0126) / 2), root, black(), bevel=0)
finish(a, {"02_closeup_sill": dict(direction=(-.8, -1, .5), box=((-.82, 0, .28), (-.4, .2, .62)), lens=70),
           "03_closeup_top": dict(direction=(-.8, -1, .1), box=((-.82, 0, 3.1), (-.4, .2, 3.4)), lens=70)}, hero=(-.5, -1, .15))
