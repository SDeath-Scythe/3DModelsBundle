"""Three white bowls on a walnut board: green salad, hummus with oil and cut vegetables. Stands on z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
import food as F, random
a = args(); root = start("salad-bowls"); r = random.Random(5)
china = mat("ceramic_white", "#f6f5f1", .1, coat=.5); wood = mat("wood_walnut", "#ffffff", .42, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.3)
M = [mat("leaf_green", "#5c9a38", .45), mat("leaf_dark", "#3a6b2c", .45), mat("tomato", "#c9391f", .25, tex="food_skin.jpg", coat=.4), mat("cucumber_skin", "#3f6b33", .4), mat("cucumber_in", "#d3e3a9", .4, coat=.2), mat("hummus", "#e6cfa2", .55, tex="food_skin.jpg"), mat("oil", "#c99a1e", .08, coat=.6), mat("chickpea", "#d9b26a", .5), mat("carrot", "#e47a25", .45), mat("pepper_red", "#b4201c", .2, coat=.4), mat("olive", "#3b3324", .25, coat=.4), mat("paprika", "#a63d1c", .8)]
box("board", (.640, .220, .018), (0, 0, .009), root, wood, bevel=.004, seg=3, grain="x")
X = (-.205, 0, .205); Z = .0182
for i, x in enumerate(X): lathe(f"bowl_{i + 1}", [(0, 0), (.040, 0), (.043, .003), (.062, .018), (.084, .046), (.092, .072), (.0915, .0735), (.0885, .0725), (.080, .048), (.058, .022), (.036, .010), (0, .010)], root, china, 64, loc=(x, 0, Z), smooth=60)
bm = bmesh.new()
F.blob(bm, (.150, .150, .070), (X[0], 0, Z + .040), (0, 0, 0), 3, .10, 3, 3, 1, flat=.45)
for i in range(46):
    t, d = r.uniform(0, 360), .066 * math.sqrt(r.random()); q = math.radians(t); F.leaf(bm, r.uniform(.040, .058), r.uniform(.026, .038), (X[0] + (d - .018) * math.cos(q), (d - .018) * math.sin(q), Z + .080 - .018 * (d / .066) ** 2 + r.uniform(-.004, .006)), (r.uniform(-30, 30), r.uniform(-32, 14), t + r.uniform(-60, 60)), i, 0 if r.random() < .68 else 1, .20, .22)
for i in range(7): t = r.uniform(0, 6.28); d = .055 * math.sqrt((i + .5) / 7); F.blob(bm, (.024, .024, .022), (X[0] + d * math.cos(i * 2.4), d * math.sin(i * 2.4), Z + .096 - .020 * (d / .06) ** 2), (0, 0, 0), i, .02, 1, 2, 2)
for i in range(6): t = i * 1.9 + .6; F.disc(bm, .0165, .003, (X[0] + .046 * math.cos(t), .046 * math.sin(t), Z + .088), (r.uniform(-28, 28), r.uniform(-28, 28), 0), 3, 4, 20)
inner = [(0, .010), (.036, .010), (.058, .022), (.080, .048), (.0885, .0725)]                     # nothing sticks out through the bowl
for v in bm.verts:
    d = math.hypot(v.co.x - X[0], v.co.y)
    for (r0, z0), (r1, z1) in zip(inner, inner[1:]):
        if r0 <= d < r1: v.co.z = max(v.co.z, Z + z0 + (z1 - z0) * (d - r0) / (r1 - r0) + .0025)
# hummus: a swirl with a well of oil
n, L = 72, []
for k in range(15):
    q = .0868 * k / 14; row = []
    for j in range(n): t = 2 * math.pi * j / n; row.append((X[1] + q * math.cos(t), q * math.sin(t), Z + .058 + .012 * math.exp(-((q - .050) / .017) ** 2) - .003 * math.exp(-(q / .02) ** 2) + .0024 * math.sin(3 * t + q * 150) * min(1, q / .03) * (1 - q / .0868) ** .3))
    L.append([bm.verts.new(p) for p in row] if k else [bm.verts.new((X[1], 0, Z + .0550))])
for j in range(n): f = bm.faces.new((L[0][0], L[1][j], L[1][(j + 1) % n])); f.material_index = 5
for A, B in zip(L[1:], L[2:]):
    for j in range(n): f = bm.faces.new((A[j], B[j], B[(j + 1) % n], A[(j + 1) % n])); f.material_index = 5
F.disc(bm, .030, .0030, (X[1], 0, Z + .0572), (0, 0, 0), 6, n=40, soft=.6)
for i in range(9): t = i * 2.4; d = .017 * math.sqrt(i / 9); F.blob(bm, (.0105, .0100, .0095), (X[1] + d * math.cos(t), d * math.sin(t), Z + .0625), (0, 0, i * 50), i, .06, 2, 2, 7)
for i in range(120): t, d = r.uniform(0, 6.28), r.gauss(.055, .010); F.blob(bm, (.0016, .0016, .0007), (X[1] + d * math.cos(t), d * math.sin(t), Z + .0585 + .012 * math.exp(-((d - .050) / .017) ** 2)), (0, 0, 0), i, 0, 1, 1, 11)
for i in range(4): F.leaf(bm, .020, .010, (X[1], 0, Z + .067), (0, -14, 90 * i + 20), i, 1)
# cut vegetables stand in the third bowl
F.blob(bm, (.152, .152, .060), (X[2], 0, Z + .036), (0, 0, 0), 5, .03, 2, 3, 4, flat=.40)
for v in bm.verts:
    d = math.hypot(v.co.x - X[2], v.co.y)
    for (r0, z0), (r1, z1) in zip(inner, inner[1:]):
        if r0 <= d < r1: v.co.z = max(v.co.z, Z + z0 + (z1 - z0) * (d - r0) / (r1 - r0) + .0025)
def stick(x, y, m, t, h):
    b = bmesh.new(); bm_box(b, (.0105, .0105, h), (0, 0, h / 2), bevel=.0012, seg=1); b.transform(F.place((x, y, Z + .030), (r.uniform(-7, 7) - y * 260, r.uniform(-7, 7) + (x - X[2]) * 260, t))); F.add(bm, b, m)
for i in range(52):
    t = i * 2.39996; d = .064 * math.sqrt((i + .5) / 52); x, y = d * math.cos(t), d * math.sin(t); s = math.degrees(math.atan2(y, x)) % 360; stick(X[2] + x, y, 8 if s < 120 else 4 if s < 240 else 9, r.uniform(0, 90), r.uniform(.075, .095))
from_bm("salads", bm, root, M, smooth=60, uv=.10)
outward("salads")
both_sides("salads")
finish(a, {"02_salad": dict(direction=(-.2, -1, .9), box=((-.30, -.09, .03), (-.02, .09, .12)), lens=70), "03_vegetables": dict(direction=(.3, -1, .8), box=((.10, -.09, .03), (.31, .09, .13)), lens=70)}, hero=(-.35, -1, .7))
