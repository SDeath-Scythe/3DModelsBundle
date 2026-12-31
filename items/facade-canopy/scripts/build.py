"""A pair of white canopy boards over a window, 4 m wide. The low one is level and the high one slopes up to one side. The back is on y = 0. Flip it for the other side of a building."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("facade-canopy")
L, RISE = 4.00, .42
prism("board_low", [(-L / 2, 0), (L / 2, 0), (L / 2, .12), (-L / 2, .12)], -.50, .02, root, white(), bevel=.008, uv=1.2)
prism("board_high", [(-L / 2 + .02, .22), (L / 2, .22 + RISE), (L / 2, .36 + RISE), (-L / 2 + .02, .36)], -.72, .02, root, white(), bevel=.008, uv=1.2)
prism("core", [(-L / 2 + .05, .10), (L / 2 - .05, .10), (L / 2 - .05, .22 + RISE), (-L / 2 + .05, .25)], -.16, .010, root, taupe(), uv=1.2)

finish(a, {
    "02_closeup_high_end": dict(direction=(1, -.8, .2), box=((1.4, -.7, 0), (2.0, 0, .8)), lens=65),
    "03_from_below": dict(direction=(-.4, -1, -.6), lens=60),
}, hero=(-.6, -1, .3), lift=1.8)
