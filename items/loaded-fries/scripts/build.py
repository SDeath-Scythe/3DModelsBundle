"""A grey bowl heaped with fries under an orange sauce, a white sauce, herbs and crisp onions."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from dishes import *

a = args()
root = start("loaded-fries")
R = deep_bowl(root, clay("#a5a39e"), .088, .064, .042, .0052); rnd = random.Random(7); bm = bmesh.new(); fr = mat("fries_gold", "#ffd05e", .55, tex="bread_crumb.jpg")
dome = lambda x, y: .050 + .034 * max(0, 1 - (math.hypot(x, y) / .080) ** 2); field("fries_below", R(.020) + .0014, lambda x, y: .020 + .036 * max(0, 1 - (math.hypot(x, y) / .072) ** 2), root, mat("fries_shadow", "#5d3d14", .95), 16, 56)
def fry(p, d, L, w, tw):
    d = Vector(d).normalized(); s = d.cross(Vector((0, 0, 1))).normalized(); u = s.cross(d); s = Matrix.Rotation(tw, 3, d) @ s; u = Matrix.Rotation(tw, 3, d) @ u; b = rnd.uniform(-.0035, .0035); R_ = []
    for i, k in enumerate((.80, 1, 1, 1, 1, 1, .80)): t = (0, .03, .25, .5, .75, .97, 1)[i] - .5; c = Vector(p) + d * L * t + u * b * (1 - 4 * t * t); h = w / 2 * k * rnd.uniform(.95, 1.05); q = h * .72; R_.append([bm.verts.new(c + s * x + u * y) for x, y in ((-h, -q), (-q, -h), (q, -h), (h, -q), (h, q), (q, h), (-q, h), (-h, q))])
    for a_, b_ in zip(R_, R_[1:]): [bm.faces.new((a_[j], a_[(j + 1) % 8], b_[(j + 1) % 8], b_[j])) for j in range(8)]
    bm.faces.new(R_[0][::-1]); bm.faces.new(R_[-1])
for lay, (h, rad, n) in enumerate(((.0455, .074, 13), (.0525, .075, 14), (.0600, .071, 13), (.0675, .063, 11), (.0750, .051, 9), (.0825, .037, 6))):
    th = lay * 1.15 + .3
    for i in range(n):
        o_ = (i + .5) / n * 2 - 1; o_ *= rad * .93; c = math.sqrt(max(0, rad * rad - o_ * o_)); L = min(rnd.uniform(.052, .078), max(.030, 2 * c)); sl = rnd.uniform(-1, 1) * max(0, c - L / 2); a_ = th + rnd.uniform(-.16, .16); D = Vector((math.cos(th), math.sin(th), 0)); N_ = Vector((-D.y, D.x, 0)); p = N_ * o_ + D * sl; r_ = math.hypot(p.x, p.y) / .08
        d = Vector((math.cos(a_), math.sin(a_), rnd.uniform(-.10, .10))); d.z -= .55 * r_ * (1 if d.dot(Vector((p.x, p.y, 0))) > 0 else -1); fry((p.x, p.y, h - .006 * r_ * r_ + rnd.uniform(-.0015, .0015)), d, L, rnd.uniform(.0070, .0084), rnd.uniform(-.3, .3))
for t in (.3, .75, 1.9, 3.05, 4.4, 4.75, 5.6): fry((.064 * math.cos(t), .064 * math.sin(t), .062 + rnd.uniform(0, .008)), (math.cos(t + rnd.uniform(-.5, .5)), math.sin(t + rnd.uniform(-.5, .5)), rnd.uniform(.35, .9)), rnd.uniform(.045, .062), .0076, .3)
for i in range(27):                                                                                  # low against the wall, so that no gap shows below the heap
    t = 2 * math.pi * i / 27 + rnd.uniform(-.08, .08); z = (.033, .040, .046)[i % 3]; r = R(z) - .0115; e = t + math.pi / 2 + rnd.uniform(-.25, .25); fry((r * math.cos(t), r * math.sin(t), z), (math.cos(e), math.sin(e), rnd.uniform(-.25, .25)), rnd.uniform(.036, .046), rnd.uniform(.0070, .0084), .3)
f = from_bm("fries", bm, root, fr, smooth=35, uv=.16); qf = over(f, bpy.data.objects["fries_below"]); q = soft_over(qf, .003); qs = soft_over(qf, .008, 10); og = mat("sauce_orange", "#e58a1f", .22, coat=.4); wh = mat("sauce_white", "#fbf5e6", .35, coat=.3)
zig = lambda w, n, t, sh=0: [(lambda x, y: (x * math.cos(t) - y * math.sin(t), x * math.sin(t) + y * math.cos(t)))(w * (i / n * 2 - 1), sh + (1 if i % 2 else -1) * .92 * math.sqrt(max(0, w * w - (w * (i / n * 2 - 1)) ** 2)) * rnd.uniform(.75, 1)) for i in range(n + 1)]
for i, (x, y, r) in enumerate(((0, -.004, .030), (-.026, .018, .017), (.028, .014, .017))): puddle(f"sauce_{i+1}", (x, y), r, q, root, og, .0030, i + 2, .45, 14, 56)
drizzle("sauce_lines", zig(.056, 11, .5), qs, .0027, root, og, .3, 1.6); drizzle("sauce_white", zig(.050, 10, 1.9), lambda x, y: qs(x, y) + .0022, .0018, root, wh, .5, 1.4)
q2 = over(f, *[bpy.data.objects[n] for n in ("sauce_1", "sauce_2", "sauce_3", "sauce_lines", "sauce_white")]); scatter("herbs", spread(120, .058, q2, 4), root, herb("#4f7f34"), .0036, 4, "flake"); on = bmesh.new()
for x, y, z in [p for p in spread(52, .048, q2, 8) if p[2] > .055]:
    t0, k_, c_ = rnd.uniform(0, 6.28), rnd.uniform(1.6, 3.6), rnd.uniform(.0022, .0042); T_ = Matrix.Translation((x, y, z + .0009)) @ Matrix.Rotation(rnd.uniform(-.45, .45), 4, "X") @ Matrix.Rotation(rnd.uniform(-.45, .45), 4, "Y"); bm_tube(on, [T_ @ Vector((c_ * (math.cos(t0 + k_ * i / 8) - math.cos(t0)), c_ * 1.5 * (math.sin(t0 + k_ * i / 8) - math.sin(t0)), .0007 * math.sin(i))) for i in range(9)], rnd.uniform(.0007, .0011), 6)
one_uv(on, "onions", root, mat("onion_crisp", "#b9772f", .6), .05, smooth=60)
finish(a, {"02_closeup_top": dict(direction=(-.3, -1, .8), box=((-.05, -.05, .05), (.05, .05, .10)), lens=70),
           "03_closeup_bowl": dict(direction=(.4, -1, .2), box=((-.07, -.09, 0), (.09, .03, .085)), lens=65)}, hero=(-.45, -1, .68))
