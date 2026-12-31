"""Outside wall section, 4 m wide and one floor high, with one square window in a dark brown frame. The outer face of the wall is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("facade-window")
W, X, Z0, Z1, F = 4.00, .72, .85, 2.35, .34     # F = width of the grey frame
wall("wall", W, FL, root, stone(), [(-X, X, Z0, Z1)])
frame("surround", -X - F, X + F, Z0 - F, Z1 + F, .24, -.09, .04, root, taupe(), bevel=.006)
frame("surround_step", -X - .105, X + .105, Z0 - .105, Z1 + .105, .108, -.06, .04, root, taupe(), bevel=.004)
window("window", -X, X, Z0, Z1, root, y=.03, b=.05)

finish(a, {
    "02_closeup_frame": dict(direction=(-.6, -1, .2), box=((-1.1, -.1, .5), (0, .2, 1.5)), lens=60),
    "03_from_below": dict(direction=(.4, -1, -.5), box=((-1.1, -.1, .5), (1.1, .2, 2.7)), lens=60),
}, hero=(-.55, -1, .2), lift=.8)
