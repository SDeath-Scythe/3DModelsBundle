"""A cream three-storey house with a flat roof and a room on the roof, 11 m wide and 9 m deep: a sister of `flat-house`, so that a street doesn't repeat one house. The front is on y = 0. Background only: windows lie on the walls and there is nothing inside."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *

a = args()
root = start("flat-house-b")
W, D, F = 11.0, 9.0, 3.3
H = 3 * F; PX = -2.6                               # PX: where the porch stands
B = House(W, D, root); w1, trim, wood, rail = plaster(), white(), mat("door_green", "#3f5f58", .5), dark()
B.shell(H, w1, .85, trim)
B.box(w1, (4.2, 1.8, 3.2), (PX, -.9, 1.6)); B.box(trim, (3.9, 1.65, .02), (PX, -.825, 3.21))                    # the porch, with a terrace on it behind a low wall
B.box(w1, (4.2, .15, 1.0), (PX, -1.725, 3.7)); B.box(trim, (4.36, .25, .10), (PX, -1.725, 4.25))
for q in (-1, 1): B.box(w1, (.15, 1.65, 1.0), (PX + q * 2.025, -.825, 3.7)); B.box(trim, (.25, 1.6, .10), (PX + q * 2.055, -.80, 4.25))
B.box(mat("shade_deep", "#4a4038", .9), (2.7, .04, 2.75), (PX, -1.79, 1.375)); B.box(wood, (1.5, .05, 2.4), (PX, -1.82, 1.2)); B.box(rail, (.03, .06, 2.4), (PX, -1.825, 1.2)); B.box(trim, (3.0, .24, .10), (PX, -1.86, 2.85)); B.box(trim, (3.4, 1.0, .14), (PX, -2.3, .07))
for s in ("front", "right", "back", "left"):
    B.side(s); L = B.len; f = s == "front"
    xs = (3.6, 1.2, -2.6) if f else (-3.4, 0, 3.4) if s == "back" else (-2.6, 1.8)
    for k in (0, 1, 2):
        for x in xs:
            if f and x < 0: k and B.lite(x - 1.1, x + 1.1, F * k + (.05 if k == 1 else .9), F * k + 2.45, 2, sill=trim if k == 2 else None); continue
            B.lite(x - .62, x + .62, F * k + 1.0, F * k + 2.45, 2, sill=trim)
    B.box(trim, (L + (.10 if s in ("front", "back") else 0), .06, .16), (0, -.02, 2 * F + .02)); B.box(trim, (L + (.10 if s in ("front", "back") else 0), .06, .16), (0, -.02, F + .02)) if not f else B.box(trim, (6.0, .06, .16), (2.5, -.02, F + .02))
B.side("front"); B.box(w1, (4.4, 3.8, 2.7), (2.4, 6.0, H + 1.35)); B.box(trim, (4.7, 4.1, .16), (2.4, 6.0, H + 2.76)); B.box(wood, (.95, .05, 2.05), (1.4, 4.085, H + 1.03))
B.done()

finish(a, {
    "02_closeup_door": dict(direction=(-.5, -1, .15), box=((-5, -2, 0), (1, 0, 4.2)), lens=50),
    "03_roof": dict(direction=(.5, -1, .8), box=((-5, 0, 9), (5, 9, 13)), lens=50),
}, hero=(-.6, -1, .3))
