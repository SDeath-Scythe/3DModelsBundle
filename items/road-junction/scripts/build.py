"""A crossroads for two-lane roads, 13 m on each side, with a stop line on every arm. The surface is z = 0. Put a `pavement-corner` on each of its corners and `road-straight` on its arms."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *

a = args()
root = start("road-junction")
S, G, E, R0 = 6.5, 3.8, 3.4, 5.95                 # R0: where the rounded kerb of the corners begins
c = [-S, -S + .35, -S + .75, -G, -3.55, -E - .06, -E + .06, -.06, .06, E - .06, E + .06, 3.55, G, S - .75, S - .35, S]; c = sorted(c + [-R0, R0])
def pick(x, y):
    for u, v, t in ((x, y, 1), (y, x, -1)):                                                                # u goes along an arm, v goes across it. Traffic keeps to the right
        if abs(u) > G and abs(v) < G:
            if abs(v) > 3.55 and abs(u) > R0: return "gutters"
            if S - .75 < abs(u) < S - .35 and abs(v) < E - .06 and v * u * t > 0 and abs(v) > .06: return "lines"
            if abs(v) < .06 and abs(u) > S - .75 or E - .06 < abs(v) < E + .06 and abs(u) > R0: return "lines"
    return "asphalt"
ground(c, c, pick, root, {"asphalt": (asphalt(), 4), "lines": (paint(), 2), "gutters": (concrete(), 1.2)}, .05)

finish(a, {
    "02_closeup_stop_line": dict(direction=(-.6, -1, .6), box=((-4, -6.5, 0), (0, -3.5, 0)), lens=60),
    "03_from_above": dict(direction=(0, -.05, 1), lens=60),
}, hero=(-.6, -1, .8))
