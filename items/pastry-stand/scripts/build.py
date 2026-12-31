"""Three plates on a brass post: croissants below, muffins in the middle and small cakes on top. Stands on z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
import food as F, random
a = args(); root = start("pastry-stand"); r = random.Random(3)
china = mat("ceramic_white", "#f6f5f1", .1, coat=.5); brass = mat("brass_brushed", "#c8a45c", .3, metal=1)
M = [mat("bread_crust", "#ffffff", .5, tex="food_crust.jpg", coat=.15), mat("cake_dark", "#6e4327", .8, tex="food_skin.jpg"), mat("cream", "#fbf4e4", .5), mat("berry", "#a3222f", .25, coat=.4), mat("paper_case", "#e9d9bb", .85), mat("pistachio", "#8fa24c", .8, tex="food_skin.jpg"), mat("glaze", "#4a2717", .2, coat=.6)]
Z = (.012, .145, .262); RR = (.150, .118, .086)
for i, (z, R) in enumerate(zip(Z, RR)):
    lathe(f"plate_{i + 1}", [(.0052, 0), (R * .55, 0), (R - .012, .003), (R - .001, .0105), (R, .0118), (R - .002, .0126), (R - .013, .0066), (R * .55, .0042), (.0052, .0042)] + [(.0052, 0)], root, china, 72, loc=(0, 0, z), smooth=50)
lathe("foot", [(0, 0), (.055, 0), (.056, .003), (.050, .006), (.014, .010), (.012, .0122), (0, .0122)], root, brass, 48, smooth=50)
cyl("post", .0045, .335, (0, 0, .012), root, brass, 20)
for i, z in enumerate(Z): lathe(f"collar_{i + 1}", [(.004, .0040), (.011, .0040), (.011, .0070), (.007, .0100), (.004, .0100)], root, brass, 24, loc=(0, 0, z), smooth=40)
tube("ring", [(.024 * math.cos(t), 0, .368 + .024 * math.sin(t)) for t in (2 * math.pi * j / 32 for j in range(32))], .0034, root, brass, 10, closed=True)
bm = bmesh.new()
for i in range(7): t = 360 / 7 * i; F.croissant(bm, (.098 * math.cos(math.radians(t)), .098 * math.sin(math.radians(t)), Z[0] + .0045), (0, 0, t + 90 + r.uniform(-9, 9)), .80, 0)
for i in range(6):
    t = math.radians(60 * i + 10); x, y, z = .076 * math.cos(t), .076 * math.sin(t), Z[1] + .0046; n = 36; k = (0, 1)[i % 2]
    R0 = [[bm.verts.new((x + (q + .0011 * (-1) ** j) * math.cos(2 * math.pi * j / n), y + (q + .0011 * (-1) ** j) * math.sin(2 * math.pi * j / n), z + h)) for j in range(n)] for q, h in ((.0185, 0), (.0255, .030))]
    for j in range(n): bm.faces.new((R0[0][j], R0[0][(j + 1) % n], R0[1][(j + 1) % n], R0[1][j])).material_index = 4
    bm.faces.new(R0[0][::-1]).material_index = 4; F.blob(bm, (.060, .060, .042), (x, y, z + .030), (0, 0, 40 * i), i + 2, .07, 2.4, 3, k, flat=.25)
    for q in range(7): s = r.uniform(0, 6.28); d = .021 * math.sqrt(r.random()); F.blob(bm, (.006, .005, .004), (x + d * math.cos(s), y + d * math.sin(s), z + .0495 - 11 * d * d), (0, 0, q * 40), q, .1, 2, 1, 6 if k == 0 else 5)
for i in range(6):
    t = math.radians(60 * i); x, y, z = .053 * math.cos(t), .053 * math.sin(t), Z[2] + .0044; k = i % 2
    F.disc(bm, .0195, .010, (x, y, z), mi=0 if k else 1, soft=.1); F.disc(bm, .0195, .004, (x, y, z + .0100), mi=2, soft=.3); F.disc(bm, .0195, .008, (x, y, z + .0140), mi=0 if k else 1, soft=.1); F.disc(bm, .0190, .0035, (x, y, z + .0220), mi=2 if k else 6, soft=.6)
    F.blob(bm, (.013, .013, .012), (x, y, z + .0300), (0, 0, 0), i, .06, 3, 2, 3 if k else 5)
from_bm("pastries", bm, root, M, smooth=60, uv=.10)
finish(a, {"02_cakes": dict(direction=(-.4, -1, .45), box=((-.10, -.10, .14), (.10, .05, .31)), lens=70)}, hero=(-.4, -1, .4))
