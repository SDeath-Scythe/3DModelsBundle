"""Plaster wall with an opening for the studded door and a carved frame round it, 1.80 m wide and 3.60 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from moorish import *
a = args()
root = start("courtyard-wall-door")
W, H = 1.31, 2.605; lime = mat("lime_plaster", "#dcc3a0", .55, normal="paint_n.jpg", nstr=.15); ws = plaster()
slab("wall", [-BAY / 2, -W / 2, W / 2, BAY / 2], [0, H, WALL_H], 0, .12, root, lime, holes=[(1, 0)], bevel=0, uv=.9)
box("carved_line", (BAY, .020, .050), (0, -.010, WALL_H - .025), root, ws, bevel=.005)
D = .034; s = .240; x0 = W / 2; x1 = x0 + s; z1 = H + s + .10                                   # the frame stands proud of the wall
for n, a0, a1, b0, b1 in (("left", -x1 + .002, -x0 - .002, 0, z1 - .002), ("right", x0 + .002, x1 - .002, 0, z1 - .002), ("over", -x0 - .001, x0 + .001, H + .002, z1 - .002)): box("frame_" + n, (a1 - a0, D - .008, b1 - b0), ((a0 + a1) / 2, -(D - .008) / 2, (b0 + b1) / 2), root, ws, bevel=0, uv=.4)
c = carved(); st = mat("marble_cream", "#ffffff", .28, tex="marble_cream.jpg", coat=.3)
for sd, n in ((-1, "left"), (1, "right")):
    p = panel("tiles_" + n, -s / 2 + .025, s / 2 - .025, .10, 1.05, -D + .006, root, wall_tiles(), s - .05, du=.5); p.location.x = sd * (x0 + s / 2)
    p = panel("carving_" + n, -s / 2 + .025, s / 2 - .025, 1.11, H + .004, -D + .006, root, c, s - .05, du=.5); p.location.x = sd * (x0 + s / 2)
    box("line_in_" + n, (.038, D, 2.593), (sd * .662, -D / 2, 2.593 / 2), root, ws, bevel=.004); box("line_out_" + n, (.026, D, z1), (sd * (x1 - .013), -D / 2, z1 / 2), root, ws, bevel=.004)
    box("foot_" + n, (s + .006, D + .008, .10), (sd * (x0 + s / 2), -(D + .008) / 2, .05), root, st, bevel=.004, uv=.8); box("band_" + n, (s, D + .004, .060), (sd * (x0 + s / 2), -(D + .004) / 2, 1.08), root, ws, bevel=.006)
panel("carving_over", -x1 + .026, x1 - .026, H + .030, z1 - .036, -D + .006, root, c, .264)
box("line_over_low", (2 * (x1 - .026), D, .042), (0, -D / 2, 2.614), root, ws, bevel=.004); box("line_over_high", (BAY, D + .020, .040), (0, -(D + .020) / 2, z1 - .016), root, ws, bevel=.008)
finish(a, {"02_frame": dict(direction=(-.5, -1, .1), box=((-.95, -.1, 2.2), (-.2, .1, 3.0)), lens=70), "03_foot": dict(direction=(-.5, -1, .2), box=((-.95, -.1, 0), (-.4, .1, .6)), lens=70)}, hero=(-.5, -1, .12))
