"""A 1.2 m section of a long wall bench: a thick cream seat on a white base and two padded rolls for a back."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("niche-bench")
c, p = canvas(), plaster(); L, D = 1.20, .62
box("base", (L, D - .060, .300), (0, -(D - .060) / 2, .1800), root, p, bevel=.003); box("kick", (L, D - .100, .0298), (0, -(D - .100) / 2, .0149), root, mat("joint_grey", "#9a968e", .9), bevel=0)
def roll(n, y, z, d, h, r):
    o = [(y_ + y, z_ + z) for y_, z_ in rounded_rect(d, h, r, 9)]; R = []
    for x, f in ((-L / 2 + .0008, .90), (-L / 2 + .004, .955), (-L / 2 + .012, .99), (-L / 2 + .03, 1), (0, 1.0), (L / 2 - .03, 1), (L / 2 - .012, .99), (L / 2 - .004, .955), (L / 2 - .0008, .90)): R.append([Vector((x, y + (q[0] - y) * f, z + (q[1] - z) * f)) for q in o])
    loft(n, R, root, c, cap=True, dome=0, smooth=80, uv=.3)
roll("seat", -D / 2 - .0005, .400, D, .138, .060); roll("back_roll_low", -.0905, .570, .180, .200, .088); roll("back_roll_high", -.0905, .7705, .180, .200, .088)
finish(a, {"02_closeup_rolls": dict(direction=(-1, -.8, .4), box=((-.6, -.3, .4), (-.2, 0, .9)), lens=60),
           "03_closeup_base": dict(direction=(-.6, -1, .2), box=((-.6, -.62, 0), (-.1, -.3, .48)), lens=60)}, hero=(-.7, -1, .45))
