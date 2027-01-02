"""A section of the courtyard's high white wall, 2.4 m wide and 4.6 m high, with a stone cap and a grey foot strip."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("garden-wall")
import facade
m = white(); st = mat("stone_grey", "#d3cfc7", .66, normal="paint_n.jpg", nstr=.10); W, H, T = 2.40, 4.60, .20
facade.wall("wall", W, H - .060, root, m, (), y0=0, y1=T, uv=2.4)
prism("cap", [(-.030, H - .0598), (-.030, H - .010), (-.022, H - .004), (T / 2, H + .006), (T + .022, H - .004), (T + .030, H - .010), (T + .030, H - .0598), (T + .020, H - .0598), (T + .020, H - .052), (T + .012, H - .052), (T + .012, H - .0598), (-.012, H - .0598), (-.012, H - .052), (-.020, H - .052), (-.020, H - .0598)], -W / 2, W / 2, root, st, plane="yz", smooth=25)
for n, y in (("front", -.0062), ("back", T + .0062)): box(f"foot_strip_{n}", (W, .012, .100), (0, y, .050), root, mat("grout_grey", "#a29e97", .8), bevel=0)
finish(a, {"02_closeup_cap": dict(direction=(-.6, -1, .25), box=((-1.2, -.1, 4.2), (-.5, .25, 4.62)), lens=60),
           "03_closeup_foot": dict(direction=(-.5, -1, .35), box=((-1.2, -.1, 0), (-.4, .2, .5)), lens=60)}, hero=(-.6, -1, .1))
