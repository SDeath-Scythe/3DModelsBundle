"""Three steel pans of hot food that sit in the chafing dishes: rice, scrambled eggs with tomatoes, and grilled vegetables. Each pan is a part of its own. The rims are on z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
import food as F, random
a = args(); root = start("hot-dishes"); r = random.Random(12)
steel = mat("metal_steel", "#d5d7d8", .12, metal=1)
M = [mat("rice", "#ffffff", .7, tex="food_rice.jpg"), mat("egg_scrambled", "#f5cf58", .5, tex="food_skin.jpg", coat=.15), mat("tomato", "#c9391f", .25, tex="food_skin.jpg", coat=.4), mat("pepper_red", "#b4301c", .25, coat=.4), mat("courgette_skin", "#40662c", .4), mat("courgette_in", "#dcdf9c", .45, tex="food_skin.jpg"), mat("pepper_yellow", "#e9ac25", .25, coat=.4), mat("aubergine", "#3c2135", .3, coat=.3), mat("mushroom", "#c9a57c", .6, tex="food_skin.jpg"), mat("leaf_green", "#4f8a34", .5), mat("raisin", "#5a2f1c", .4), mat("almond", "#dcb27a", .6)]
W, D = .488, .328
def rr(g, z): return [Vector((x, y, z)) for x, y in rounded_rect(W - 2 * g, D - 2 * g, .034, 6)]
for i, x in enumerate((-.60, 0, .60)):
    p = empty(f"pan_{i + 1}", root, (x, 0, 0)); loft(f"pan_{i + 1}_steel", [rr(.0125, -.0012), rr(0, -.0012), rr(0, 0), rr(.012, .0002), rr(.016, -.004), rr(.018, -.030), rr(.0195, -.030), rr(.0175, -.004)], root, steel, cap=False, closed=True, smooth=40, parent=p)
    bm = bmesh.new(); NX, NY = 44, 30; G = []; hw, hd = W / 2 - .0172, D / 2 - .0172
    amp, f, m = ((.014, 16, 0), (.016, 34, 1), (.006, 20, 5))[i]
    for j in range(NY + 1):
        G.append([])
        for k in range(NX + 1):
            u, v = 2 * k / NX - 1, 2 * j / NY - 1; e = min(1, (1 - abs(u) ** 6) * 1.6) * min(1, (1 - abs(v) ** 6) * 1.6); q = Vector((u * hw * f, v * hd * f, i * 9))
            G[-1].append(bm.verts.new((u * hw, v * hd, -.012 + (.016 if i == 0 else .008) * e + amp * e * (noise.noise(q) + (.5 * noise.noise(q * 2.3) if i == 1 else 0)))))
    def keep(v):                                            # the pan's corners are round, so the food's are too
        v.co.x = max(-hw, min(hw, v.co.x)); v.co.y = max(-hd, min(hd, v.co.y)); a_, b_ = abs(v.co.x) - (hw - .033), abs(v.co.y) - (hd - .033)
        if a_ > 0 and b_ > 0 and math.hypot(a_, b_) > .033: q_ = .033 / math.hypot(a_, b_); v.co.x = math.copysign(hw - .033 + a_ * q_, v.co.x); v.co.y = math.copysign(hd - .033 + b_ * q_, v.co.y)
    for row in G:
        for v in row: keep(v)
    for A, B in zip(G, G[1:]):
        for k in range(NX): bm.faces.new((A[k], A[k + 1], B[k + 1], B[k])).material_index = m
    top = lambda x_, y_: G[min(NY, max(0, round((y_ / hd + 1) / 2 * NY)))][min(NX, max(0, round((x_ / hw + 1) / 2 * NX)))].co.z
    P = lambda: (r.uniform(-.93, .93) * hw, r.uniform(-.90, .90) * hd)
    if i == 0:
        for q in range(90): x_, y_ = P(); k = q % 3; F.blob(bm, (.012, .008, .006) if k else (.016, .008, .0035), (x_, y_, top(x_, y_) + .001), (r.uniform(-20, 20), r.uniform(-20, 20), r.uniform(0, 360)), q, .10, 2, 1, 10 if k else 11)
        for q in range(16): x_, y_ = P(); F.leaf(bm, .022, .012, (x_, y_, top(x_, y_) + .001), (0, -12, r.uniform(0, 360)), q, 9)
    if i == 1:
        for q in range(150): x_, y_ = P(); d = r.uniform(.022, .044); F.blob(bm, (d, d * .8, d * .55), (x_, y_, top(x_, y_) + .001), (r.uniform(-25, 25), r.uniform(-25, 25), r.uniform(0, 360)), q, .16, 2.5, 2, 1)
        for q in range(26): x_, y_ = P(); F.blob(bm, (.018, .013, .010), (x_, y_, top(x_, y_) + .012), (r.uniform(-25, 25), 0, r.uniform(0, 360)), q, .08, 2, 2, 2)
        for q in range(30): x_, y_ = P(); F.leaf(bm, .012, .007, (x_, y_, top(x_, y_) + .016), (0, -8, r.uniform(0, 360)), q, 9)
    if i == 2:
        for q in range(120):
            u = (q * .61803) % 1 * 2 - 1; v = r.uniform(-.88, .88); x_, y_ = u * .92 * hw, v * hd; z = top(x_, y_) + .003 + .012 * r.random(); t = (r.uniform(-26, 26), r.uniform(-26, 26), r.uniform(0, 360)); k = q % 6
            if k in (0, 1): F.disc(bm, .021, .0075, (x_, y_, z), t, 4, 5, 20)
            elif k == 5: F.blob(bm, (.032, .032, .020), (x_, y_, z + .006), t, q, .04, 1.5, 2, 8, flat=.15)
            else:
                b = bmesh.new(); bm_box(b, (.042, .017, .0065), (0, 0, 0), bevel=.0025, seg=2)
                for w_ in b.verts: w_.co.z += 9 * w_.co.x ** 2
                b.transform(F.place((x_, y_, z + .006), t)); F.add(bm, b, (0, 0, 3, 6, 7)[k])
    for v in bm.verts: keep(v)
    box(f"pan_{i + 1}_floor", (W - .040, D - .040, .001), (0, 0, -.0295), root, steel, bevel=0, parent=p)
    from_bm(f"pan_{i + 1}_food", bm, root, M, smooth=60, uv=.10, parent=p)
outward("pan_1_food", "pan_2_food")
both_sides("pan_1_steel", "pan_2_steel", "pan_3_steel")
finish(a, {"02_rice": dict(direction=(-.2, -1, .9), box=((-.85, -.16, -.03), (-.35, .16, .03)), lens=70), "03_eggs": dict(direction=(0, -1, .9), box=((-.25, -.16, -.03), (.25, .16, .03)), lens=70), "04_vegetables": dict(direction=(.2, -1, .9), box=((.35, -.16, -.03), (.85, .16, .03)), lens=70)}, hero=(-.2, -1, .8), lift=.04)
