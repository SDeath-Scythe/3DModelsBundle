"""A white partition, 2.4 m wide, with five round openings of different sizes that you can look through."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("porthole-wall")
from facade import wall, cut
C = [(-.52, 1.55, .44), (.50, 2.28, .34), (.56, 1.22, .24), (-.62, 2.66, .20), (.08, .74, .16)]                      # (x, height, radius)
ob = wall("wall", 2.40, WALL_H, root, plaster(), y0=0, y1=.16, uv=2.4)
cut(ob, [[(x + r * math.cos(t), z + r * math.sin(t)) for t in [2 * math.pi * i / 64 for i in range(64)]] for x, z, r in C], -.05, .21)
for i, (x, z, r) in enumerate(C):
    P = [(r - .014, -.010), (r + .001, -.010), (r + .001, .170), (r - .014, .170), (r - .014, -.010)]
    turned(f"rim_{i+1}", P, root, oak(), 64, (x, 0, z), "y", reps=(max(1, round(2 * math.pi * r / .9)), .45), swap=True)
finish(a, {"02_closeup_rim": dict(direction=(-.7, -1, .15), box=((-1.0, 0, 1.1), (-.1, .16, 2.0)), lens=65),
           "03_through_the_openings": dict(direction=(.5, -1, .05), box=((-1.1, 0, .5), (1.1, .16, 2.9)), lens=55)}, hero=(-.5, -1, .08))
