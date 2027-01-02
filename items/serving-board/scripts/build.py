"""A thick oak board that stands on a foot at each end, so a step shows along its lower edge."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from dishes import *

a = args()
root = start("serving-board")
L, D, T = .300, .170, .036
P = [(-L / 2, 0), (-L / 2 + .030, 0), (-L / 2 + .036, .013), (L / 2 - .036, .013), (L / 2 - .030, 0), (L / 2, 0), (L / 2, T), (-L / 2, T)]
b = prism("board", P, -D / 2, D / 2, root, oak("#f0e4ca"), plane="xz", bevel=.0022, seg=3, uv=.30); b.data.materials.append(mat("wood_end", "#d8c6a2", .60, tex="wood_honey.jpg")); u_ = b.data.uv_layers.active.data
for f in b.data.polygons:
    if abs(f.normal.x) > .95 and abs(f.center.x) > L / 2 - .001:                       # the two ends show the short, fine lines of end grain
        f.material_index = 1
        for l in f.loop_indices: u_[l].uv = (u_[l].uv[0] * 3.75, u_[l].uv[1] * 3.75)
finish(a, {"02_closeup_step": dict(direction=(-.5, -1, .1), box=((-.155, -.09, 0), (-.04, 0, .045)), lens=70),
           "03_closeup_grain": dict(direction=(.6, -1, .8), box=((.03, -.09, 0), (.155, .05, .04)), lens=70)}, hero=(-.55, -1, .55))
