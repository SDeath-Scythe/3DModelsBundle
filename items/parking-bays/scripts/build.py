"""Three parking places side by side on asphalt, 7.5 m wide and 5.4 m deep. The surface is z = 0. It repeats along x, and two rows can stand back to back."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *

a = args()
root = start("parking-bays")
W, D, L = 3.75, 2.7, .05
xs = [-W, -W + L, -1.25 - L, -1.25 + L, 1.25 - L, 1.25 + L, W - L, W]; ys = [-D, -D + .3, D - .15, D - .05, D]
def pick(x, y):
    if D - .15 < y < D - .05: return "lines"
    return "lines" if y > -D + .3 and y < D - .05 and (abs(abs(x) - 1.25) < L or abs(x) > W - L) else "asphalt"
ground(xs, ys, pick, root, {"asphalt": (asphalt(), 4), "lines": (paint(), 2)}, .05)

finish(a, {
    "02_closeup_line": dict(direction=(-.6, -1, .6), box=((-1.8, 1.8, 0), (-.6, 2.7, 0)), lens=65),
    "03_from_above": dict(direction=(0, -.05, 1), lens=60),
}, hero=(-.6, -1, .7))
