"""A low box on a roof, 5 m wide, with a row of small square openings in the front and a flat lid. It hides a lift motor or tanks."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("roof-box")
W, D, H = 5.00, 2.80, 1.70
O = [(-1.75 + .5 * i - .13, -1.75 + .5 * i + .13, .95, 1.21) for i in range(8)]
wall("wall_front", W, H, root, plaster(), O, y0=-D / 2, y1=-D / 2 + .20)
wall("wall_back", W, H, root, plaster(), y0=D / 2 - .20, y1=D / 2)
for s, x in (("left", -1), ("right", 1)): box(f"wall_{s}", (.20, D - .4, H), (x * (W / 2 - .10), 0, H / 2), root, plaster(), bevel=0, uv=1.2)
box("dark_inside", (W - .4, .02, H), (0, -D / 2 + .211, H / 2), root, dark(), bevel=0)
slab("lid", [-W / 2 - .12, W / 2 + .12], [H, H + .14], -D / 2 - .12, D / 2 + .12, root, white(), bevel=.01, uv=1.2)

finish(a, {
    "02_closeup_openings": dict(direction=(-.5, -1, .2), box=((-2.0, -1.4, .7), (-.2, -1.2, 1.5)), lens=60),
    "03_lid_corner": dict(direction=(-.8, -1, .5), box=((-2.6, -1.5, 1.2), (-1.4, -.6, 1.85)), lens=60),
})
