"""Three narrow houses joined in a row, each with its own colour and height, 18 m wide and 9 m deep. The front is on y = 0. Background only: windows lie on the walls and there is nothing inside."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *

a = args()
root = start("house-terrace")
F, D = 3.2, 9.0
looks = [(-6, 2, plaster(), "#5b7a78"), (0, 3, white(), "#7a4c2e"), (6, 2.0, mat("render_rose", "#d3a489", .85, normal="paint_n.jpg", nstr=.3), "#3f5a6e")]
trim, rail = mat("trim_white", "#f0ece3", .75), dark()
for i, (x0, n, m, d) in enumerate(looks):
    n = int(n); H = F * n + .2; B = House(6.0, D, root); door = mat(f"door_{'abc'[i]}", d, .5)
    B.shell(H, m, .8, trim)
    for s in ("front", "back"):
        B.side(s)
        for k in range(n):
            for x in (-1.55, 1.45):
                if s == "front" and k == 0 and x > 0:
                    B.box(trim, (1.5, .10, 2.65), (x, -.03, 1.325)); B.box(door, (1.1, .04, 2.35), (x, -.075, 1.175)); B.box(rail, (.04, .06, .3), (x - .4, -.11, 1.1)); B.box(trim, (1.9, .9, .15), (x, -.45, .075)); continue
                if i == 1 and k == 1 and s == "front" and x < 0: B.lite(x - .58, x + .58, F + .16, F + 2.55, 2); continue      # the way out to the balcony
                B.lite(x - .58, x + .58, F * k + 1.0, F * k + 2.55, 2, sill=trim)
                if i != 1: 
                    for q in (-1, 1): B.box(door, (.42, .05, 1.5), (x + q * .83, -.04, F * k + 1.78))
            if k: B.box(trim, (6.0, .07, .14), (0, -.03, F * k + .05))
    if i == 1:                                                                                              # the tall one has a balcony
        B.side("front"); B.box(trim, (4.6, 1.1, .14), (0, -.55, F + .07)); B.box(rail, (4.6, .05, .06), (0, -1.06, F + 1.1))
        for j in range(24): B.box(rail, (.022, .022, .95), (-2.28 + 4.56 * j / 23, -1.06, F + .61))
        for q in (-1, 1): B.box(rail, (.05, 1.02, .06), (q * 2.275, -.53, F + 1.1))
    if abs(x0) > 1:                                                                                         # the free end walls have windows too
        B.side("left" if x0 < 0 else "right")
        for k in range(n): B.lite(-.55, .55, F * k + 1.0, F * k + 2.55, 2, sill=trim)
    B.side("front"); B.box(m, (2.6, 2.6, 2.3), (1.2, 6.6, H + 1.15)); B.box(trim, (2.8, 2.8, .14), (1.2, 6.6, H + 2.37))
    for k, (mm, b) in B.bm.items(): from_bm(f"{k}_{i+1}", b, root, mm, smooth=0, uv=1.2, loc=(x0, 0, 0))

finish(a, {
    "02_closeup_doors": dict(direction=(-.4, -1, .1), box=((-4, -1, 0), (4, 0, 5)), lens=50),
    "03_roofs": dict(direction=(.5, -1, .8), box=((-9, 0, 6), (9, 9, 12)), lens=50),
}, hero=(-.6, -1, .25))
