"""A low white stage with a curved front, a grey stone top, one curved step and a line of warm light under its edge."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("round-stage")
W, D, H = 3.20, 1.90, .30; m = plaster(); st = mat("stone_grey", "#aaa69d", .6, normal="paint_n.jpg", nstr=.10); lit = glow("#ffd9a0", 3)
def front(g, n=56, t0=0, t1=math.pi):
    """The curved edge, g metres inside the stage's outline."""
    return [(-math.copysign(abs(math.cos(t)) ** (2 / 2.3), math.cos(t)) * (W / 2 - g), -.60 - abs(math.sin(t)) ** (2 / 2.3) * (D - .60 - g)) for t in [t0 + (t1 - t0) * i / n for i in range(n + 1)]]
def shape(g): return [(-W / 2 + g, 0)] + front(g) + [(W / 2 - g, 0)]
top("plinth", shape(.075), 0, .055, root, mat("plinth_grey", "#77736c", .8), bevel=0); top("body", shape(.012), .0552, H - .0402, root, m, bevel=.004)
top("stone_top", shape(0), H - .0400, H, root, st, bevel=.006, seg=3)
sweep("light_line", [(x, y, .0495) for x, y in [(-W / 2 + .045, -.02)] + front(.045) + [(W / 2 - .045, -.02)]], flat(.018, .009, .002, 2), root, lit)
t0, t1 = math.pi * .24, math.pi * .76; i_, o_ = front(-.0015, 40, t0, t1), front(-.330, 40, t0, t1)
def step(g): return front(-.0015 - g * 0, 40, t0, t1) + front(-.330 + g, 40, t0 + g * .35, t1 - g * .35)[::-1]
top("step_side", step(.012), 0, .1198, root, m, bevel=0); top("step_top", step(0), .1200, .1500, root, st, bevel=.004)
finish(a, {"02_closeup_step": dict(direction=(-.7, -1, .5), box=((-1.3, -2.25, 0), (-.2, -1.5, .32)), lens=55),
           "03_closeup_edge": dict(direction=(-1, -.8, .2), box=((-1.62, -1.2, 0), (-1.2, -.5, .32)), lens=60)}, hero=(-.55, -1, .55))
