"""A white outside wall section, 2.4 m wide and one floor high, with fine shadow lines that divide the plaster into large fields."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("outside-wall")
W, H, T, G, D = 2.40, RISE, .24, .016, .014
box("wall_core", (W, T - D, H), (0, D + (T - D) / 2, H / 2), root, mat("render_shadow", "#a9a59c", .9), bevel=0, uv=1.2)
for i, x in enumerate((-.6, .6)):
    for k in range(3):
        h = H / 3; box(f"field_{'left' if i == 0 else 'right'}_{k+1}", (1.20 - G, D + .0100, h - G), (x, (D + .0100) / 2, h * (k + .5)), root, white(), bevel=.003, uv=1.2)
finish(a, {"02_closeup_joint": dict(direction=(-.8, -1, .3), box=((-.25, -.01, 1.15), (.25, .02, 1.65)), lens=70),
           "03_closeup_edge": dict(direction=(-.9, -1, .5), box=((-1.2, 0, 3.7), (-.7, .24, 4.2)), lens=70)}, hero=(-.65, -1, .18))
