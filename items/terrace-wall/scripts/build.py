"""A low pale stone wall that closes the side of the raised terrace, 1.2 m long, with a capping."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("terrace-wall")
W, H, T = 1.20, 1.05, .20
box("wall", (W, T, H - .0302), (0, T / 2, (H - .0302) / 2), root, stone(), bevel=0, uv=1.2)
box("capping", (W, T + .024, .030), (0, T / 2, H - .015), root, stone(), bevel=.003)
for x, n in ((-W / 2 + .4, "left"), (W / 2 - .4, "right")): box(f"stone_joint_{n}", (.004, .003, H - .0310), (x, -.0005, (H - .0310) / 2), root, grout(), bevel=0)
box("foot_line", (W, .003, .004), (0, -.0006, .1500), root, grout(), bevel=0)
finish(a, {"02_closeup_cap": dict(direction=(-.8, -1, .5), box=((-.6, 0, .85), (-.2, .2, 1.05)), lens=70),
           "03_closeup_joint": dict(direction=(-.6, -1, .2), box=((-.4, 0, .05), (0, .1, .35)), lens=70)}, hero=(-.6, -1, .35))
