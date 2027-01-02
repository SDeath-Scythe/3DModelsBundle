"""A long white table with round ends for twelve, on three pairs of ribbed white drums."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("long-table")
p = paint(); L, D = 3.60, 1.00; o = stadium(L, D, 24)
for n, s in (("left", -1), ("right", 1)):
    half = [(x, y) for x, y in o if x * s > 0]; k = .0008 * s
    half = sorted(half, key=lambda q: math.atan2(q[1], q[0] * s)); top(f"top_{n}", [(k, -D / 2)] + half + [(k, D / 2)] if s > 0 else [(k, -D / 2)] + half + [(k, D / 2)], .700, .745, root, p, bevel=.012, seg=4)
for i, x in enumerate((-1.18, 0, 1.18)):
    for j, y in (("front", -.19), ("back", .19)):
        fluted(f"drum_{i+1}_{j}", .150, .0202, .6998, 22, root, p, depth=.10, c=(x, y)); lathe(f"drum_foot_{i+1}_{j}", [(0, 0), (.138, 0), (.138, .0200), (0, .0200)], root, p, 40, loc=(x, y, 0))
finish(a, {"02_closeup_drums": dict(direction=(-.5, -1, .25), box=((-1.5, -.4, 0), (-.8, .4, .74)), lens=60),
           "03_closeup_end": dict(direction=(-1, -.5, .5), box=((-1.8, -.5, .6), (-1.2, .5, .75)), lens=60)}, hero=(-.7, -1, .45))
