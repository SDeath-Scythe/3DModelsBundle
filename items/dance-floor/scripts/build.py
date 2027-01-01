"""One square of a dance floor, 1.2 x 1.2 m, of black and white gloss panels; several lie side by side, with an edge ramp kept apart. 24 mm high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from party import *
a = args()
root = start("dance-floor")
wh, bl = mat("panel_white", "#f4f2ec", .10, coat=.8), mat("panel_black", "#1a1a1d", .10, coat=.8); al = mat("metal_aluminium", "#c5c8cb", .35, metal=1); S = 1.20; n = 2; w = S / n
box("base", (S - .002, S - .002, .016), (0, 0, .0080), root, mat("board_dark", "#2e2a27", .8), bevel=.001)
for i in range(n):
    for j in range(n): box(f"panel_{i+1}_{j+1}", (w - .0060, w - .0060, .0076), (-S / 2 + w * (i + .5), -S / 2 + w * (j + .5), .0200), root, wh if (i + j) % 2 == 0 else bl, bevel=.0008)
for k in range(n + 1):
    p = -S / 2 + w * k; c = .0015 if k == 0 else -.0015 if k == n else 0; t = .0026 if c else .0052
    box(f"strip_x_{k+1}", (S - .002, t, .0066), (0, p + c, .0196), root, al, bevel=0)
    for j in range(n): box(f"strip_y_{k+1}_{j+1}", (t, w - .0058, .0066), (p + c, -S / 2 + w * (j + .5), .0196), root, al, bevel=0)
finish(a, {"02_gloss": dict(direction=(-.5, -1, .5), box=((-.6, -.6, 0), (0, -.1, .03)), lens=55)}, hero=(-.6, -1, .8))
