"""A thick low white wall for the edge of the roof, 2.4 m long, with a flat cap. It repeats side by side."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("white-parapet")
L, T, H = 2.40, .40, .80; m = white(); prism("wall", [(0, 0), (T, 0), (T, H - .060), (0, H - .060)], -L / 2, L / 2, root, m, plane="yz"); c = rounded_rect(T + .040, .050, .012, 5, (T / 2, H - .025)); prism("cap", c, -L / 2, L / 2, root, m, plane="yz")
prism("groove", [(.012, H - .061), (T - .012, H - .061), (T - .012, H - .049), (.012, H - .049)], -L / 2, L / 2, root, mat("groove_shadow", "#a9a6a0", .9), plane="yz"); box("skirting", (L, .012, .080), (0, T + .006, .040), root, mat("skirting_grey", "#8b8881", .7), bevel=0)
finish(a, {"02_closeup_cap": dict(direction=(-.9, -1, .5), box=((-1.2, -.03, .6), (-.7, .43, .8)), lens=65),
           "03_back": dict(direction=(.6, 1, .5), lens=55)}, hero=(-.6, -1, .5))
