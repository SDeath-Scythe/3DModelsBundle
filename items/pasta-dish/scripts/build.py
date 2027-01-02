"""A nest of tagliatelle in cream sauce with parmesan, parsley and pepper, in a wide-rim bowl."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from dishes import *

a = args()
root = start("pasta-dish")
R = wide_bowl(root); zs = .0300; dome = lambda x, y: zs + .0190 * max(0, 1 - (math.hypot(x, y) / .060) ** 2); sc = mat("sauce_cream", "#f4e4bf", .30, coat=.3)
field("sauce", R(zs) + .0014, lambda x, y: dome(x, y) - .0024 + .0008 * noise.noise(Vector((x, y, 0)) * 120), root, sc, 22, 72); rnd = random.Random(9); bm = bmesh.new()
for j in range(40):
    u = j / 40; r = .056 - .040 * u ** 1.2 + rnd.uniform(-.008, .004); e = rnd.uniform(.72, 1); f = rnd.uniform(0, 3.14); q = rnd.uniform(0, .056 - r * .75 if r < .05 else .006) * .7; g = rnd.uniform(0, 6.28); dx, dy = q * math.cos(g), q * math.sin(g); h = rnd.uniform(0, 6.28); P = []
    for i in range(60): t = 2 * math.pi * i / 60; rr_ = r * (1 + .10 * math.sin(2 * t + h) + .07 * math.sin(3 * t + 2 * h)); x0, y0 = rr_ * math.cos(t), rr_ * e * math.sin(t); x, y = x0 * math.cos(f) - y0 * math.sin(f) + dx, x0 * math.sin(f) + y0 * math.cos(f) + dy; P.append((x, y, dome(x, y) + .0006 + .00042 * j + .0017 * math.sin(3 * t + h * 3) + .0011 * math.sin(5 * t + h)))
    bm_ribbon(bm, P, .0064, .0013)
pa = one_uv(bm, "pasta", root, mat("pasta_cream", "#f0d9a0", .40, coat=.25), .05, smooth=50); q = soft_over(over(pa, bpy.data.objects["sauce"]), .002)
pm = bmesh.new(); [shaving(pm, (x, y, z + .0022), .018 * rnd.uniform(.8, 1.15), .0085, .0006, rnd) for x, y, z in spread(14, .050, q, 4, r0=.034)]; one_uv(pm, "parmesan", root, mat("parmesan", "#f8efcf", .6), .05, smooth=50); scatter("parsley", spread(75, .052, q, 11), root, herb("#4f7f34"), .0030, 8, "flake"); scatter("pepper", spread(70, .060, q, 21), root, mat("pepper_black", "#2b2622", .8), .0011, 9)
L = bmesh.new(); [bm_leaf(L, (.004, -.002, q(.004, -.002) + .0015), (math.cos(t), math.sin(t), .30), .020, [(0, 0), (.12, .24), (.45, .34), (.80, .18), (1, 0)], .15, .25) for t in (.5, 2.5, 4.4)]; one_uv(L, "basil", root, herb("#4f8a35"), .05, smooth=40)
finish(a, {"02_closeup_nest": dict(direction=(-.3, -1, .7), box=((-.05, -.05, .03), (.05, .05, .075)), lens=70),
           "03_closeup_side": dict(direction=(.5, -1, .28), box=((-.06, -.07, .02), (.08, .05, .07)), lens=65)}, hero=(-.45, -1, .75))
