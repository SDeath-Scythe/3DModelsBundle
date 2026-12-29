"""The curved top of a building front, 12.4 m wide: five white bands with dark gaps between them, bending out in the middle. The wall line is y = 0 and the foot is z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("facade-crown")
W, S, N = 12.40, 1.10, 5                         # S = how far the middle bends out
R0 = ((W / 2) ** 2 + S ** 2) / (2 * S)
def bow(inset, n=48, w=W, back=.02):                        # plan outline: straight back on the wall line, curved front
    t = math.asin(w / 2 / R0)
    arc = [(R0 * math.sin(-t + 2 * t * i / n), -.62 + inset + (R0 - S) - R0 * math.cos(-t + 2 * t * i / n)) for i in range(n + 1)]
    return [(-w / 2, back)] + arc + [(w / 2, back)]
BH, GAP = .23, .13
top = N * BH + (N - 1) * GAP
prism("core", bow(.26, w=W - .10, back=-.02), .02, top - .02, root, dark(), plane="xy", uv=1.2)
for i in range(N): prism(f"band_{i+1}", bow(0), i * (BH + GAP), i * (BH + GAP) + BH, root, white(), plane="xy", bevel=.012, uv=1.2)

finish(a, {
    "02_closeup_bands": dict(direction=(-.8, -1, .15), box=((-6.2, -1.2, 0), (-3.6, 0, 1.7)), lens=60),
    "03_from_below": dict(direction=(.3, -1, -.6), lens=55),
}, hero=(-.45, -1, .2), lift=3.0)
