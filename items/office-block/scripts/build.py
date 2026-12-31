"""An office block, 18 m wide, 14 m deep and about 24 m high: six floors of blue glass between white floor bands and slim uprights. The front is on y = 0. Background only: there is nothing inside."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *

a = args()
root = start("office-block")
W, D, G, F, N = 18.0, 14.0, 4.4, 3.6, 5
H = G + F * N
B = House(W, D, root); pale = mat("panel_white", "#e9e8e4", .55, normal="paint_n.jpg", nstr=.15); grey = mat("panel_grey", "#5d646b", .5, metal=.3)
B.box(grey, (W - .5, D - .5, H - .02), (0, D / 2, H / 2))                    # the core behind the glass
for s in ("front", "right", "back", "left"):
    B.side(s); L = B.len; side = s in ("left", "right"); n = round(L / 1.5); w = L / n
    B.box(blue(), (L - .30, .02, H - G - .02), (0, .20, (H + G) / 2)); B.box(mat("glass_shop", "#4f6f7c", .06, metal=.6), (L - .30, .02, G), (0, .20, G / 2))
    for i in range(N + 1):
        z = G + F * i; q = 0 if not side else .28
        B.box(pale, (L - 2 * q, .28, .95 if i < N else 1.30), (0, .14, z + (.0 if i < N else .20)), .01)
        if i < N: B.box(dark(), (L - .5, .05, .05), (0, .17, z + 1.75))
    for i in range(1, n): B.box(dark() if i % 2 else silver(), (.07, .14 if i % 2 else .40, H - G - .5), (-L / 2 + w * i, .12 if i % 2 else -.02, (H + G) / 2 - .2))
    for i in range(1, n, 2): B.box(dark(), (.06, .06, G - .47), (-L / 2 + w * i, .17, (G - .47) / 2))
    if not side:
        for i in (-1, 1): B.box(pale, (.72, .72, H + .87), (i * (L / 2 - .345), .345, (H + .87) / 2), .01)
B.side("front")
B.box(pale, (6.0, 2.6, .30), (0, -1.1, 3.35), .01); B.box(bronze(), (6.06, .05, .16), (0, -2.40, 3.35))
for i in (-1, 1): B.box(silver(), (.16, .16, 3.2), (i * 2.7, -2.1, 1.6)); B.box(silver(), (.05, .06, .9), (i * .12, .10, 1.15))
for i in (-1.6, 0, 1.6): B.box(dark(), (.08, .10, 2.7), (i, .15, 1.35))
B.box(dark(), (3.28, .10, .08), (0, .15, 2.72))
B.box(grey, (W - .6, D - .6, .2), (0, D / 2, H)); B.box(pale, (7.0, 5.0, 2.8), (-2.0, 8.0, H + 1.5)); B.box(grey, (7.3, 5.3, .16), (-2.0, 8.0, H + 2.98))
for i in range(9): B.box(grey, (.10, .06, 2.3), (-4.8 + .7 * i, 5.48, H + 1.5))
cyl("mast", .06, 4.0, (3.6, 9.0, H + .1), root, silver(), 12)
B.done()

finish(a, {
    "02_closeup_entrance": dict(direction=(-.5, -1, .1), box=((-4, -2.4, 0), (4, 0, 7)), lens=50),
    "03_roof": dict(direction=(.6, -1, .7), box=((-9, 0, 20), (9, 14, 25.6)), lens=50),
}, hero=(-.6, -1, .15))
