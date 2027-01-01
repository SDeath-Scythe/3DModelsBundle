"""Two solar panels side by side on a tilted frame for a flat roof. 2.3 x 1.6 m, 1.0 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from plant import *
a = args()
root = start("solar-panel")
al, cell = alu(), mat("solar_cell", "#0f1e3a", .16, metal=.25, coat=.9); ln = mat("cell_line", "#7e92ad", .4, metal=.5); T_ = 25; W1, L1, TH = 1.13, 1.72, .035
p = empty("frame", root, (0, -.78, .130)); p.rotation_euler = (math.radians(T_), 0, 0)
for s in (-1, 1):
    x = s * (W1 / 2 + .010); k = "left" if s < 0 else "right"
    holed(f"edge_{k}", rr(W1, L1, .004, (x, L1 / 2), 2), [rr(W1 - .024, L1 - .024, .002, (x, L1 / 2), 2)], 0, TH, root, al, plane="xy", bevel=.0012, parent=p); box(f"cells_{k}", (W1 - .0246, L1 - .0246, .006), (x, L1 / 2, TH - .0064), root, cell, bevel=0, parent=p); box(f"sheet_{k}", (W1 - .0246, L1 - .0246, .003), (x, L1 / 2, TH - .0125), root, steel("light"), bevel=0, parent=p); bm = bmesh.new()
    nx, ny = 6, 10; cx, cy = (W1 - .050) / nx, (L1 - .050) / ny
    for i in range(nx + 1): w = .0060 if i in (0, 3, 6) else .0030; bm_box(bm, (w, L1 - .050, .0006), (x - (W1 - .050) / 2 + cx * i, L1 / 2, TH - .0029))
    for j in range(ny + 1): bm_box(bm, (W1 - .050, .0060 if j == 5 else .0030, .0006), (x, .025 + cy * j, TH - .0026))
    from_bm(f"lines_{k}", bm, root, ln, smooth=20, parent=p); box(f"box_{k}", (.120, .090, .026), (x, L1 - .22, -.0010), root, rubber(), bevel=.004, parent=p)
c, s_ = math.cos(math.radians(T_)), math.sin(math.radians(T_)); up = lambda v, w=0: (-.78 + v * c - w * s_, .130 + v * s_ + w * c)
for i, x in enumerate((-.86, .86)):                                    # two feet, each a triangle with a concrete block at both ends
    y0, z0 = up(.10, -.022); y1, z1 = up(1.55, -.022)
    tube(f"rail_{i+1}", [(x, *up(-.02, -.021)), (x, *up(L1 + .02, -.021))], .0205, root, al, 4); tube(f"rear_leg_{i+1}", [(x, y1, .0650), (x, y1, z1)], .017, root, al, 14); tube(f"brace_{i+1}", [(x + .001, y0 + .25, .115), (x + .001, y1 - .02, z1 - .16)], .011, root, al, 10); tube(f"front_leg_{i+1}", [(x, y0, .0650), (x, y0, z0 - .004)], .016, root, al, 14); tube(f"foot_bar_{i+1}", [(x, y0 - .16, .1020), (x, y1 + .16, .1020)], .0140, root, al, 4)
    for q, y in enumerate((y0, y1)): box(f"block_{i+1}_{q+1}", (.200, .360, .0850), (x, y, .0427), root, mat("concrete", "#b9b5ab", .9, normal="paint_n.jpg", nstr=.5), bevel=.010, seg=3)
for j, v in enumerate((.40, 1.30)): yy, zz = up(v, -.0102); tube(f"cross_rail_{j+1}", [(-W1 - .005, yy, zz), (W1 + .005, yy, zz)], .0098, root, al, 4)
tube("cable", smooth_path([(-.57, *up(L1 - .22, -.018)), (-.30, up(L1 - .22)[0] - .05, up(L1 - .22)[1] - .10), (.20, up(L1 - .22)[0] - .05, up(L1 - .22)[1] - .11), (.57, *up(L1 - .22, -.018))], 8), .0055, root, rubber(), 8)
finish(a, {"02_cells": dict(direction=(-.3, -1, .8), box=((-.6, -.7, .2), (.2, 0, .5)), lens=65), "03_back": dict(direction=(.5, 1, .25), box=((-1, .3, 0), (1, .8, .9)), lens=55)}, hero=(-.6, -1, .5))
