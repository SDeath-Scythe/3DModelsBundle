"""A plain square of concrete, 1 m by 1 m and 20 cm thick, for the ground under and between houses. The top is z = 0. Stretch it to any size: it has no joints or pattern that would give it away."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *

a = args()
root = start("yard-slab")
box("slab", (1, 1, .20), (0, 0, -.10), root, mat("concrete_yard", "#b5a891", .92), bevel=0)

finish(a, {
    "02_closeup_edge": dict(direction=(-.6, -1, .4), box=((-.5, -.5, -.2), (0, 0, 0)), lens=60),
    "03_from_above": dict(direction=(-.1, -.4, 1), lens=60),
}, hero=(-.6, -1, .6))
