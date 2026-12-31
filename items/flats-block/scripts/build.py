"""A block of flats, 16 m wide, 12 m deep and about 20 m high: five floors with balconies over a ground floor with an entrance. The front is on y = 0. Background only: there is nothing inside."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *

a = args()
root = start("flats-block")
W, D, G, F, N = 16.0, 12.0, 3.4, 3.1, 5
H = G + F * N
B = House(W, D, root); cream, white_, base = plaster(), white(), mat("render_terracotta", "#a8694c", .88, normal="paint_n.jpg", nstr=.35)
rail = mat("metal_dark", "#31363c", .4, metal=.6)
fl = [G + F * i for i in range(N)]
B.wall(G, base, [(-1.3, 1.3, 0, 2.6)] + [(x - .8, x + .8, 1.0, 2.4) for x in (-6, -3.6, 3.6, 6)])
B.wall(F * N + .9, cream, [(x - 1.1, x + 1.1, z + .06, z + 2.36) for x in (-5.2, 5.2) for z in fl] + [(x - .55, x + .55, z + .95, z + 2.36) for x in (-2.1, 2.1) for z in fl] + [(-.45, .45, z + .60, z + 2.70) for z in fl], z0=G)
for x in (-6, -3.6, 3.6, 6): B.window(x - .8, x + .8, 1.0, 2.4, 3, 1, sill=white_)
B.window(-1.3, 1.3, 0, 2.6, 4, 1); B.box(white_, (3.4, 1.5, .18), (0, -.72, 2.86), .01); B.box(white_, (3.0, .9, .10), (0, -.45, .05))
for q in (-1.45, 1.45): B.box(white_, (.20, .20, 2.76), (q, -1.30, 1.38))
for z in fl:
    for s in (-1, 1):
        x = s * 5.2; B.window(x - 1.1, x + 1.1, z + .06, z + 2.36, 2, 1)
        B.box(white_, (3.6, 1.40, .16), (x, -.70, z - .02), .01)
        B.box(base, (3.6, .10, .62), (x, -1.35, z + .37)); B.box(rail, (3.6, .06, .05), (x, -1.35, z + 1.02))
        for q in (-1.77, 1.77): B.box(base, (.06, 1.30, .62), (x + q, -.65, z + .37)); B.box(rail, (.05, 1.32, .05), (x + q, -.66, z + 1.02))
        for i in range(7): B.box(rail, (.03, .03, .32), (x - 1.77 + .59 * i, -1.35, z + .84))
        B.window(s * 2.1 - .55, s * 2.1 + .55, z + .95, z + 2.36, 2, 1, sill=white_)
    B.window(-.45, .45, z + .60, z + 2.70, 1, 3)
for s in (-1, 1): B.box(white_, (.30, .18, F * N + .9), (s * 1.05, -.09, G + (F * N + .9) / 2))
B.box(white_, (W + .1, .10, .14), (0, -.05, G + .0)); 
for s in ("right", "back", "left"):
    B.side(s); n = 4 if s == "back" else 3; c = [B.len * ((i + .5) / n - .5) for i in range(n)]
    if s != "back":
        B.wall(G, base, [(x - .8, x + .8, 1.0, 2.4) for x in c])
        for x in c: B.window(x - .8, x + .8, 1.0, 2.4, 3, 1, sill=white_)
    else: B.wall(G, base)
    B.box(white_, (B.len + (.10 if s == "back" else -.002), .10, .14), (0, -.05, G)); B.wall(F * N + .9, cream, [(x - .6, x + .6, z + .95, z + 2.36) for x in c for z in fl], z0=G)
    for z in fl:
        for x in c: B.window(x - .6, x + .6, z + .95, z + 2.36, 2, 1, sill=white_)
B.roof(H, base, .9, white_); B.side("front")
B.box(cream, (4.4, 4.0, 2.6), (0, 7.4, H + 1.3)); B.box(white_, (4.7, 4.3, .14), (0, 7.4, H + 2.67))
for i, (x, y) in enumerate(((-5.4, 6), (-4.0, 6), (5.0, 8.2))): cyl(f"tank_{i+1}", .58, 1.35, (x, y, H + .20), root, white_, 28, bev=.05); B.box(rail, (1.1, 1.1, .20), (x, y, H + .10))
for i, x in enumerate((3.4, 6.0)):                        # dishes that look up to the south
    lathe(f"dish_{i+1}", [(0, 0), (.20, .02), (.36, .065), (.46, .11), (.455, .12), (.35, .078), (.20, .032), (0, .012)], root, white_, 28, smooth=40); o = bpy.data.objects[f"dish_{i+1}"]
    o.data.transform(Matrix.Translation((x, 2.4, H + 1.25)) @ Matrix.Rotation(math.radians(48), 4, "X")); cyl(f"dish_post_{i+1}", .035, 1.23, (x, 2.42, H), root, rail, 12)
B.done()

finish(a, {
    "02_closeup_balconies": dict(direction=(-.5, -1, .1), box=((-7.2, -1.4, 6), (0, 0, 13)), lens=50),
    "03_roof": dict(direction=(.6, -1, .7), box=((-8, 0, 17), (8, 12, 22)), lens=50),
}, hero=(-.6, -1, .15))
