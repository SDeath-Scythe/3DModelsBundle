"""A garden fountain: eleven rough stone slabs piled on each other with water running down over their edges into a round white basin with pebbles."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("stacked-fountain")
rnd = random.Random(5); s1, s2 = mat("stone_slab", "#d2cabd", .78, tex="concrete.jpg"), mat("stone_slab_dark", "#a8a29a", .78, tex="concrete.jpg"); w = mat("water_clear", "#cfe6ea", .04, alpha=.13); N = 64; V = Vector
lathe("basin", [(0, 0), (.56, 0), (.575, .012), (.60, .225), (.592, .240), (.535, .240), (.527, .230), (.515, .040), (0, .040)], root, plaster(), 72)
cyl("foot_stone", .225, .130, (0, 0, .0402), root, s2, 32, bev=.012)
z = .1705; S = []
def rough(t, u, i): return 0 if u in (0, 1) else .030 * abs(noise.noise(V((3.5 * math.cos(t), 3.5 * math.sin(t), 5 * u + 7 * i)))) + .012 * abs(noise.noise(V((11 * math.cos(t), 11 * math.sin(t), 9 * u + 3 * i))))
R0 = [.345, .300, .335, .275, .315, .262, .290, .225, .262, .205, .175]; H = [.115, .060, .105, .072, .050, .120, .062, .098, .048, .092, .055]
for i, (R, h) in enumerate(zip(R0, H)):
    q = [rnd.uniform(0, 6.28) for _ in range(4)]; o = (rnd.uniform(-.030, .030), rnd.uniform(-.030, .030)) if 0 < i < 10 else (0, 0)
    k_ = rnd.choice((5, 6, 7)); A = [(2 * math.pi * (j + rnd.uniform(-.28, .28)) / k_ + q[0], rnd.uniform(.80, 1.02)) for j in range(k_)]      # the flat sides of a broken slab
    f = (lambda R, q, o, A: lambda t: 1.06 * R * sum((max(math.cos(t - a_), .05) / d_) ** 9 for a_, d_ in A) ** (-1 / 9) * (1 + .016 * math.sin(9 * t + q[1]) + .010 * math.sin(17 * t + q[2])) + o[0] * math.cos(t) + o[1] * math.sin(t))(R, q, o, A); S.append((f, z, z + h)); rings = []
    for u, inset in ((0, .045), (.10, .018), (.30, .004), (.52, .010), (.72, .0), (.90, .010), (1, .034)):
        rings.append([((f(t) - inset - rough(t, u, i)) * math.cos(t), (f(t) - inset - rough(t, u, i)) * math.sin(t), z + h * u) for t in [2 * math.pi * j / N for j in range(N)]])
    loft(f"slab_{i+1:02d}", rings, root, s1 if i % 3 else s2, smooth=38, uv=.55); z += h + .0006
zw = .205; w2 = mat("water_stream", "#dcecef", .05, alpha=.16, normal="paint_n.jpg", nstr=.9); foam = mat("water_foam", "#f7fbfb", .7, alpha=.75)
from mathutils.bvhtree import BVHTree
vs, fs = [], []
for ob in [o_ for o_ in bpy.data.objects if o_.name.startswith("slab_")]: n0 = len(vs); vs += [tuple(v.co) for v in ob.data.vertices]; fs += [[n0 + q for q in p_.vertices] for p_ in ob.data.polygons]
T = BVHTree.FromPolygons(vs, fs); ztop = z; drops = bmesh.new()
def out(t, h):
    """How far the stones reach at this angle and height."""
    q = T.ray_cast(V((math.cos(t), math.sin(t), h)), V((-math.cos(t), -math.sin(t), 0)))[0]; return math.hypot(q.x, q.y) if q else 0
def lid(t, r_, h):
    """The height of the stone under this place."""
    q = T.ray_cast(V((r_ * math.cos(t), r_ * math.sin(t), h)), V((0, 0, -1)))[0]; return q.z if q else h
def drop(t, r_, h, s_): b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=1, radius=1); bm_join(drops, b, Matrix.Translation((r_ * math.cos(t), r_ * math.sin(t), h)) @ Matrix.Diagonal((s_, s_, s_ * .4, 1)))
def thread(name, way, half, up):
    """One thread of water. It lies on the stones, falls free under an edge, slowly draws back to the stone and lands on the next slab that sticks out."""
    st = .008; n_ = round((ztop - .006 - zw) / st); rows = []; cur = None
    for e in (-1, 0, 1):
        col = []; cur = None
        for i in range(n_ + 1):
            h = ztop - .006 - (ztop - .006 - zw) * i / n_; rr = .27; w_ = half * (1 + .30 * math.sin(23 * h + way(0))) / rr; t = way(h) + e * w_; lift = up + (0 if e else .0024); r_ = out(t, h) + lift
            if cur is None: land = [(r_ * .35, t, ztop + .002 * (e == 0) + .0022), (r_ - .010, t, ztop + .002 * (e == 0) + .0022)]
            elif r_ > cur + .010: y = lid(t, r_ - .010, h + .05) + lift - .001; land = [(cur + .001, t, y), (r_ - .003, t, y)]
            else: land = [(max(r_, cur - .0012), t, h + st * .66), (max(r_, cur - .0024), t, h + st * .33)]
            if cur and r_ > cur + .022 and e and rnd.random() < .8: drop(t + e * .02, cur + .004, land[0][2], rnd.uniform(.003, .006))
            r_ = r_ if cur is None else max(r_, cur - .0036 + .25 * (up - .004)); col += land + [(r_, t, h)]; cur = r_
        rows.append(col)
    bm = bmesh.new(); lay = bm.loops.layers.uv.new("UVMap"); G = [[bm.verts.new((r_ * math.cos(t), r_ * math.sin(t), h)) for r_, t, h in c] for c in rows]
    for a_ in (0, 1):
        for b_ in range(len(rows[0]) - 1):
            q_ = bm.faces.new((G[a_][b_], G[a_ + 1][b_], G[a_ + 1][b_ + 1], G[a_][b_ + 1]))
            for l, (x_, y_) in zip(q_.loops, ((a_, b_), (a_ + 1, b_), (a_ + 1, b_ + 1), (a_, b_ + 1))): l[lay].uv = (x_ * .16, y_ * .035)
    bmesh.ops.dissolve_degenerate(bm, dist=1e-6, edges=bm.edges[:]); from_bm(name, bm, root, w2, smooth=70, keep_uv=True); return cur, way(zw)
for i in range(11):
    t0, ph = -2.9 + .571 * i + rnd.uniform(-.14, .14), rnd.uniform(0, 6)
    for k_ in range(2 + i % 2):
        r_, t = thread(f"water_{i+1:02d}_{k_+1}", lambda h, k_=k_, g=rnd.uniform(.07, .12): t0 + .11 * math.sin(7 * h + ph) + g * (k_ - .5) * (.35 + math.sin(13 * h + ph + k_)), rnd.uniform(.0035, .0075), .0040 + .0015 * k_)
        for _ in range(8): drop(t + rnd.uniform(-.06, .06), r_ + rnd.uniform(-.010, .028), zw + .001, rnd.uniform(.004, .009))
one_uv(drops, "foam", root, foam, smooth=180)
lathe("water_basin", [(0, zw), (.5225, zw)], root, w, 72)
stones("pebbles", -.53, .53, -.53, .53, .054, .032, root, mat("stone_pebble", "#dcd6ca", .8), seed=3, keep=lambda x, y: .245 < math.hypot(x, y) < .480)
finish(a, {"02_closeup_water": dict(direction=(-.6, -1, .3), box=((-.35, -.4, .55), (.25, 0, 1.1)), lens=60),
           "03_closeup_basin": dict(direction=(-.5, -1, .8), box=((-.6, -.6, 0), (.3, 0, .35)), lens=55)}, hero=(-.6, -1, .30))
