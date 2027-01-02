"""A section of the canopy over the terrace, 3.2 m wide: wooden slats on edge inside a deep red-brown steel frame that hangs from the wall."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("front-canopy")
W, D, H = 3.20, 2.20, .26
m, e = maroon(), .0004
b, g, X = .050, .0004, W / 2                                            # four beams of one height, cut at 45 degrees where they meet
for n, p in (("front", [(-X + g, -D), (X - g, -D), (X - b - g, -D + b), (-X + b + g, -D + b)]), ("back", [(-X + g, 0), (-X + b + g, -b), (X - b - g, -b), (X - g, 0)]),
             ("left", [(-X, -D + g), (-X + b, -D + b + g), (-X + b, -b - g), (-X, -g)]), ("right", [(X, -D + g), (X, -g), (X - b, -b - g), (X - b, -D + b + g)])): top(f"beam_{n}", p, 0, H, root, m, bevel=.002)
for i, y in enumerate((-.75, -1.45)): box(f"cross_bar_{i+1}", (W - 2 * b - .0008, .040, .050), (0, y, H - .0400), root, m, bevel=.002)
N = 23
for i in range(N):
    x = (i - (N - 1) / 2) * .1350; w = i in (7, 15); box(f"slat_{i+1:02d}", (.070 if w else .026, D - 2 * b - .0008, .1698 if w else .1648), (x, -D / 2, .1099 if w else .1124), root, mat("wood_slat", "#a06a58", .55, tex="wood_spruce.jpg"), bevel=.003, uv=2.6)
    for l in bpy.data.objects[f"slat_{i+1:02d}"].data.uv_layers[0].data: l.uv = (l.uv[0] + i * .37, l.uv[1] * .14 + i * .21)      # long straight grain, different on every slat
for x in (-1.2, 1.2):
    s = "left" if x < 0 else "right"; prism(f"wall_plate_{s}", rounded_rect(.16, .20, .01, 3, (x, H / 2)), -.0590, -.0502, root, m, bevel=.001)
    for k, (dx, dz) in enumerate(((-.05, -.065), (.05, -.065), (-.05, .065), (.05, .065))): rod(f"bolt_{s}_{k+1}", .011, .012, (x + dx, -.0650, H / 2 + dz), root, steel(), 6, axis="y")
finish(a, {"02_closeup_corner": dict(direction=(-.8, -1, .7), box=((-1.62, -2.2, 0), (-1.0, -1.6, .26)), lens=65),
           "03_from_below": dict(direction=(-.5, -1, -.6), lens=55)}, hero=(-.6, -1, .55), lift=3)
