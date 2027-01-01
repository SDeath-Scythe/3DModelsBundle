"""Flowers, cloth and stage gear for a wedding."""
from hotelkit import *
from food import *
import random


def gold(): return mat("gold_satin_metal", "#c9a251", .30, metal=1)
def white(): return mat("paint_white", "#f6f3ec", .45)
def black(): return mat("case_black", "#232326", .55)
def ivory(): return mat("fabric_ivory", "#efe7d8", .85, normal="linen_n.jpg", nstr=.2, sheen=.3)
PETAL = ("petal_cream", "#f3e9da"), ("petal_blush", "#e3aaa3"), ("petal_rose", "#b9485a")


def look_at(n):
    """A turn that takes +z to the direction n."""
    return Vector((0, 0, 1)).rotation_difference(Vector(n).normalized()).to_matrix().to_4x4()


def bm_rose(bm, c, n, s, seed=0):
    """A full round flower of the width s at c, facing n: three rings of cupped petals round a bud. Each petal is a thin closed shell."""
    r = random.Random(seed); M = Matrix.Translation(c) @ look_at(n) @ Matrix.Rotation(r.uniform(0, 6.28), 4, "Z")
    for k, (cnt, R0, R1, h0, h1, wd) in enumerate(((6, .10, .50, .00, .20, .62), (5, .07, .36, .06, .33, .58), (4, .04, .20, .12, .40, .46))):
        for i in range(cnt):
            t = 2 * math.pi * (i + .5 * k) / cnt + r.uniform(-.1, .1); T = M @ Matrix.Rotation(t, 4, "Z"); G = {}
            for side, off in ((0, 0), (1, .022)):
                for a in range(3):
                    u = a / 2
                    for b in range(4):
                        v = (b - 1.5) / 1.5; w = wd * math.sin(math.pi * (.18 + .66 * u)) ** .8 * .5; x = R0 + (R1 - R0) * u - .10 * v * v * w * 3; z = h0 + (h1 - h0) * u ** 1.5 + .10 * v * v * u - off
                        if u == 1: z += .03 * math.cos(v * 2.5) - .045
                        G[side, a, b] = bm.verts.new(T @ Vector((x * s, v * w * s, z * s)))
            for a in range(2):
                for b in range(3): bm.faces.new((G[0, a, b], G[0, a + 1, b], G[0, a + 1, b + 1], G[0, a, b + 1])); bm.faces.new((G[1, a, b], G[1, a, b + 1], G[1, a + 1, b + 1], G[1, a + 1, b]))
            rim = [(0, b) for b in range(4)] + [(a, 3) for a in (1, 2)] + [(2, b) for b in (2, 1, 0)] + [(1, 0)]
            for p, q in zip(rim, rim[1:] + rim[:1]): bm.faces.new((G[0, p[0], p[1]], G[0, q[0], q[1]], G[1, q[0], q[1]], G[1, p[0], p[1]]))
    p = M @ Vector((0, 0, .26 * s)); blob(bm, (.20 * s, .20 * s, .30 * s), p, lump=.05, seed=seed, sub=1)


def bm_leaf(bm, L, W, c, n, turn, t=.0006):
    """A pointed leaf of the length L from c toward n, folded along its middle and bent at the tip: a thin closed shell."""
    M = Matrix.Translation(c) @ look_at(n) @ Matrix.Rotation(turn, 4, "Z"); G = {}; N = 5
    for s in (0, 1):
        for i in range(N + 1):
            u = i / N; w = W * (.10 + .90 * math.sin(math.pi * min(1, .10 + .90 * u) * .97)) / 2
            for j in (-1, 0, 1): G[s, i, j] = bm.verts.new(M @ Vector((.22 * L * u * u + .30 * w * abs(j) + t * s * 2, w * j, L * u * (1 - .08 * u))))
    for i in range(N):
        for j in (-1, 0): bm.faces.new((G[0, i, j], G[0, i + 1, j], G[0, i + 1, j + 1], G[0, i, j + 1])); bm.faces.new((G[1, i, j], G[1, i, j + 1], G[1, i + 1, j + 1], G[1, i + 1, j]))
        for j, q in ((-1, 0), (1, 1)): bm.faces.new((G[q, i, j], G[1 - q, i, j], G[1 - q, i + 1, j], G[q, i + 1, j]))
    for j in (-1, 0): bm.faces.new((G[0, 0, j], G[0, 0, j + 1], G[1, 0, j + 1], G[1, 0, j])); bm.faces.new((G[0, N, j], G[1, N, j], G[1, N, j + 1], G[0, N, j + 1]))


def flowers(name, pts, root, seed=1, s=(.07, .11), mix=(5, 4, 2), green=1.3, leafs=(.05, .09), parent=None, sink=.1):
    """Flowers on the points [(place, outward direction), ...], mixed from three colors, with leaves between them."""
    r = random.Random(seed); B = [bmesh.new() for _ in PETAL]; g = bmesh.new(); bag = [i for i, k in enumerate(mix) for _ in range(k)]
    for k, (p, n) in enumerate(pts):
        n = Vector(n).normalized(); q = r.uniform(*s); d = (n + Vector((r.uniform(-.3, .3), r.uniform(-.3, .3), r.uniform(-.2, .3)))).normalized()
        bm_rose(B[r.choice(bag)], Vector(p) - n * q * sink, d, q, seed * 1000 + k)
        for _ in range(int(green) + (r.random() < green % 1)):
            e = (n + Vector((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-.8, .8)))).normalized(); L = r.uniform(*leafs)
            bm_leaf(g, L, L * .42, Vector(p) + e * q * .30, e, r.uniform(0, 6.28))
    for (n_, c), b in zip(PETAL, B):
        if b.verts: from_bm(f"{name}_{n_}", b, root, mat(n_, c, .7, double=True), smooth=60, parent=parent)
        else: b.free()
    from_bm(f"{name}_leaves", g, root, mat("leaf_green", "#5b7a45", .6, double=True), smooth=60, parent=parent)


def drape(name, x0, x1, z0, z1, root, m, folds=14, depth=.035, y=0, t=.004, seed=1, gather=0, parent=None, nz=14):
    """A hanging cloth in soft upright folds, as a closed thin sheet. gather > 0 pulls it in at the middle of its height."""
    r = random.Random(seed); n = folds * 8; ph = [r.uniform(-.5, .5) for _ in range(folds + 1)]; bm = bmesh.new(); G = {}
    for s in (0, 1):
        for j in range(nz + 1):
            v = j / nz; z = z0 + (z1 - z0) * v; k = 1 - gather * math.exp(-((v - .45) / .16) ** 2)
            for i in range(n + 1):
                u = i / n; f = u * folds; a = ph[int(min(f, folds - 1e-6))]; x = (x0 + x1) / 2 + (x1 - x0) * (u - .5) * k
                yy = y + depth * (.75 + .25 * math.sin(3 * v + a * 4)) * math.sin(2 * math.pi * f + .35 * math.sin(2.2 * v * math.pi + a * 3)) * (1 - .45 * v)
                G[s, j, i] = bm.verts.new((x, yy + (t if s else 0), z))
    for j in range(nz):
        for i in range(n): bm.faces.new((G[0, j, i], G[0, j, i + 1], G[0, j + 1, i + 1], G[0, j + 1, i])); bm.faces.new((G[1, j, i], G[1, j + 1, i], G[1, j + 1, i + 1], G[1, j, i + 1]))
    for i in range(n): bm.faces.new((G[0, 0, i], G[1, 0, i], G[1, 0, i + 1], G[0, 0, i + 1])); bm.faces.new((G[0, nz, i], G[0, nz, i + 1], G[1, nz, i + 1], G[1, nz, i]))
    for j in range(nz): bm.faces.new((G[0, j, 0], G[0, j + 1, 0], G[1, j + 1, 0], G[1, j, 0])); bm.faces.new((G[0, j, n], G[1, j, n], G[1, j + 1, n], G[0, j + 1, n]))
    return from_bm(name, bm, root, m, smooth=60, parent=parent)


def on_ball(r, n, c=(0, 0, 0), zmin=-1, seed=1):
    """About n even points on a ball with their outward directions."""
    P = []
    for i in range(n):
        z = 1 - 2 * (i + .5) / n; t = 2.39996 * i + seed
        if z >= zmin: q = math.sqrt(1 - z * z); d = Vector((q * math.cos(t), q * math.sin(t), z)); P.append((Vector(c) + d * r, d))
    return P
