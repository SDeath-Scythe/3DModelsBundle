"""The outer corner of `facade-ledge`: the double ledge turns round the corner of a building. The corner of the walls is at x = 0, y = 0; one arm runs 0.60 m to -X, the other 0.30 m to +Y. The foot is on z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("facade-ledge-corner")
def ledge(n, d, z, t, m): mitre(n, [(.02, z), (-d, z), (-d - .03, z + .03), (-d - .03, z + t), (.02, z + t + .03)], .60, .30, root, m)
ledge("ledge_low", .30, 0, .13, white())
mitre("neck", [(.010, .159), (-.12, .148), (-.12, .32), (.010, .32)], .60, .30, root, taupe())
ledge("ledge_high", .46, .32, .13, white())

finish(a, {
    "02_closeup_corner": dict(direction=(.9, -1, .25), box=((-.1, -.5, 0), (.5, .1, .5)), lens=65),
    "03_from_below": dict(direction=(.8, -1, -.7), lens=60),
}, hero=(.7, -1, .3), lift=4)
