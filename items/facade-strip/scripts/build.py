"""Outside wall section, 4 m wide and four floors high, with one tall strip of blue glass in a dark brown frame. The outer face of the wall is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("facade-strip")
W, H, X, Z0, Z1, F = 4.00, 4 * FL, .85, .75, 4 * FL - .75, .26
wall("wall", W, H, root, stone(), [(-X, X, Z0, Z1)])
frame("surround", -X - F, X + F, Z0 - F, Z1 + F, .17, -.12, .01, root, taupe(), bevel=.006)
frame("surround_step", -X - .095, X + .095, Z0 - .095, Z1 + .095, .098, -.085, .01, root, taupe(), bevel=.004)
window("strip", -X, X, Z0, Z1, root, 2, 8, y=-.02, b=.05)

finish(a, {
    "02_closeup_foot": dict(direction=(-.6, -1, .2), box=((-1.2, -.1, .4), (.4, .2, 2.4)), lens=60),
    "03_top": dict(direction=(.5, -1, -.3), box=((-1.2, -.1, 10.0), (1.2, .2, 12.5)), lens=60),
}, hero=(-.6, -1, .10))
