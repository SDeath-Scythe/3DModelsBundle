"""A young tree with a slim trunk, drooping dark leaves and strings of small warm lights in its branches, in a round bed of white pebbles that lies level with the floor."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("lit-tree")
rnd = random.Random(15); bark = mat("bark_brown", "#a08c78", .9, tex="concrete.jpg"); g1, g2 = leaf("#3d5a30"), mat("leaf_light", "#587a3c", .6, double=True); V = Vector
wood, la, lb, wire, lamp = (bmesh.new() for _ in range(5)); ends = []
def grow(p, d, L, r, level):
    """One branch: a bent tube with leaves on the thin ones, a wire with lights along it, and smaller branches near its end."""
    P = [V(p)]; d = V(d).normalized(); n = 6
    for i in range(n): d = (d + V((rnd.uniform(-.16, .16), rnd.uniform(-.16, .16), rnd.uniform(-.06, .10) if level < 3 else -.13))).normalized(); P.append(P[-1] + d * L / n)
    R = [r * (1 - .45 * i / n) for i in range(n + 1)]; bm_tube(wood, P, R, 8 if level < 2 else 5)
    if level: string(P, R)
    if level >= 2:
        for i in range(38 if level == 3 else 10):
            f = rnd.uniform(.12, 1) * n; j = min(int(f), n - 1); q = P[j].lerp(P[j + 1], f - j); t = rnd.uniform(0, 6.28); o = V((math.cos(t), math.sin(t), rnd.uniform(-1.7, -.3))) + d * .5
            bm_leaf(la if rnd.random() < .72 else lb, q + o.normalized() * R[j] * .8, o, rnd.uniform(.115, .175), fold=.14, bend=.30, twist=rnd.uniform(-.5, .5))
    if level < 3:
        for i in range((6, 3, 4)[level]):
            f = 1 if i == 0 else rnd.uniform(.50, .96); j = min(int(f * n), n - 1); q = P[j].lerp(P[j + 1], f * n - j); t = 2.4 * i + rnd.uniform(-.5, .5) + level; side = V((math.cos(t), math.sin(t), 0))
            grow(q, d * (.55 if i else 1.1) + side * ((1.0, .85, .9)[level] if i else .35) + V((0, 0, .22)), (.62, .40, .34)[level] * rnd.uniform(.85, 1.15), R[j] * .62, level + 1)
def string(P, R, fine=1):
    Q = []; m_ = 4 * fine * (len(P) - 1); t0 = rnd.uniform(0, 6)
    for i in range(m_ + 1):
        f = i / 4 / fine; j = min(int(f), len(P) - 2); q = P[j].lerp(P[j + 1], f - j); ax = (P[j + 1] - P[j]).normalized(); s = ax.orthogonal().normalized(); u = ax.cross(s); t = t0 + i * 1.05 / fine; Q.append(q + (s * math.cos(t) + u * math.sin(t)) * (R[j] + (R[j + 1] - R[j]) * (f - j) + .0035))
    bm_tube(wire, Q, .0016, 3)
    for i in range(2, m_, 7 * fine):
        b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=1, radius=.0095); bm_join(lamp, b, Matrix.Translation(Q[i] + (Q[i] - P[min(i // 4 // fine, len(P) - 1)]).normalized() * .006))
T = smooth_path([(0, 0, -.02), (.012, .004, .45), (-.014, .010, 1.0), (.018, -.006, 1.55), (.0, .004, 1.95)], 5); TR = [.058 - .020 * i / (len(T) - 1) + (.020 * (1 - i / 4) ** 2 if i < 4 else 0) for i in range(len(T))]; bm_tube(wood, T, TR, 14)
n0 = 7
for i in range(n0):
    t = 2 * math.pi * i / n0 * 1.02 + .3; z = 1.72 + .034 * i; f = (z / 1.97) * (len(T) - 1); q = T[min(int(f), len(T) - 1)]
    grow(q, (math.cos(t), math.sin(t), (.62, 1.0, .75, 1.5)[i % 4]), rnd.uniform(.66, .88), .021, 1)
grow(T[-1] - V((0, 0, .03)), (.05, 0, 1), 1.05, .030, 1)
string(T[3:], TR[3:], 4)
from_bm("trunk_and_branches", wood, root, bark, smooth=70, uv=.5); one_uv(la, "leaves_dark", root, g1, smooth=60); one_uv(lb, "leaves_light", root, g2, smooth=60)
one_uv(wire, "light_wire", root, mat("wire_dark", "#2c2a26", .6), smooth=60); one_uv(lamp, "fairy_lights", root, glow("#ffd9a0", 6), smooth=180)
lathe("bed_ring", [(.560, .0), (.572, .0), (.572, .006), (.560, .006), (.560, .0)], root, steel(), 72); cyl("bed_earth", .5596, .0025, (0, 0, .0), root, mat("earth_grey", "#9a9184", .95), 72)
stones("pebbles", -.55, .55, -.55, .55, .010, .0185, root, mat("stone_pebble", "#dcd6ca", .8), seed=4, keep=lambda x, y: .082 < math.hypot(x, y) < .538)
finish(a, {"02_closeup_leaves": dict(direction=(-.5, -1, -.15), box=((-.7, -.9, 2.2), (.3, .2, 3.0)), lens=55),
           "03_closeup_bed": dict(direction=(-.5, -1, .7), box=((-.58, -.58, 0), (.58, .58, .25)), lens=55)}, hero=(-.6, -1, .10))
