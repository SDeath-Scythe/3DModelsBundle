"""A 6 m piece of two-lane road with a zebra crossing and a stop line on each side. The road runs along x and its surface is z = 0. It fits between two `road-straight` pieces."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *

a = args()
root = start("road-crossing")
L, G, E = 6.0, 3.80, 3.40
Z = [-3.25 + 1.0 * i for i in range(7)]           # seven white bars, 0.5 m wide, 0.5 m apart
def pick(x, y):
    if abs(y) > 3.55: return "gutters"
    if abs(x) < 1.6 and any(q < y < q + .5 for q in Z): return "lines"
    if (2.2 < x < 2.6 and .06 < y < E - .06) or (-2.6 < x < -2.2 and -E + .06 < y < -.06): return "lines"      # traffic keeps to the right
    if abs(x) > 2.2 and (E - .06 < abs(y) < E + .06 or abs(y) < .06): return "lines"
    return "asphalt"
ground([-L / 2, -2.6, -2.2, -1.6, 1.6, 2.2, 2.6, L / 2], [-G, -3.55, -E - .06, -E + .06, -.06, .06, E - .06, E + .06, 3.55, G, *Z, *[q + .5 for q in Z]], pick, root, {"asphalt": (asphalt(), 4), "lines": (paint(), 2), "gutters": (concrete(), 1.2)}, .05)

finish(a, {
    "02_closeup_bars": dict(direction=(-.6, -1, .6), box=((-1.8, -3.2, 0), (.2, -1.4, .0)), lens=60),
    "03_stop_line": dict(direction=(.7, -1, .5), box=((1.2, -3.4, 0), (3, -1.6, 0)), lens=60),
}, hero=(-.75, -1, .6))
