"""A six-storey block of flats for a street corner, 16 m on each side and 22 m high, with a glazed corner and shops at its foot. The front is on y = 0. Background only: windows lie on the walls and there is nothing inside."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *

a = args()
root = start("corner-flats")
W = D = 16.0; G, F, N = 4.2, 3.2, 5
H = G + F * N
B = House(W, D, root); base, body, trim, band = mat("render_clay", "#a8765a", .85, normal="paint_n.jpg", nstr=.3), mat("render_sand", "#e2cfae", .85, normal="paint_n.jpg", nstr=.3), mat("trim_white", "#f0ece3", .75), dark(); shop = mat("glass_shop", "#4f6f7c", .06, metal=.6); wood = mat("wood_door", "#7a4c2e", .55)
B.shell(H, body, .9, trim)
for s in ("front", "right", "back", "left"):
    B.side(s); L = B.len; o = .04 if s in ("front", "back") else 0
    B.box(base, (L + 2 * o, .08, G - .28), (0, 0, (G - .28) / 2)); B.box(trim, (L + .7 if o else L, .5, .3), (0, -.15 if o else -.10, G - .15)); B.box(trim, (L + (.3 if o else 0), .26, .26), (0, -.08, H + .02))
    for i in range(4):
        x = L * ((i + .5) / 4 - .5)
        if s == "front" and i == 3: B.box(trim, (2.0, .14, 2.9), (x, -.05, 1.45)); B.box(wood, (1.5, .06, 2.5), (x, -.12, 1.25)); B.box(band, (.03, .07, 2.5), (x, -.125, 1.25)); B.box(trim, (2.6, 1.0, .14), (x, -.50, 3.05))      # the way in to the flats
        elif s in ("front", "left") or i % 3: B.lite(x - 1.35, x + 1.35, .05 if i == (1 if s == "front" else 2) else .35, 3.2, 3, glass=shop); B.box(mat(f"awning_{'ab'[i % 2]}", ("#7d3b34", "#3f5f58")[i % 2], .8), (2.9, .9, .10), (x, -.50, 3.32))
        else: B.lite(x - .6, x + .6, 1.1, 2.6, 2)
        if s in ("front", "left") and i == (3 if s == "left" else 0): continue                                    # the glazed corner is here
        for k in range(N):
            z = G + F * k; big = (i + (s in ("right", "left"))) % 2 == 0
            if big:
                B.lite(x - 1.1, x + 1.1, z + .15, z + 2.55, 2); B.box(trim, (3.0, 1.1, .16), (x, -.55, z + .06)); B.box(base, (2.98, .07, .85), (x, -1.055, z + .56)); [B.box(base, (.07, .97, .85), (x + q * 1.455, -.535, z + .56)) for q in (-1, 1)]
            else: B.lite(x - .75, x + .75, z + .95, z + 2.55, 2, sill=trim)
for k in range(N):                                                                                         # the glazed corner, front left
    z = G + F * k
    for s, x in (("front", -5.9), ("left", 5.9)):
        B.side(s); B.box(blue(), (4.2 if s == "front" else 4.15, .06, 2.5), (x if s == "front" else x + .02, -.05, z + 1.55)); B.box(trim, (4.5, .34, .5), (x + (-.1 if s == "front" else .1), -.12, z + .10))
        for j in range(4): B.box(band, (.07, .12, 2.5), (x - 2.06 + 4.13 * j / 3, -.07, z + 1.55))
B.side("front"); B.box(trim, (4.6, 4.6, 1.5), (-5.9, 2.1, H + .75)); B.box(band, (4.75, 4.75, .14), (-5.9, 2.1, H + 1.57)); B.box(body, (5.0, 4.0, 2.6), (3.0, 9.0, H + 1.3)); B.box(trim, (5.3, 4.3, .15), (3.0, 9.0, H + 2.67))
B.done()

finish(a, {
    "02_closeup_corner": dict(direction=(-1, -1, .1), box=((-8, 0, 0), (-3, 4, 9)), lens=50),
    "03_roof": dict(direction=(.6, -1, .7), box=((-8, 0, 18), (8, 16, 23)), lens=50),
}, hero=(-.75, -1, .15))
