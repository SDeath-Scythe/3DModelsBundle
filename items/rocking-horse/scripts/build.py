"""A wooden rocking horse with a red saddle and a wool mane. 0.85 m long, 0.68 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from play import *
a = args()
root = start("rocking-horse")
wd, rd, dk = wood(), paint("coral"), dark(); ml = mat("wool_cream", "#efe2c8", .95, normal="velvet_n.jpg", nstr=.5, sheen=.5)
h = empty("horse", root, (0, 0, .9000)); Z = -.9000
body = smooth_path([(-.235, .330, 0), (-.245, .400, 0), (-.200, .450, 0), (-.060, .435, 0), (.060, .445, 0), (.130, .500, 0), (.160, .590, 0), (.205, .665, 0), (.240, .675, 0), (.265, .640, 0), (.335, .590, 0), (.350, .560, 0), (.325, .535, 0), (.270, .540, 0), (.245, .490, 0), (.235, .410, 0), (.200, .335, 0), (.050, .315, 0), (-.120, .318, 0), (-.220, .320, 0)], 6)
holed("body", [(p[0], p[1]) for p in body], [], -.050, .050, root, wd, bevel=.014, loc=(0, 0, Z), parent=h)
rk = lambda x: 1.30 - math.sqrt(1.30 ** 2 - x * x)                    # the runners are part of a big circle
for s in (-1, 1):
    k = 1 if s < 0 else 2; y = s * .145; n = 30
    lo = [(-.425 + .85 * i / n, rk(-.425 + .85 * i / n) + .0004) for i in range(n + 1)]; hi = [(x, z + .050) for x, z in lo]; holed(f"runner_{k}", lo + hi[::-1], [], y - .014, y + .014, root, rd, bevel=.005, loc=(0, 0, Z), parent=h)
    for q, (x0, x1) in enumerate(((-.265, -.175), (.245, .165))): tube(f"leg_{k}_{q+1}", [(x0, y, Z + rk(x0) + .040), (x1, s * .052, Z + .360)], .0190, root, wd, 20, parent=h)
    bm = bmesh.new(); blob(bm, (.018, .010, .018), (.255, s * .0500, Z + .612), lump=0, sub=2); from_bm(f"eye_{k}", bm, root, dk, smooth=80, parent=h); prism(f"ear_{k}", [(-.014, 0), (.014, 0), (-.004, .050)], s * .030 - .006, s * .030 + .006, root, wd, bevel=.003, loc=(.215, 0, Z + .665), parent=h)
    tube(f"bridle_{k}", [(.325, s * .0512, Z + .590), (.262, s * .0512, Z + .575), (.215, s * .0512, Z + .640)], .0040, root, rd, 8, parent=h)
for i, x in enumerate((-.28, .28)): box(f"cross_{i+1}", (.060, .2616, .018), (x, 0, Z + rk(.28) + .0590), root, wd, bevel=.005, seg=3, parent=h)
rod("grip", .0130, .250, (.205, 0, Z + .560), root, rd, 24, bev=.004, axis="y", parent=h); rod("foot_rest", .0130, .300, (.085, 0, Z + .250), root, rd, 24, bev=.004, axis="y", parent=h)
for s in (-1, 1): box(f"foot_hanger_{1 if s < 0 else 2}", (.030, .012, .110), (.085, s * .0570, Z + .297), root, wd, bevel=.003, parent=h)
bm = bmesh.new(); blob(bm, (.215, .170, .050), (-.060, 0, Z + .452), lump=0, sub=3); from_bm("saddle", bm, root, rd, smooth=80, parent=h); bm = bmesh.new(); blob(bm, (.050, .150, .110), (-.160, 0, Z + .490), lump=0, sub=3); from_bm("saddle_back", bm, root, rd, smooth=80, parent=h)
r = random.Random(3); bm = bmesh.new()
for i in range(18): u = i / 17; x, z = .118 + .100 * u, .508 + .172 * u; blob(bm, (.048, .070, .048), (x - .004, r.uniform(-.008, .008), Z + z + .006), (r.uniform(-28, 28), r.uniform(-28, 28), 0), lump=.10, seed=i, sub=2)
from_bm("mane", bm, root, ml, smooth=80, parent=h); bm = bmesh.new()
for i in range(9): u = i / 8; blob(bm, (.056 - .018 * abs(u - .4), .056 - .018 * abs(u - .4), .060), (-.245 - .060 * math.sin(u * 2.0), 0, Z + .420 - .200 * u), lump=.10, seed=30 + i, sub=2)
from_bm("tail", bm, root, ml, smooth=80, parent=h)
finish(a, {"02_head": dict(direction=(.3, -1, .1), box=((.1, -.1, .45), (.36, .1, .72)), lens=75)}, hero=(-.25, -1, .3))
