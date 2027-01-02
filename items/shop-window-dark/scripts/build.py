"""An outside wall section with a wide fixed window in a slim dark frame, 2.4 m wide and 3.9 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("shop-window-dark")
from facade import wall, window
W, H = 2.40, WALL_H; X, Z0, Z1 = 1.08, .28, 2.90
wall("wall", W, H, root, white(), [(-X, X, Z0, Z1)])
window("window", -X, X, Z0, Z1, root, nx=3, y=.10, b=.050, glass=mat("glass_shop_clear", "#a9bcc0", .04, alpha=.24), metal=black())
prism("sill", [(-.030, Z0 - .020), (.0995, Z0 - .0002), (.0995, Z0 + .012), (-.030, Z0 - .004)], -X + .0005, X - .0005, root, steel(), plane="yz")
finish(a, {"02_closeup_sill": dict(direction=(-.7, -1, .6), box=((-1.2, -.03, .1), (-.5, .2, .7)), lens=70),
           "03_closeup_corner": dict(direction=(.7, -1, -.2), box=((.5, 0, 2.4), (1.2, .2, 3.1)), lens=70)}, hero=(-.5, -1, .2))
