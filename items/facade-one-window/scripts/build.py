"""Outside wall section, 2.4 m wide and one floor high, with one sliding window. The outer face is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("facade-one-window")
W, X, Z0, Z1 = 2.40, .65, .95, 2.35
wall("wall", W, FL, root, stone(), [(-X, X, Z0, Z1)])
frame("surround", -X - .16, X + .16, Z0 - .16, Z1 + .16, .163, -.055, .121, root, white(), bevel=.006, seg=1)      # the white stone round the window
box("sill", (2 * X + .52, .34, .06), (0, .03, Z0 + .019), root, white(), bevel=.008, seg=1)
box("hood", (2 * X + .52, .16, .08), (0, -.06, Z1 + .20), root, white(), bevel=.008, seg=1)
box("under_panel", (2 * X + .20, .05, .46), (0, -.015, Z0 - .39), root, taupe(), bevel=0)
for i in range(4): box(f"under_rib_{i+1}", (2 * X + .08, .03, .035), (0, -.052, Z0 - .555 + .11 * i), root, bronze(), bevel=0)
window("window", -X, X, Z0 + .049, Z1, root, 2, 1, y=.12)

finish(a, {
    "02_closeup_window": dict(direction=(-.5, -1, .2), box=((-.75, -.1, .8), (.75, .2, 2.45)), lens=60),
    "03_sill": dict(direction=(-.7, -1, .5), box=((-.8, -.1, .85), (0, .2, 1.4)), lens=60),
}, hero=(-.55, -1, .2))
