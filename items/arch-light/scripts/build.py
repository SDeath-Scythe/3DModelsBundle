"""Three thin white arches of growing size that stand one behind the other, each with a line of light along its inside."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("arch-light")
m, lit = paint(), glow("#ffe2b8", 4)
for n, b, h, y in (("large", 1.45, 3.40, -.45), ("medium", 1.24, 3.05, 0), ("small", 1.03, 2.70, .45)):
    P = empty(f"arch_{n}", root, (0, y, 0)); a_ = b - .045; zs = h - b
    arch_band(f"frame_{n}", a_, b, .0082, zs, -.0225, .0225, root, m, n=56, parent=P, uv=1)
    arch_band(f"light_{n}", a_ - .0062, a_ - .0002, .060, zs, -.0110, .0110, root, lit, n=56, parent=P)
    for s, k_ in ((-1, "left"), (1, "right")):
        x = s * (b - .0225); box(f"foot_{n}_{k_}", (.130, .130, .008), (x, 0, .004), root, m, bevel=.0015, parent=P)
        bm = bmesh.new(); [bm_cyl(bm, .0062, .0081, .0125, 12, (x + i * .047, j * .047, 0)) for i in (-1, 1) for j in (-1, 1)]; from_bm(f"bolts_{n}_{k_}", bm, root, steel(), smooth=40, parent=P)
finish(a, {"02_closeup_tops": dict(direction=(-.5, -1, -.1), box=((-.9, -.5, 2.3), (.5, .5, 3.42)), lens=55),
           "03_closeup_feet": dict(direction=(1, -.7, .8), box=((-1.55, -.60, 0), (-.95, .60, .30)), lens=50)}, hero=(-.55, -1, .12))
