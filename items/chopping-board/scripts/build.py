"""Wooden chopping board with a chef's knife, a cut tomato, herbs and a small bowl of lemon halves. Stands on z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
import food as F, random
a = args(); root = start("chopping-board"); r = random.Random(2)
wood = mat("wood_honey", "#ffffff", .5, tex="wood_honey.jpg"); steel = mat("metal_steel", "#d5d7d8", .12, metal=1); black = mat("plastic_black", "#1f1f21", .5); china = mat("ceramic_white", "#f6f5f1", .1, coat=.5)
M = [mat("tomato", "#c03a22", .28, tex="food_skin.jpg", coat=.4), mat("tomato_in", "#d9694a", .35, coat=.3), mat("leaf_green", "#4f8a34", .5), mat("lemon", "#eec53a", .45, tex="food_skin.jpg"), mat("lemon_in", "#f7e79a", .35, coat=.3), mat("stalk", "#8aa85a", .5), mat("seed", "#e8c36a", .4)]
prism("board", rounded_rect(.460, .300, .018, 6), 0, .024, root, wood, plane="xy", bevel=.004, seg=3); Z = .0242
k = empty("knife", root, (.095, -.095, Z)); k.rotation_euler.z = math.radians(14)
bm = bmesh.new(); L = [(-.200, .000), (-.196, .008), (-.150, .024), (-.080, .036), (0, .040), (0, -.004), (-.080, -.006), (-.150, -.005)]      # blade lies flat, edge to -Y
P = [(-.205, .030), (-.170, .034), (0, .036), (0, -.010), (-.060, -.0105), (-.120, -.004), (-.170, .012)]
bm_prism(bm, P, .0004, .0022, plane="xy"); from_bm("knife_blade", bm, root, steel, parent=k)
sec = lambda x, w, h, y: [Vector((x, y + u, .0068 + v)) for u, v in rounded_rect(w, h, h * .4, 5)]
loft("knife_handle", [sec(-.002, .030, .013, .020), sec(.012, .026, .013, .021), sec(.060, .024, .013, .021), sec(.105, .029, .013, .019), sec(.116, .022, .010, .018)], root, black, smooth=45, parent=k)
for i in range(3): cyl(f"knife_rivet_{i + 1}", .0032, .0003, (.026 + .030 * i, .021, .0133), root, steel, 14, parent=k)
bm = bmesh.new()
for i in range(7):                                          # tomato slices that lean on each other
    F.disc(bm, .031 - .0006 * abs(i - 2), .0050, (-.150 + .0125 * i, .030 + .002 * i, Z + .0005 + .0012 * min(i, 4)), (0, -24 if i else 0, 8), 0, 1, 32)
F.blob(bm, (.066, .066, .054), (-.040, .066, Z + .025), (0, 0, 0), 3, .025, 1.4, 3, 0, dent=.16)
for q in range(5): F.leaf(bm, .020, .006, (-.040, .066, Z + .0500), (0, 4, 72 * q), q, 2, .05, .1)
for q in range(70):                                         # chopped herbs and a bunch
    t, d = r.uniform(0, 6.28), .045 * math.sqrt(r.random()); F.leaf(bm, r.uniform(.007, .013), r.uniform(.005, .009), (.095 + d * 1.2 * math.cos(t), .075 + d * .8 * math.sin(t), Z + .010 * (1 - d / .045) * r.random() + .001), (r.uniform(-25, 25), r.uniform(-20, 10), r.uniform(0, 360)), q, 2)
for q in range(9): F.sweep(bm, [(0, 0), (.05, .004), (.10, 0)], [.0011] * 3, 5, 5, F.place((-.185 + .004 * q, -.065 + .003 * (q % 4), Z + .0020 + .0016 * (q % 3)), (0, -3, r.uniform(-9, 14))))
for q in range(26): F.leaf(bm, .020, .015, (-.100 + r.uniform(-.018, .050), -.050 + r.uniform(-.026, .030), Z + r.uniform(.003, .014)), (r.uniform(-30, 30), r.uniform(-25, 5), r.uniform(-60, 60)), q, 2)
from_bm("vegetables", bm, root, M, smooth=60, uv=.08)
c = (.300, .040); lathe("bowl", [(0, 0), (.034, 0), (.036, .003), (.055, .018), (.066, .042), (.0650, .0432), (.0625, .0420), (.052, .021), (.032, .007), (0, .006)], root, china, 56, loc=(*c, 0), smooth=60)
bm = bmesh.new()
for x, y, z, e in ((-.024, -.010, .030, (24, -10, 0)), (.024, .004, .032, (-10, 22, 40)), (-.002, .030, .034, (-30, 0, 80)), (.002, .000, .050, (12, 8, 20))):
    b = bmesh.new(); F.blob(b, (.050, .050, .056), (0, 0, 0), (0, 0, 0), x * 90, .02, 2, 3, 3)
    for v in b.verts: v.co.z = min(v.co.z, .004)
    ms = {}; F.disc(b, .0225, .0012, (0, 0, .0036), (0, 0, 0), 4, 4, 24)
    b.transform(F.place((c[0] + x, c[1] + y, z), e)); V = {v: bm.verts.new(v.co) for v in b.verts}
    for f in b.faces: g = bm.faces.new([V[v] for v in f.verts]); g.material_index = f.material_index; g.smooth = True
    b.free()
from_bm("lemons", bm, root, M, smooth=60, uv=.08)
finish(a, {"02_the_board": dict(direction=(-.3, -1, 1), box=((-.23, -.15, .0), (.23, .15, .06)), lens=65)}, hero=(-.4, -1, .75))
