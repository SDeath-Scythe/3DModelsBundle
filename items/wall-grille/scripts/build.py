"""A slim air grille, 1.2 m long, for high on a wall or above a window. Three sloping white strips lie in a narrow frame."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("wall-grille")
W, H, D, f = 1.20, .150, .027, .016; m = paint()
slab("frame", [-W / 2 + .0005, -W / 2 + f, W / 2 - f, W / 2 - .0005], [-H / 2, -H / 2 + f, H / 2 - f, H / 2], -D, -.0004, root, m, [(1, 1)], bevel=.002)
p = (H - 2 * f) / 3
for i in range(3):
    z = -H / 2 + f + p * (i + .5); q = rounded_rect(.0032, p * 1.12, .0015, 3); c, s = math.cos(math.radians(-32)), math.sin(math.radians(-32))
    prism(f"strip_{i+1}", [(-.0140 + y * c - t * s, z + y * s + t * c) for y, t in q], -W / 2 + f - .002, W / 2 - f + .002, root, m, plane="yz", smooth=40)
for i, x in enumerate((-.20, .20)): box(f"rib_{i+1}", (.004, .0110, H - 2 * f + .002), (x, -.0062, 0), root, m, bevel=0)
box("dark_back", (W - 2 * f + .004, .0006, H - 2 * f + .004), (0, -.0007, 0), root, mat("inside_dark", "#26262a", .95), bevel=0)
finish(a, {"02_closeup_end": dict(direction=(-.6, -1, .25), box=((-.61, -.02, -.08), (-.36, 0, .08)), lens=75),
           "03_from_below": dict(direction=(.5, -1, -.45), box=((-.25, -.02, -.08), (.25, 0, .08)), lens=70)}, hero=(-.5, -1, .2), lift=2.5)
