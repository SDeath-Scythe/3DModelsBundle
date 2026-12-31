"""A bronze screen with a star pattern, 1.2 m wide and one floor high, that hangs in front of a plain outside wall. The back is on y = 0. Screens stack and sit side by side."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("facade-lattice")
from moorish import star_grille
W, Y, B = 1.20, -.13, .05
frame("frame", -W / 2 + .004, W / 2 - .004, .004, FL - .004, B, Y - .03, Y + .03, root, bronze(), bevel=.004)
box("rail", (W - 2 * B, .05, .04), (0, Y, FL / 2), root, bronze(), bevel=.003)
for i, (z0, z1) in enumerate(((B - .01, FL / 2 - .012), (FL / 2 + .012, FL - B + .01))): star_grille(f"stars_{i+1}", -W / 2 + B - .01, W / 2 - B + .01, z0, z1, Y, .80, .030, .022, root, bronze())
box("back_board", (W - .01, .012, FL - .01), (0, -.012, FL / 2), root, taupe(), bevel=0)
for s in (-1, 1): box(f"side_board_{(s+3)//2}", (.012, .075, FL - .01), (s * (W / 2 - .011), -.0555, FL / 2), root, taupe(), bevel=0)      # closes the gap that shows from the side
for i, (x, z) in enumerate([(sx * (W / 2 - .03), z) for sx in (-1, 1) for z in (.25, FL - .25)]): box(f"arm_{i+1}", (.034, .105, .06), (x, -.0505, z), root, dark(), bevel=.003)

finish(a, {
    "02_closeup_stars": dict(direction=(-.5, -1, .2), box=((-.4, -.2, .6), (.4, 0, 1.4)), lens=65),
    "03_from_below": dict(direction=(-.4, -1, -.5), lens=60),
}, hero=(-.6, -1, .2), lift=4)
