"""A timber sauna cabin with a glass front: board walls in and out, a slatted floor, a flat roof and a glass door that turns on its own pivot. 2.10 x 1.80 x 2.15 m."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from spa import *
a = args()
root = start("sauna-cabin")
pn, gl, st = pine(), mat("glass_bronze", "#c9b9a2", .06, alpha=.14), mat("steel_dark", "#3a3734", .4, metal=1)
W, D, H, T = 2.10, 1.80, 2.15, .060; n = 16; z0, z1 = .080, H - .090; bh = (z1 - z0) / n
box("base", (W - .02, D - .02, .0500), (0, 0, .0250), root, dark(), bevel=.002); box("floor", (W - .03, D - .03, .0280), (0, 0, .0642), root, pn, bevel=.002)
for k, x in (("left", -1), ("right", 1)):
    boards(f"wall_{k}", n, (T, D - .1202, bh - .0006), (0, 0, bh), (x * (W - T) / 2, 0, z0 + bh / 2), root, pn, .0045, grain="y")
boards("wall_back", n, (W - .1202, T, bh - .0006), (0, 0, bh), (0, (D - T) / 2, z0 + bh / 2), root, pn, .0045, grain="x")
for i, (x, y) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))): box(f"post_{i+1}", (.0600, .0600, H - .0902), (x * (W / 2 - .0300), y * (D / 2 - .0300), (H - .0902) / 2), root, pn, bevel=.004, grain="z")
box("roof", (W + .06, D + .06, .0900), (0, 0, H - .0450), root, pn, bevel=.005); boards("ceiling", 13, (W - .13, .128, .016), (0, .1290, 0), (0, -.774, H - .0982), root, pn, .003, grain="x")
boards("duckboard", 15, (W - .20, .085, .020), (0, .1000, 0), (0, -.700, .0985), root, pn, .003, grain="x"); boards("duckboard_runners", 3, (.040, 1.50, .0104), (.80, 0, 0), (-.80, 0, .0832), root, pn, 0)
F = -D / 2 + .030; DW = .72; zt = 2.00
box("front_beam", (W - .1202, .060, z1 - zt - .0004), (0, F, (z1 + zt) / 2), root, pn, bevel=.003, grain="x")
for k, s in (("left", -1), ("right", 1)):
    box(f"door_post_{k}", (.045, .050, zt - .0786), (s * (DW / 2 + .0225), F, (zt + .0782) / 2), root, pn, bevel=.003, grain="z")
    x0, x1 = DW / 2 + .0452, W / 2 - .0602; box(f"sill_{k}", (x1 - x0, .050, .050), (s * (x0 + x1) / 2, F, .1034), root, pn, bevel=.003, grain="x"); box(f"pane_{k}", (x1 - x0 + .010, .008, zt - .125), (s * (x0 + x1) / 2, F, .1250 + (zt - .125) / 2), root, gl, bevel=0)
pv = empty("door", root, (-DW / 2 + .006, F - .020, 0)); w = DW - .012
box("door_glass", (w, .008, zt - .100), (w / 2, .0200, .0900 + (zt - .100) / 2), root, gl, bevel=0, parent=pv)
for i, z in enumerate((.32, 1.76)): box(f"hinge_{i+1}", (.070, .026, .055), (.035, .0200, z), root, st, bevel=.003, parent=pv)
for s in (-1, 1):
    k = "out" if s < 0 else "in"; prism(f"handle_{k}", rounded_rect(.034, .44, .016, 6), .0200 + s * .040, .0200 + s * .062, root, pn, bevel=.004, loc=(w - .070, 0, 1.06), parent=pv)
    for q in (-1, 1): rod(f"handle_foot_{k}_{'low' if q < 0 else 'high'}", .0060, .0360, (w - .070, .0200 + s * .0225, 1.06 + q * .15), root, st, 14, axis="y", parent=pv)
finish(a, {"02_front": dict(direction=(-.25, -1, .1), box=((-.6, -.95, .6), (.6, -.8, 1.5)), lens=60), "03_inside": dict(direction=(.1, -1, .25), box=((-.9, -.6, .1), (.9, .8, 1.6)), lens=40)}, hero=(-.65, -1, .35))
