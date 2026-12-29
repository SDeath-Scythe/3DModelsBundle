"""Outside wall section, 2.4 m wide and one floor high, with one sliding window. The outer face is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("facade-one-window")
W, X, Z0, Z1 = 2.40, .65, .95, 2.35
wall("wall", W, FL, root, cream(), [(-X, X, Z0, Z1)])
box("sill", (2 * X + .10, .28, .05), (0, .06, Z0 + .024), root, white(), bevel=.006)
window("window", -X, X, Z0 + .049, Z1, root, 2, 1, y=.12)

finish(a, {
    "02_closeup_window": dict(direction=(-.5, -1, .2), box=((-.75, -.1, .8), (.75, .2, 2.45)), lens=60),
    "03_sill": dict(direction=(-.7, -1, .5), box=((-.8, -.1, .85), (0, .2, 1.4)), lens=60),
}, hero=(-.55, -1, .2))
