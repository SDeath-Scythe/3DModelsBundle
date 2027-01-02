"""Two halves of an English muffin with ham, poached eggs and hollandaise on a black plate, with green leaves."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from dishes import *

a = args()
root = start("eggs-benedict")
lathe("plate", dish_prof(.130, .019, .117, .0052, .0135), root, matt(), 112, uv=.2); Z = .0068; rnd = random.Random(4)
ys = mat("sauce_yellow", "#f3c94b", .22, coat=.4); hm = mat("ham_pink", "#d98880", .45, coat=.2); mt = mat("muffin_toasted", "#f6cd94", .8, tex="bread_crumb.jpg")
for i, (x, y, n) in enumerate(((-.050, -.018, "left"), (.042, -.030, "right"))):
    p = smooth_path([(.0370, .0000, 0), (.0405, .0040, 0), (.0405, .0110, 0), (.0375, .0150, 0), (.0250, .0150, 0), (.0004, .0150, 0)], 7); m = lathe(f"muffin_{n}", [(0, 0)] + [(q[0], q[1]) for q in p[:-1]] + [(0, .0150)], root, mt, 110, (x, y, Z - .0003), smooth=60, uv=.12)
    for v in m.data.vertices: q = v.co; w = noise.noise(q * 150 + Vector((i, 0, 0))) * .0012 + noise.noise(q * 420) * .0007; r = math.hypot(q.x, q.y); v.co = q + (Vector((q.x / r, q.y / r, .8)) * w if r > .004 and q.z > .0006 else Vector())
    zz = Z + .0152; o = Vector((i * 4 + 1, 2, 0)); hz = lambda X, Y: (lambda r, t: zz + .0026 + (.0030 * math.sin(5 * t + 2 * i) - .0070 * max(0, (r - .040) / .01)) * max(0, min(1, (r - .020) / .022)))(math.hypot(X - x, Y - y), math.atan2(Y - y, X - x))
    Hh = field(f"ham_{n}", lambda t: .0455 * (1 + .09 * math.sin(3 * t + i) + .04 * math.sin(8 * t)), hz, root, hm, 20, 90, (x, y), skirt=.0018)
    e = poached(f"egg_{n}", (x, y, zz + .0020), root, i * 5 + 2, (.057, .053, .031)); q = soft_over(over(e, Hh, m), .005); dr = lambda t, s=i: .0255 * (1 + .10 * math.sin(2 * t + s) + .42 * max(0, math.sin(5 * t + s * 2 + .6)) ** 3 * (1 + .3 * math.sin(3 * t)))
    def sz(X, Y, x=x, y=y, q=q): t = math.atan2(Y - y, X - x); u = math.hypot(X - x, Y - y) / dr(t); return max(q(X, Y), Z) + .0030 * (1 - u ** 7) - .0008 * u ** 12 + .0011 * max(0, 1 - ((u - .86) / .14) ** 2)
    S = field(f"hollandaise_{n}", dr, sz, root, ys, 26, 110, (x, y)); q3 = over(S); scatter(f"paprika_{n}", spread(40, .016, q3, i + 3, (x, y)), root, mat("paprika", "#b5401c", .7), .0012, 3); C = bmesh.new()
    for X, Y, W in spread(16, .017, q3, i + 9, (x, y)): t = rnd.uniform(0, 6.28); d = Vector((math.cos(t), math.sin(t), rnd.uniform(-.1, .2))) * .0042; bm_tube(C, [Vector((X, Y, W + .0011)) - d, Vector((X, Y, W + .0011)) + d], .0011, 7)
    one_uv(C, f"chives_{n}", root, herb("#4f8a35"), .05, smooth=50)
L = bmesh.new(); ROC = [q[:2] for q in smooth_path([(0, .025, 0), (.28, .035, 0), (.37, .15, 0), (.44, .06, 0), (.56, .20, 0), (.64, .10, 0), (.80, .21, 0), (.93, .15, 0), (1, .005, 0)], 3)]
TOM = ((-.046, .081, .0115), (.058, .067, .0120), (.073, .044, .0110)); ST = bmesh.new(); k = 0; mc = Vector((.004, .062, 0))
while k < 30:
    t = rnd.uniform(0, 6.28); x, y = mc.x + rnd.gauss(0, .019), mc.y + rnd.gauss(0, .010); far = min(1, (Vector((x, y, 0)) - mc).length / .030); L_ = rnd.uniform(.032, .044); d = Vector((math.cos(t), math.sin(t) * .6, rnd.uniform(.10, .45) - .35 * far)).normalized(); p = Vector((x - .018 * math.cos(t), y - .012 * math.sin(t), Z + .003 + .0005 * k)); b = bmesh.new(); bm_leaf(b, p, d, L_, ROC, .18, .35, rnd.uniform(-.5, .5))
    if any((v.co - Vector((a_, c_, Z + r))).length < r + .0015 or (v.co.y < .020) for v in b.verts for a_, c_, r in TOM): b.free(); continue
    for v in b.verts: v.co.z = max(v.co.z, Z + .0010 + .0004 * (k % 4))
    e = -Vector((d.x, d.y, 0)).normalized(); S_ = [p + d * L_ * .10, p, p + e * .008 + Vector((0, 0, -.001)), p + e * rnd.uniform(.015, .020)]; S_[3].z = max(Z + .0012, p.z - .004); S_[2].z = (p.z + S_[3].z) / 2
    if all((Vector(q) - Vector((a_, c_, Z + r))).length > r + .0012 for q in S_ for a_, c_, r in TOM) and min(q.y for q in S_) > .020: bm_tube(ST, smooth_path(S_, 3), .0008, 5)
    bm_join(L, b); k += 1
one_uv(L, "leaves", root, herb("#4c7d33"), .05, smooth=40); one_uv(ST, "leaf_stems", root, herb("#4c7d33"), .05, smooth=60); T = bmesh.new()
for x, y, r in TOM: bm_ball(T, (x, y, Z + r - .0002), r, 20, 14)
one_uv(T, "tomatoes", root, mat("tomato_red", "#c5281c", .22, coat=.4), .05, smooth=180)
finish(a, {"02_closeup_egg": dict(direction=(-.5, -1, .40), box=((-.095, -.065, 0), (-.005, .025, .065)), lens=70),
           "03_closeup_leaves": dict(direction=(.3, -1, .9), box=((-.05, .03, 0), (.08, .10, .05)), lens=65)}, hero=(-.42, -1, .62))
