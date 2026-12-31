"""A cream ceiling panel for a covered walk outside, 2.4 m long and 1.4 m deep, with two round lights. The visible face is z = 0 and it goes up from there."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("arcade-soffit")
W, D = 2.40, 1.40
g = mat("lamp_warm", "#ffe6b8", .3, emit="#ffd48a", estr=3)
box("panel", (W, D, .05), (0, 0, .029), root, plaster(), bevel=0, uv=1.2)
for i in range(6): box(f"board_{i+1}", (W, D / 6 - .012, .0052), (0, -D / 2 + D / 6 * (i + .5), .0026), root, plaster(), bevel=0, uv=1.2)
for i, x in enumerate((-.6, .6)):
    lathe(f"light_ring_{i+1}", [(.070, -.006), (.088, -.006), (.092, -.002), (.092, .003), (.070, .003), (.070, -.006)][::-1], root, silver(), 40, loc=(x, 0, 0))
    cyl(f"light_{i+1}", .0705, .004, (x, 0, -.004), root, g, 40)

finish(a, {
    "02_closeup_light": dict(direction=(-.4, -1, -.8), box=((-.75, -.15, -.01), (-.45, .15, .01)), lens=65),
    "03_boards": dict(direction=(-.8, -1, -.4), box=((-1.2, -.7, 0), (-.5, -.1, .05)), lens=65),
}, hero=(-.6, -1, -.6), views={"06_top_down": dict(direction=(0, -.02, -1))}, lift=3.6)
