"""White plate with a cooked breakfast: two fried eggs, grilled tomatoes, cucumber, white cheese, olives, beans and flat bread. Stands on z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
import food as F, random
a = args(); root = start("breakfast-plate"); r = random.Random(6)
china = mat("china_white", "#f7f5f0", .16, coat=.5); line = mat("metal_gold", "#b8935a", .3, metal=1)
M = [mat("egg_white", "#fbf8ee", .35, coat=.3), mat("egg_yolk", "#f3a21c", .2, coat=.6), mat("tomato", "#c03a22", .28, tex="food_skin.jpg", coat=.4), mat("tomato_in", "#d9694a", .35, coat=.3), mat("cucumber_skin", "#3f6b33", .4), mat("cucumber_in", "#d3e3a9", .4, coat=.2), mat("cheese_white", "#fbf7ea", .6), mat("olive", "#3b3324", .25, coat=.4), mat("beans", "#8a4b2a", .35, coat=.3), mat("bread_flat", "#e3bd86", .8, tex="food_skin.jpg"), mat("leaf_green", "#4f8a34", .5), mat("egg_edge", "#d9a860", .5)]
R = .140; z0 = .0058
lathe("plate", [(0, .0035), (.078, .0035), (.080, 0), (.086, 0), (.088, .0040), (.100, .0110), (R - .003, .0190), (R, .0202), (R + .0002, .0212), (R - .002, .0220), (.100, .0135), (.088, .0068), (.082, .0056), (0, .0056)], root, china, 96, smooth=60)
lathe("plate_line", [(R - .008, .0207), (R - .006, .0213), (R - .006, .0206), (R - .008, .0200)], root, line, 96, smooth=60)
bm = bmesh.new()
for e, (x, y) in enumerate(((-.030, -.022), (.030, -.040))):   # eggs
    n = 48; prof = ((1.0, .0004, 11), (.985, .0028, 11), (.90, .0044, 0), (.70, .0052, 0), (.36, .0062, 0)); o = Vector((e * 5, 0, 0)); L = []
    for k, h, mi in prof: L.append([bm.verts.new((x + (.043 * k * (1 + .22 * k * noise.noise(Vector((math.cos(t) * 1.3, math.sin(t) * 1.3, 0)) + o))) * math.cos(t), y + (.040 * k * (1 + .22 * k * noise.noise(Vector((math.cos(t) * 1.3, math.sin(t) * 1.3, 0)) + o))) * math.sin(t), z0 + h + .0008 * noise.noise(Vector((k * 6, t * 3, e))))) for t in (2 * math.pi * j / n for j in range(n))])
    for (A, B), p in zip(zip(L, L[1:]), prof):
        for j in range(n): f = bm.faces.new((A[j], A[(j + 1) % n], B[(j + 1) % n], B[j])); f.material_index = p[2]
    bm.faces.new(L[-1]); F.blob(bm, (.034, .034, .024), (x + .003, y + .002, z0 + .0060), (0, 0, 0), e, .01, 1, 3, 1, flat=.3)
def half(x, y, t):
    F.blob(bm, (.050, .050, .044), (x, y, z0 + .017), (0, 0, t), t, .02, 1.5, 3, 2, flat=None); F.disc(bm, .0212, .0016, (x, y, z0 + .0262), (0, 0, t), 2, 3, 28)
    for k in range(4): q = math.radians(90 * k + t); F.blob(bm, (.011, .007, .0025), (x + .0115 * math.cos(q), y + .0115 * math.sin(q), z0 + .0278), (0, 0, 90 * k + t), k, .1, 2, 1, 1)
bm_t = len(bm.verts)
half(-.058, .046, 20); half(-.012, .066, 70)
# cut the tomatoes flat at the top
for v in list(bm.verts)[bm_t:]:
    if v.co.z > z0 + .0300: v.co.z = z0 + .0262
for i in range(4): F.disc(bm, .0190, .0042, (.036 + .010 * i, .066 - .0125 * i, z0 + .0040 + .0010 * i), (16, 0, -52), 4, 5, 24)
for x, y, t in ((.083, -.023, 15), (.082, .002, 50)): b = bmesh.new(); bm_box(b, (.024, .022, .016), (0, 0, 0), bevel=.0015, seg=1); b.transform(F.place((x, y, z0 + .0110), (0, 0, t))); F.add(bm, b, 6)
for x, y in ((.052, -.066), (.066, -.056), (.040, -.078)): F.blob(bm, (.019, .015, .015), (x, y, z0 + .0080), (0, 0, x * 3000), x * 99, .02, 1, 2, 7)
for i in range(34): t = r.uniform(0, 6.28); d = .026 * math.sqrt(r.random()); F.blob(bm, (.0125, .0078, .0074), (-.076 + d * math.cos(t), -.006 + d * math.sin(t) * .8, z0 + .0045 + .008 * (1 - d / .026) * r.random()), (r.uniform(-20, 20), 0, r.uniform(0, 360)), i, .03, 2, 1, 8)
for i in range(5): F.leaf(bm, .030, .018, (.004 + .004 * i, .032, z0 + .006), (0, -10 - 8 * i, 60 * i), i, 10)
from_bm("food", bm, root, M, smooth=60, uv=.08)
bm = bmesh.new()                                            # a folded flat bread leans on the rim
for k in range(2):
    M4 = F.place((-.020 + .016 * k, .100 + .010 * k, .024 + .0085 * k), (14, -4, 8 - 14 * k)); n = 20; C = [Vector((0, -.052, 0))] + [Vector((.075 * math.cos(t), -.052 + .080 * math.sin(t), 0)) for t in (math.radians(38 + 104 * j / n) for j in range(n + 1))]
    A = [[bm.verts.new(M4 @ (p * (1 if q in (1, 2) else .97) + Vector((0, 0, h + .002 * noise.noise(p * 50 + Vector((0, 0, k * 5))))))) for p in C] for q, h in enumerate((0, .002, .006, .008))]
    for P_, Q_ in zip(A, A[1:]):
        for j in range(len(C)): bm.faces.new((P_[j], P_[(j + 1) % len(C)], Q_[(j + 1) % len(C)], Q_[j]))
    bm.faces.new(A[0][::-1]); bm.faces.new(A[-1])
bmesh.ops.recalc_face_normals(bm, faces=bm.faces); from_bm("flat_bread", bm, root, M[9], smooth=50, uv=.14)
outward("food")
both_sides("food")
finish(a, {"02_food": dict(direction=(-.3, -1, 1.1), box=((-.10, -.08, .0), (.10, .09, .04)), lens=70)}, hero=(-.35, -1, .8))
