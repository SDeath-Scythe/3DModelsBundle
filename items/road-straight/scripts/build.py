"""A 12 m piece of two-lane road, 7.6 m wide: asphalt with worn edge lines, a dashed middle line and a concrete gutter on both sides. The road runs along x and its surface is z = 0. It repeats end to end."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *

a = args()
root = start("road-straight")
L, G, E = 12.0, 3.80, 3.40                        # length, half the width, where the edge lines are
def pick(x, y):
    if abs(y) > 3.55: return "gutters"
    if E - .06 < abs(y) < E + .06 or (abs(y) < .06 and abs(abs(x) - 3) < 1.5): return "lines"
    return "asphalt"
ground([-L / 2, -4.5, -1.5, 1.5, 4.5, L / 2], [-G, -3.55, -E - .06, -E + .06, -.06, .06, E - .06, E + .06, 3.55, G], pick, root, {"asphalt": (asphalt(), 4), "lines": (paint(), 2), "gutters": (concrete(), 1.2)}, .05)

finish(a, {
    "02_closeup_lines": dict(direction=(-.6, -1, .6), box=((-3.5, -.6, 0), (-1, .8, .0)), lens=60),
    "03_gutter": dict(direction=(-.8, -1, .4), box=((-1.2, -3.8, -.05), (.6, -2.9, 0)), lens=65),
}, hero=(-.75, -1, .55))
