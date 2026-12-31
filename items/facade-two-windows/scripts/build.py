"""Outside wall section, 4 m wide and two floors high, with a panel of dark stone that holds two small windows, one above the other. The outer face of the wall is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("facade-two-windows")
W, H, X = 4.00, 2 * FL, .62
O = [(-X, X, .85, 1.95), (-X, X, 4.05, 5.15)]
wall("wall", W, H, root, stone(), [(-X - .30, X + .30, .53, 5.47)])
wall("panel", 2 * X + .72, 5.06, root, ledger(), O, y0=-.09, y1=.13, z0=.47)
frame("edge", -X - .40, X + .40, .43, 5.57, .045, -.115, .02, root, white(), bevel=.004)
for i, (x0, x1, z0, z1) in enumerate(O):
    window(f"window_{i+1}", x0, x1, z0, z1, root, y=.0, b=.05)
    box(f"sill_{i+1}", (2 * X + .10, .17, .05), (0, -.065, z0 - .020), root, white(), bevel=.006)

finish(a, {
    "02_closeup_window": dict(direction=(-.6, -1, .2), box=((-1.0, -.1, .4), (.7, .2, 2.2)), lens=60),
    "03_from_below": dict(direction=(.4, -1, -.45), box=((-1.1, -.1, 3.6), (1.1, .2, 5.7)), lens=60),
}, hero=(-.55, -1, .15))
