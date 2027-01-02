"""A long oval white table on two thick rounded slabs, for a private room with eight seats."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("oval-table")
p = paint(); L, D = 2.60, 1.05; o = [(math.copysign(abs(math.cos(t)) ** .72, math.cos(t)) * L / 2, math.copysign(abs(math.sin(t)) ** .80, math.sin(t)) * D / 2) for t in [2 * math.pi * i / 128 for i in range(128)]]
top("top", o, .700, .745, root, p, bevel=.014, seg=4)
for n, s in (("left", -1), ("right", 1)):
    loft(f"slab_{n}", [[Vector((s * .68 + x, y, z)) for x, y in rounded_rect(.13 + .05 * f, .46 + .16 * f, .060, 8)] for z, f in ((.0042, .9), (.012, 1), (.20, .72), (.42, .40), (.60, .30), (.6998, .46))], root, p, cap=True, dome=0)
    top(f"slab_felt_{n}", rounded_rect(.14, .56, .050, 6, (s * .68, 0)), 0, .0040, root, black(), bevel=0)
finish(a, {"02_closeup_slab": dict(direction=(-.6, -1, .15), box=((-1.0, -.4, 0), (-.4, .4, .74)), lens=60),
           "03_closeup_end": dict(direction=(-1, -.6, .6), box=((-1.3, -.5, .6), (-.7, .4, .75)), lens=60)}, hero=(-.7, -1, .45))
