"""A row of four small shops with flats above, 14.4 m wide, 9 m deep and 8.2 m high, to stand across the road from a hotel. The front is on y = 0. The shops have a shallow room with goods behind clear glass. The rest is background: there is nothing inside."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *
from lettering import letters
a = args()
root = start("shop-row")
W, D, G, H = 14.4, 9.0, 3.9, 3.5
B = House(W, D, root); cream, white_, trim = plaster(), white(), mat("render_sand", "#cdb48c", .88, normal="paint_n.jpg", nstr=.35)
shopglass = mat("glass_shop", "#b9ccd1", .04, alpha=.20)
inside, wood_, tiles = mat("shop_wall", "#e9dfcd", .8, emit="#ffdca8", estr=.35), mat("shop_wood", "#9a6b42", .6), mat("shop_floor", "#8d8478", .7)
goods = [mat(f"goods_{n}", c, .6) for n, c in (("red", "#c4473f"), ("green", "#5f9150"), ("yellow", "#e0ab3e"), ("blue", "#3f7fb0"), ("cream", "#efe6d2"), ("brown", "#a8652f"))]
ball = lambda m, c, q, flat=1: B.add(m, lambda b: bmesh.ops.create_icosphere(b, subdivisions=1, radius=q, matrix=Matrix.Translation(c) @ Matrix.Diagonal((1, 1, flat, 1))))


def shop(x, word, board, rnd):
    """What you see through the glass: a room 1.6 m deep with a counter, shelves and simple goods."""
    B.box(inside, (3.30, .05, 2.95), (x, 1.90, 1.475)); B.box(tiles, (3.30, 1.70, .04), (x, 1.06, .02)); B.box(inside, (3.30, 1.70, .05), (x, 1.06, 2.96))
    for q in (-1.63, 1.63): B.box(inside, (.05, 1.66, 2.95), (x + q, 1.07, 1.475))
    if word == "CAFE":
        B.box(wood_, (1.9, .50, 1.0), (x - .55, 1.45, .52)); B.box(goods[4], (2.0, .60, .05), (x - .55, 1.42, 1.045)); B.box(dark(), (.50, .36, .42), (x - .95, 1.45, 1.28)); B.box(board, (1.5, .03, .75), (x - .5, 1.86, 2.05))
        for q in range(5): B.add(goods[4], lambda b, q=q: bm_cyl(b, .05, 1.07, 1.17, 10, c=(x - .4 + .16 * q, 1.40, 0)))
        B.add(wood_, lambda b: bm_cyl(b, .36, .72, .75, 20, c=(x + 1.0, .75, 0))); B.add(dark(), lambda b: bm_cyl(b, .03, .04, .72, 8, c=(x + 1.0, .75, 0)))
        for q in (-.52, .42): B.add(board, lambda b, q=q: bm_cyl(b, .17, .42, .47, 14, c=(x + 1.0 + q, .85, 0))); B.add(dark(), lambda b, q=q: bm_cyl(b, .02, .04, .42, 8, c=(x + 1.0 + q, .85, 0)))
    elif word == "PHARMACY":
        for k in range(5):
            z = .35 + .45 * k; B.box(goods[4], (3.1, .30, .03), (x, 1.72, z)); u = x - 1.5
            while u < x + 1.40: w = rnd.uniform(.08, .18); h = rnd.uniform(.12, .30); B.box(rnd.choice((goods[4], goods[1], goods[3], goods[4], board)), (w - .01, .16, h), (u + w / 2, 1.70, z + .015 + h / 2)); u += w
        B.box(goods[4], (1.5, .45, .95), (x + .6, 1.10, .515)); B.box(board, (1.52, .02, .16), (x + .6, .865, .78))
    elif word == "BAKERY":
        for k in range(4):
            z = .55 + .42 * k; B.box(wood_, (3.0, .42, .03), (x, 1.62, z))
            for q in range(13): ball(goods[5] if (q + k) % 4 else goods[2], (x - 1.38 + .23 * q, 1.58, z + .07), rnd.uniform(.08, .105), .65)
        B.box(wood_, (2.2, .45, .75), (x - .3, .85, .415)); B.box(goods[4], (2.3, .52, .04), (x - .3, .85, .81))
        for q in range(6): ball(goods[5], (x - 1.2 + .36 * q, .85, .89), .13, .6)
    else:
        for k in range(2):
            for q in range(5):
                c = (x - 1.24 + .62 * q, .62 + .55 * k, .42 + .34 * k); m = goods[(q * 2 + k) % 3 if q != 2 else 5]; B.box(wood_, (.56, .46, .24), (c[0], c[1], c[2])); B.box(wood_, (.50, .40, c[2] - .14), (c[0], c[1], (c[2] - .14) / 2 + .02))
                for u in range(5):
                    for v in range(4): ball(m, (c[0] - .21 + .105 * u, c[1] - .15 + .10 * v, c[2] + .13 + rnd.uniform(0, .03)), .058)
        for k in range(3): B.box(goods[4], (3.1, .28, .03), (x, 1.73, 1.35 + .42 * k)); [B.box(rnd.choice(goods), (.15, .15, rnd.uniform(.18, .30)), (x - 1.42 + .19 * q, 1.70, 1.35 + .42 * k + .13)) for q in range(16)]


import random
rnd = random.Random(7)
S = [("CAFE", "#7a3b2e"), ("PHARMACY", "#2f7f5b"), ("BAKERY", "#c58a2c"), ("MARKET", "#2f5f94")]
xs = [-W / 2 + 3.6 * (i + .5) for i in range(4)]
B.wall(G, trim, [(x - 1.50, x + 1.50, 0, 2.95) for x in xs])
B.wall(H + .8, cream, [(x + d - .55, x + d + .55, G + .85, G + 2.55) for x in xs for d in (-.85, .85)], z0=G)
for i, (x, (word, col)) in enumerate(zip(xs, S)):
    board = mat(f"sign_{word.lower()}", col, .5); s = 1 if i % 2 else -1
    B.box(shopglass, (2.98, .012, 2.64), (x, .15, 1.60)); shop(x, word, board, rnd); B.box(dark(), (3.0, .16, .28), (x, .14, .14))
    for q in (-1.47, 1.47): B.box(dark(), (.06, .08, 2.95), (x + q, .15, 1.475))
    B.box(dark(), (3.0, .08, .06), (x, .15, 2.92)); B.box(dark(), (3.0, .07, .05), (x, .15, 2.25))
    for q in (s * .45, s * 1.42): B.box(dark(), (.06, .09, 2.25), (x + q, .15, 1.125))
    B.box(silver(), (.03, .06, .60), (x + s * .56, .09, 1.05))
    B.box(board, (3.36, .14, .62), (x, -.07, 3.42), .01); B.box(white_, (3.44, .18, .05), (x, -.09, 3.755), .005)
    letters(f"word_{word.lower()}", word, .36, root, mat("sign_white", "#f4f4f1", .35), (x, -.144, 3.42), res=5)
    for k in range(8):                              # striped awning, open at the ends
        a0 = x - 1.60 + .40 * k; m = board if k % 2 else white_
        B.poly(m, [(-.10, 3.06), (-1.25, 2.62), (-1.25, 2.44), (-1.27, 2.44), (-1.27, 2.64), (-.10, 3.09)], a0, a0 + .40, plane="yz")
    for q in (-1.58, 1.58): B.box(dark(), (.03, 1.16, .03), (x + q, -.67, 2.60))
    B.box(trim, (.34, .10, G - .001), (x - 1.8 + (.17 if i == 0 else 0), -.05, G / 2 - .0005))
    for d in (-.85, .85):
        z0, z1 = G + .85, G + 2.55; B.window(x + d - .55, x + d + .55, z0, z1, 2, 1, sill=white_)
        for q in (-1, 1): B.box(white_, (.12, .06, z1 - z0 + .12), (x + d + q * .61, -.03, (z0 + z1) / 2 + .06))
        B.box(white_, (1.50, .14, .14), (x + d, -.07, z1 + .19))
B.box(trim, (.34, .10, G - .001), (W / 2 - .17, -.05, G / 2 - .0005))
B.box(white_, (W + .16, .20, .16), (0, -.10, G + .08), .01); B.box(white_, (W + .16, .14, .12), (0, -.07, G + H - .06), .01)
for s in ("right", "back", "left"):
    B.side(s); n = 3; c = [B.len * ((i + .5) / n - .5) for i in range(n)]
    B.wall(G + H + .8, cream, [(x - .5, x + .5, G + .95, G + 2.45) for x in c])
    for x in c: B.window(x - .5, x + .5, G + .95, G + 2.45, 2, 1, sill=white_)
B.roof(G + H, trim, .8, white_)
B.side("front")
for i, x in enumerate((-4.6, 2.2)): cyl(f"tank_{i+1}", .55, 1.25, (x, 5.6, G + H + .14), root, white_, 28, bev=.05); B.box(dark(), (1.0, 1.0, .14), (x, 5.6, G + H + .07))
B.box(trim, (2.2, 2.6, 2.3), (5.0, 6.4, G + H + 1.15)); B.box(white_, (2.4, 2.8, .12), (5.0, 6.4, G + H + 2.36))
B.done()

finish(a, {
    "02_closeup_shops": dict(direction=(-.5, -1, .1), box=((-7.2, -1.3, 0), (0, 0, 4.4)), lens=50),
    "03_corner_and_roof": dict(direction=(.8, -1, .7), lens=50),
}, hero=(-.55, -1, .22))
