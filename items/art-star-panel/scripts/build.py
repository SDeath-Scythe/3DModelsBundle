"""Carved wall panel: stars and pointed crosses cut from one board, dark walnut in front of a cream board."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from artframes import *

N, A, BW = 3, .240, .0135                             # stars each way, size of one star, width of the wood between the holes
S = N * A; F = .046; W = S + 2 * F - .020
a = args(); root = start("art-star-panel")
walnut = mat("wood_dark", "#6a4c3a", .42, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.25)
cream = mat("paint_cream", "#eadfca", .8)
Z0 = W / 2 - S / 2
R, r = A / 2, A / 2 * math.cos(math.pi / 4) / math.cos(math.pi / 8)
key = lambda p: (round(p[0] * 1e5), round(p[1] * 1e5))


def star(cx, cy): return [(cx + (R if k % 2 == 0 else r) * math.cos(k * math.pi / 8), cy + (R if k % 2 == 0 else r) * math.sin(k * math.pi / 8)) for k in range(16)]


def inset(P, d):
    """Move every edge of a closed outline (anticlockwise) inwards by d."""
    out = []
    for i, p in enumerate(P):
        o, q = P[i - 1], P[(i + 1) % len(P)]; u = Vector((p[0] - o[0], p[1] - o[1])).normalized(); v = Vector((q[0] - p[0], q[1] - p[1])).normalized()
        n, m = Vector((-u.y, u.x)), Vector((-v.y, v.x)); b = n + m; k = d / max(.05, 1 + n.dot(m)); out.append((p[0] + b.x * k, p[1] + b.y * k))
    return out


stars = {(i, j): star((i - (N - 1) / 2) * A, (j + .5) * A) for i in range(N) for j in range(N)}
polys = list(stars.values())
for i in range(N + 1):                                # the crosses between them; the ones at the edge are cut straight
    for j in range(N + 1):
        P = []
        for (di, dj), ks in (((0, 0), range(8, 13)), ((-1, 0), range(12, 17)), ((-1, -1), range(0, 5)), ((0, -1), range(4, 9))):     # star to the upper right, upper left, lower left, lower right
            s = stars.get((i + di, j + dj))
            if s: P.append([s[k % 16] for k in ks][::-1])
            else: P.append([None])
        ring = []
        for part in P: ring += part
        ring = [p for k, p in enumerate(ring) if p is None or p != ring[k - 1]]
        if None in ring:
            x, y = (i - N / 2) * A, j * A; k = ring.index(None); ring = [p for p in ring[k:] + ring[:k] if p]
            if (i in (0, N)) and (j in (0, N)): ring.append((x, y))
        clean = []
        for p in ring:
            if not clean or key(p) != key(clean[-1]): clean.append(p)
        if key(clean[0]) == key(clean[-1]): clean.pop()
        if sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(clean, clean[1:] + clean[:1])) < 0: clean.reverse()
        polys.append(clean)
Y0, Y1, CH = -.0110, -.0250, .0022
bm = bmesh.new(); at = {}; edges = {}
for n, P in enumerate(polys):
    lv = [[bm.verts.new((x, y, Z0 + z)) for x, z in inset(P, d)] for d, y in ((BW / 2, Y0), (BW / 2, Y1 + CH), (BW / 2 - CH, Y1))]
    for i in range(len(P)):
        j = (i + 1) % len(P)
        for A_, B_ in zip(lv, lv[1:]): bm.faces.new((A_[i], A_[j], B_[j], B_[i]))
        edges.setdefault(frozenset((key(P[i]), key(P[j]))), []).append((key(P[i]), {key(P[i]): (lv[2][i], lv[0][i]), key(P[j]): (lv[2][j], lv[0][j])}))
        at.setdefault(key(P[i]), []).append((lv[2][i], lv[0][i]))
rim = {}
for e, use in edges.items():
    p, q = tuple(e)
    if len(use) == 2:
        for s in (0, 1): bm.faces.new((use[0][1][p][s], use[0][1][q][s], use[1][1][q][s], use[1][1][p][s]))
for k, vs in at.items():                              # where the points of two stars meet, or where one touches the edge
    if len(vs) >= 3:
        c = Vector((k[0] / 1e5, k[1] / 1e5)); vs.sort(key=lambda t: math.atan2(t[0].co.z - Z0 - c.y, t[0].co.x - c.x))
        for s in (0, 1): bm.faces.new([v[s] for v in vs])
from_bm("lattice", bm, root, walnut, uv=.45, smooth=20)
box("cream_board", (S + .010, .0016, S + .010), (0, -.0095, W / 2), root, cream, bevel=0)
box("backing", (S + .010, .0060, S + .010), (0, -.0045, W / 2), root, mat("board_backing", "#6f5a44", .9), bevel=0)
D = .034
moulding("frame", W, W, [(0, -.0008), (0, -D + .003), (.0008, -D + .001), (.003, -D), (F - .010, -D), (F - .004, -D + .0016), (F, -.0265), (F, -.0100), (F - .017, -.0100), (F - .017, -.0008)], root, walnut)
hangers(root, W, W)
outward("lattice")
finish(a, shots(W, W, D), hero=(-.5, -1, .15), lift=1.2)
