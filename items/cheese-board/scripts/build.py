"""Round oak board with a wheel of cheese with one wedge cut out, cheese cubes, dates, walnuts and crackers. Stands on z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
import food as F, random
a = args(); root = start("cheese-board"); r = random.Random(9)
wood = mat("wood_honey", "#ffffff", .5, tex="wood_honey.jpg")
M = [mat("cheese_rind", "#e3c078", .6, tex="food_skin.jpg"), mat("cheese_in", "#f7e7b4", .5), mat("cheese_white", "#fbf7ea", .6), mat("date", "#4a2413", .3, tex="food_skin.jpg", coat=.35), mat("cracker", "#d9a765", .8, tex="food_skin.jpg"), mat("walnut", "#9c6f43", .75, tex="food_skin.jpg"), mat("cheese_orange", "#eda33b", .45), mat("leaf_green", "#4f8a34", .5)]
prism("board", [(.185 * math.cos(t), .185 * math.sin(t)) for t in (2 * math.pi * j / 80 for j in range(80))], 0, .018, root, wood, plane="xy", bevel=.004, seg=3)
box("grip", (.090, .052, .0170), (.215, 0, .0090), root, wood, bevel=.004, seg=3, grain="x")
Z = .0182; bm = bmesh.new()
def wheel(cx, cy, R, H, a0, a1, rind, inn, n=40):
    b = bmesh.new(); P = [(cx, cy)] + [(cx + R * math.cos(t), cy + R * math.sin(t)) for t in (math.radians(a0 + (a1 - a0) * j / n) for j in range(n + 1))]
    lo, hi = [b.verts.new((*p, Z)) for p in P], [b.verts.new((*p, Z + H)) for p in P]
    fs = [(b.faces.new(lo[::-1]), rind), (b.faces.new(hi), rind)] + [(b.faces.new((lo[i], lo[(i + 1) % len(P)], hi[(i + 1) % len(P)], hi[i])), inn if i in (0, len(P) - 1) else rind) for i in range(len(P))]
    ids = {f: m for f, m in fs}
    for f, m in ids.items(): f.material_index = m
    bmesh.ops.bevel(b, geom=[e for e in b.edges if e.calc_face_angle(0) > .7], offset=.0022, segments=2, profile=.5, affect="EDGES", clamp_overlap=True)
    V = {v: bm.verts.new(v.co) for v in b.verts}
    for f in b.faces: g = bm.faces.new([V[v] for v in f.verts]); g.material_index = f.material_index
    b.free()
wheel(-.062, .050, .078, .042, 305, 625, 0, 1); wheel(-.030, -.012, .074, .040, 268, 302, 0, 1)
def cube(x, y, z, t, m, s=.017):
    b = bmesh.new(); bm_box(b, (s, s, s), (0, 0, 0), bevel=.0014, seg=1); b.transform(F.place((x, y, z), (0, 0, t))); F.add(bm, b, m)
for i in range(15): k = i // 9; x, y = (i % 3, i // 3) if i < 9 else ((i - 9) % 2, (i - 9) // 2 ); cube(.052 + .021 * x + .010 * k + r.uniform(-.002, .002), .064 + .021 * y + .009 * k - (.010 if k else 0), Z + .0086 + .0174 * k, r.uniform(-14, 14), 2 if (i * 7) % 3 else 6)
for i in range(13): t = i * 2.4; d = .034 * math.sqrt(i / 10); k = i > 9; F.blob(bm, (.036, .019, .018), ((-.105 + d * math.cos(t)) if not k else -.105 + .012 * (i - 11), (-.070 + .8 * d * math.sin(t)) if not k else -.070, Z + .0088 + .015 * k), (0, 0, r.uniform(0, 180)), i, .07, 3, 3, 3)
for i in range(9): F.disc(bm, .024, .0042, (.050 + .0115 * i, -.050 - .0060 * i + .001 * i * i, Z + .0212 + .0006 * i), (0, 62, -25), 4, n=24)
for i in range(9): t = i * 2.4; d = .022 * math.sqrt(i / 9 + .05); F.blob(bm, (.024, .019, .015), (.010 + d * math.cos(t), -.118 + d * math.sin(t), Z + .0072), (r.uniform(-20, 20), r.uniform(-20, 20), r.uniform(0, 360)), i, .22, 4.5, 3, 5)
for i in range(5): F.leaf(bm, .034, .017, (.020 + .003 * i, .010, Z + .003), (0, -12, 72 * i), i, 7)
from_bm("cheese_and_fruit", bm, root, M, smooth=55, uv=.10)
finish(a, {"02_closeup": dict(direction=(-.35, -1, .8), box=((-.15, -.13, .01), (.15, .12, .07)), lens=70)}, hero=(-.4, -1, .75))
