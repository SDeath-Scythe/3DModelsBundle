"""Ivy that grows along a thin wire under the ceiling and hangs down from it in long and short strands."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("hanging-ivy")
rnd = random.Random(7); V = Vector; W = 1.60; k = black(); g1, g2 = leaf("#4f7a36"), mat("leaf_light", "#86a855", .6, double=True); stem, la, lb = (bmesh.new() for _ in range(3))
a0 = W / 2 - .018
line = [V((-a0 + 2 * a0 * i / 24, 0, -.106 - .050 * (1 - (2 * i / 24 - 1) ** 2))) for i in range(25)]
tube("wire", line, .0016, root, k, 6)
for s, n in ((-1, "left"), (1, "right")):
    lathe(f"hook_plate_{n}", [(0, -.006), (.020, -.006), (.022, -.004), (.022, 0), (0, 0)], root, k, 24, (s * W / 2, 0, 0))
    tube(f"hook_{n}", [(s * W / 2, 0, -.004), (s * W / 2, 0, -.070)] + [(s * W / 2 - s * .018 * math.sin(t), 0, -.088 + .018 * math.cos(t)) for t in [math.pi * i / 8 for i in range(1, 12)]], .0030, root, k, 8)
    d = V((-s, 0, -1)).normalized(); c_ = V((s * (W / 2 - .0127), 0, -.1007)); tube(f"wire_loop_{n}", [c_ + d * .0075 * math.cos(t) + V((0, .0075 * math.sin(t), 0)) for t in [2 * math.pi * i / 18 for i in range(18)]], .0016, root, k, 6, closed=True)
def dress(P, gap, L, droop):
    """Leaves left and right along a stem, each on a short stalk."""
    far = 0; side = 1; nxt = .02
    for p, q in zip(P, P[1:]):
        w = (q - p).length
        while far + w > nxt:
            o = p.lerp(q, (nxt - far) / w); t = rnd.uniform(-.9, .9) + (0 if side > 0 else math.pi); d = V((math.cos(t), math.sin(t), droop + rnd.uniform(-.35, .25))).normalized(); e = o + d * rnd.uniform(.018, .034) + V((0, 0, .004)); z = L * rnd.uniform(.7, 1.25)
            bm_tube(stem, [o, o.lerp(e, .6) + V((0, 0, .004)), e], .0009, 3); bm_leaf(la if rnd.random() < .7 else lb, e, V((d.x, d.y, d.z - .7)), z, IVY, fold=.14, bend=.22, twist=rnd.uniform(-.6, .6)); side = -side; nxt += gap * rnd.uniform(.75, 1.25)
        far += w
vine = [p + V((0, .006 * math.cos(i * 1.3), .006 * math.sin(i * 1.3))) for i, p in enumerate(line)]; bm_tube(stem, vine, .0024, 5); dress(vine, .022, .062, .1)
H = [.52, .78, .60, 1.05, .70, 1.28, .92, 1.15, .66, .88, .48]; S = [(-W / 2 + .10 + (W - .20) * i / 10 + rnd.uniform(-.045, .045), rnd.uniform(-.035, .035), h) for i, h in enumerate(H)]
S += [(-W / 2 + .13 + (W - .26) * i / 9 + rnd.uniform(-.04, .04), rnd.uniform(-.045, .045), rnd.uniform(.24, .62)) for i in range(10)]          # short ones between them
for x, yo, h in S:
    z0 = -.100 - .050 * (1 - (2 * x / W) ** 2); n = 14; a1, a2 = rnd.uniform(0, 6), rnd.uniform(0, 6)
    P = [V((x + .020 * math.sin(a1 + j * .7) * min(1, j / 4), -.004 + (yo + .020 * math.sin(a2 + j * .6)) * min(1, j / 4), z0 - h * j / n)) for j in range(n + 1)]
    bm_tube(stem, P, [.0021 - .0012 * j / n for j in range(n + 1)], 5); dress(P, .034, .058, -.15)
one_uv(stem, "stems", root, mat("stem_green", "#6a6a3c", .8), smooth=60); one_uv(la, "leaves_dark", root, g1, smooth=50); one_uv(lb, "leaves_light", root, g2, smooth=50)
finish(a, {"02_closeup_leaves": dict(direction=(-.5, -1, .1), box=((-.1, -.1, -.95), (.35, .1, -.55)), lens=65),
           "03_closeup_wire": dict(direction=(-.6, -1, -.2), box=((-.85, -.08, -.25), (-.35, .08, 0)), lens=65)}, hero=(-.5, -1, -.15), lift=3.5)
