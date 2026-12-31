"""A 12 m piece of lane for a car park, 7.6 m wide: plain asphalt with a dashed middle line and open sides, so that parking places and other lanes join it anywhere. It runs along x and its surface is z = 0. It repeats end to end."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *

a = args()
root = start("car-park-lane")
L, G = 12.0, 3.80                                 # length, half the width
def pick(x, y):
    return "lines" if abs(y) < .06 and abs(abs(x) - 3) < 1.5 else "asphalt"
ground([-L / 2, -4.5, -1.5, 1.5, 4.5, L / 2], [-G, -.06, .06, G], pick, root, {"asphalt": (asphalt(), 4), "lines": (paint(), 2)}, .05)

finish(a, {
    "02_closeup_lines": dict(direction=(-.6, -1, .6), box=((-3.5, -.6, 0), (-1, .8, .0)), lens=60),
    "03_from_above": dict(direction=(0, -.05, 1), lens=60),
}, hero=(-.75, -1, .55))
