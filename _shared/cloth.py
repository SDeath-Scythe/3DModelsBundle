"""Pleated table and stage skirts."""
from hotelkit import *


def outline_circle(r, n=180): return [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n)) for i in range(n)]


def skirt(name, path, z0, z1, root, m, pleat=.050, depth=.011, closed=True, k=8, drop=.0, **kw):
    """Hanging cloth along an (x, y) path that runs counter clockwise: flat gathered band on top, deeper folds towards the floor.
    Folds only push outwards from the path."""
    P = [Vector((*p, 0)) for p in path]
    if closed: P = P + [P[0]]
    L = [0]
    for a_, b_ in zip(P, P[1:]): L.append(L[-1] + (b_ - a_).length)
    N = max(4, round(L[-1] / pleat)); n = N * k; j = 0; pts = []
    for i in range(n + (0 if closed else 1)):
        s = L[-1] * i / n
        while j < len(L) - 2 and L[j + 1] < s: j += 1
        d = (P[j + 1] - P[j]).normalized(); p = P[j] + d * (s - L[j])
        pts.append((p, Vector((d.y, -d.x, 0)), i / k))
    # smooth the outward direction at the corners
    q = len(pts); w = max(1, round(.03 / (L[-1] / n))); nr = []
    for i in range(q):
        v = Vector((0, 0, 0))
        for o in range(-w, w + 1):
            u = (i + o) % q if closed else min(max(i + o, 0), q - 1); v += pts[u][1]
        nr.append(v.normalized())
    H = z1 - z0; lv = [(z1, .10), (z1 - .030, .12), (z1 - .045, .55), (z1 - .16 * H - .04, .80), (z1 - .5 * H, .92), (z0 + .12 * H, 1.0), (z0, 1.08)]
    bm = bmesh.new(); rows = []
    for z, f in lv:
        row = []
        for i, (p, _, t) in enumerate(pts):
            c = .5 + .5 * math.cos(2 * math.pi * t); wob = 1 + .22 * math.sin(t * 2.399 + 1.3 * (z1 - z)) if z < z1 - .04 else 1
            row.append(bm.verts.new(p + nr[i] * (.0005 + depth * f * wob * c ** .8) + Vector((0, 0, z))))
        rows.append(row)
    for r0, r1 in zip(rows, rows[1:]):
        for i in range(q if closed else q - 1):
            u = (i + 1) % q; bm.faces.new((r0[i], r1[i], r1[u], r0[u]))
    ob = from_bm(name, bm, root, m, smooth=80, uv=kw.pop("uv", .2), **kw)
    return ob
