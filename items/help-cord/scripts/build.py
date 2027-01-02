"""A cord to call for help in a bathroom: a small white box high on the wall with a red lamp, and a red cord with two triangles, one within reach from the floor. The top is at 2.10 m; the back is on y = 0 and the floor is z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from ramp import *

a = args()
root = start("help-cord")
w, red, lamp = mat("plastic_white", "#f3f3ef", .35, coat=.2), mat("plastic_red", "#c8261f", .4, coat=.2), mat("lamp_red", "#e8453a", .3, emit="#ff3a2a", estr=1.2)
prism("box", rounded_rect(.086, .086, .010, 6, (0, 2.055)), -.030, 0, root, w, bevel=.004, seg=3); cyl("lamp", .0060, .0025, (.026, -.0322, 2.082), root, lamp, 20, .0006, axis="y")
cyl("cord_exit", .0060, .008, (0, -.016, 2.006), root, w, 16, .001)
bm = bmesh.new(); bm_tube(bm, [(0, -.016, 2.010), (0, -.016, 1.2), (.0015, -.016, .6), (0, -.016, .110)], .0019, 8); from_bm("cord", bm, root, red, smooth=60)
def tri(n, z):
    o_ = [(0, .034), (-.036, -.026), (.036, -.026)]; P = []
    for i, c in enumerate(o_):
        a_, b_ = Vector(o_[i - 1]), Vector(o_[(i + 1) % 3]); c = Vector(c); u, v = c + (a_ - c).normalized() * .014, c + (b_ - c).normalized() * .014; P += [tuple(u * (1 - t) ** 2 + c * 2 * t * (1 - t) + v * t ** 2) for t in (0, .25, .5, .75, 1)]
    bm = bmesh.new(); bm_tube(bm, [Vector((x, -.016, z + y)) for x, y in P], .0052, 10, closed=True); from_bm(n, bm, root, red, smooth=60)
tri("handle_high", .90); tri("handle_low", .105)
finish(a, {"02_box": dict(direction=(-.6, -1, .1), box=((-.05, -.03, 1.95), (.05, 0, 2.1)), lens=75), "03_handle": dict(direction=(-.6, -1, .2), box=((-.05, -.03, .82), (.05, 0, .96)), lens=75)}, hero=(-.5, -1, .1))
