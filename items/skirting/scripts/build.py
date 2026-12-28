"""Red marble skirting, 1.2 m length. Back on y = 0. Ends are square so lengths butt together."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

L, H, T = 1.20, .100, .014

a = args()
root = start("skirting")
red = mat("marble_red", "#ffffff", .14, tex="marble_red.jpg", coat=.4)
c = .006                                # eased top front edge
prism("skirting", [(0, 0), (0, H), (-T + c, H), (-T + c * .3, H - c * .3), (-T, H - c), (-T, 0)], -L / 2, L / 2, root, red, plane="yz", bevel=0, uv=.8, smooth=50)

finish(a, {
    "02_closeup_end": dict(direction=(-.8, -1, .5), box=((-.6, -.014, 0), (-.45, 0, .1)), lens=75),
    "03_face": dict(direction=(.2, -1, .1), box=((-.15, -.014, 0), (.15, 0, .1)), lens=70),
}, hero=(-.45, -1, .35))
