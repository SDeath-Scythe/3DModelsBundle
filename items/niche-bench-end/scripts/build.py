"""The rounded end of the long wall bench: the seat and the base turn round the corner and the two back rolls close with soft ends."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("niche-bench-end")
c, p = canvas(), plaster(); L, D = .60, .62
def shape(s, r, x0=0.0):
    """The plan of the end, drawn in by s: square at the wall and at the last section, round at the free corner."""
    x1, y0 = L - s, -(D - s); n = 18; return [(x0, 0.0), (x0, y0)] + [(x1 - r + r * math.sin(t), y0 + r - r * math.cos(t)) for t in [math.pi / 2 * i / n for i in range(n + 1)]] + [(x1, 0.0)]
top("base", shape(.060, .30), .0300, .3300, root, p, bevel=.003); top("kick", shape(.100, .26), 0, .0298, root, mat("joint_grey", "#9a968e", .9), bevel=0)
top("seat", shape(0, .36, .0008), .3310, .4690, root, c, bevel=.056, seg=7, uv=.3); bpy.data.objects["seat"].location.y = -.0005
def roll(n, y, z, d, h, r):
    o = [(y_ + y, z_ + z) for y_, z_ in rounded_rect(d, h, r, 9)]; E_ = L - .045; R = []
    for x, f in [(.0008, .90), (.004, .955), (.012, .99), (.03, 1), (E_ - .085, 1)] + [(E_ - .085 + .085 * math.sin(t), math.cos(t)) for t in [math.pi / 2 * k / 8 for k in range(1, 8)]]: R.append([Vector((x, y + (q[0] - y) * f, z + (q[1] - z) * f)) for q in o])
    loft(n, R, root, c, cap=True, dome=.0005, smooth=80, uv=.3)
roll("back_roll_low", -.0905, .570, .180, .200, .088); roll("back_roll_high", -.0905, .7705, .180, .200, .088)
finish(a, {"02_closeup_rolls": dict(direction=(.9, -1, .5), box=((.1, -.3, .4), (.6, 0, .9)), lens=60),
           "03_closeup_base": dict(direction=(.8, -1, .2), box=((0, -.62, 0), (.6, 0, .48)), lens=60)}, hero=(.8, -1, .45))
