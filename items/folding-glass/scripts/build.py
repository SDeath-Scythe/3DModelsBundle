"""A wall of four frameless glass leaves, 3.2 m wide, below a white wall band. Slim black rails hold them at the top and the foot, and they fold in pairs to the sides."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("folding-glass")
W, H, Z = 3.20, WALL_H, 2.95; m = black(); Y = .125
box("wall_band", (W, .25, H - Z), (0, .125, (H + Z) / 2), root, white(), bevel=0, uv=1.2)
box("track_top", (W, .110, .060), (0, Y, Z - .0302), root, m, bevel=.002); box("track_floor", (W, .060, .010), (0, Y, .0050), root, steel(), bevel=.001)
for s, n in ((-1, "left"), (1, "right")): box(f"post_{n}", (.040, .100, Z - .0710), (s * (W / 2 - .0200), Y, .0104 + (Z - .0710) / 2), root, m, bevel=.002)
LW, LH, Z0, T = (W - .084) / 4, Z - .0860, .0140, .034                     # one leaf: its width and height, where it starts, and how thick its rails are
def leaf_(n, parent, side, out):
    """One leaf from its hinge line: side = 1 goes to the right, -1 to the left. out = 1 when the next hinge lies behind."""
    w = LW - .006; c = side * LW / 2; k = dict(parent=parent)
    box(f"glass_{n}", (w, .010, LH - .0700), (c, 0, Z0 + LH / 2 + .010), root, clear(), bevel=0, **k)
    box(f"rail_foot_{n}", (w, T, .080), (c, 0, Z0 + .040), root, m, bevel=.002, **k); box(f"rail_top_{n}", (w, T, .060), (c, 0, Z0 + LH - .030), root, m, bevel=.002, **k)
    return k
for nA, nB, x, s in ((1, 2, -W / 2 + .042, 1), (4, 3, W / 2 - .042, -1)):
    a1 = empty(f"leaf_{nA}", root, (x, Y, 0)); leaf_(nA, a1, s, 1)
    a2 = empty(f"leaf_{nB}", root, (s * LW, 0, 0), a1); leaf_(nB, a2, s, 1)
    for z, n in ((Z0 + .040, "foot"), (Z0 + LH - .030, "top")): rod(f"hinge_{nB}_{n}", .0075, .050, (s * LW, -T / 2 - .0060, z), root, steel(), 16, parent=a1)
    for d, n in ((-1, "outside"), (1, "inside")):
        rod(f"knob_{nB}_{n}", .020, .030, (s * (LW - .070), d * .0204, 1.05), root, steel(), 24, .003, axis="y", parent=a2)
    for z, n in ((Z0 + .040, "foot"), (Z0 + LH - .030, "top")): rod(f"jamb_hinge_{nA}_{n}", .0075, .050, (0, -T / 2 - .0060, z), root, steel(), 16, parent=a1)
finish(a, {"02_closeup_knobs": dict(direction=(-.6, -1, .3), box=((-.25, 0, .8), (.25, .2, 1.3)), lens=70),
           "03_closeup_foot": dict(direction=(-.7, -1, .6), box=((-1.6, 0, 0), (-.7, .25, .5)), lens=70)}, hero=(-.5, -1, .2))
