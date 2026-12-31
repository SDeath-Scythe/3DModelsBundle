"""Shapes for food. Each adds to a bmesh, so a whole bowl of fruit is one mesh with a few materials."""
import bmesh, math, random
from mathutils import Vector, Matrix, noise

def place(c=(0, 0, 0), rot=(0, 0, 0)):
    return Matrix.Translation(c) @ Matrix.Rotation(math.radians(rot[2]), 4, "Z") @ Matrix.Rotation(math.radians(rot[1]), 4, "Y") @ Matrix.Rotation(math.radians(rot[0]), 4, "X")

def blob(bm, size, c=(0, 0, 0), rot=(0, 0, 0), seed=0, lump=.03, freq=2.0, sub=2, mi=0, flat=None, dent=0):
    """A lumpy ball of size (x, y, z). flat = cut the underside at this share of the half height. dent = how deep the two ends sink, as on an apple."""
    b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=sub, radius=1); M = place(c, rot); o = Vector((seed * 7.3, seed * 3.1, seed * 1.7))
    for v in b.verts:
        p = v.co.copy(); k = 1 + lump * noise.noise(p * freq + o) * 2
        if dent: k -= dent * math.exp(-(1 - abs(p.z)) / .10)
        if flat is not None: p.z = max(p.z, -flat)
        v.co = M @ Vector((p.x * size[0] / 2 * k, p.y * size[1] / 2 * k, p.z * size[2] / 2 * k))
    add(bm, b, mi)

def add(bm, b, mi):
    V = {v: bm.verts.new(v.co) for v in b.verts}
    for f in b.faces: g = bm.faces.new([V[v] for v in f.verts]); g.material_index = mi; g.smooth = True
    b.free()

def sweep(bm, pts, radii, n=10, mi=0, M=Matrix(), ry=1.0):
    """A body along a flat curve: pts = (x, y) or (x, y, z), radii = one per point, ry = height against width."""
    P = [Vector((*p, 0)[:3]) for p in pts]; R = []
    for i, (p, r) in enumerate(zip(P, radii)):
        t = (P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]).normalized(); s = t.cross(Vector((0, 0, 1))).normalized(); u = s.cross(t)
        R.append([bm.verts.new(M @ (p + s * r * math.cos(a) + u * r * ry * math.sin(a))) for a in (2 * math.pi * j / n for j in range(n))])
    F = [bm.faces.new((a[j], a[(j + 1) % n], b[(j + 1) % n], b[j])) for a, b in zip(R, R[1:]) for j in range(n)] + [bm.faces.new(R[0][::-1]), bm.faces.new(R[-1])]
    for f in F: f.material_index = mi; f.smooth = True

def croissant(bm, c, rot=(0, 0, 0), s=1.0, mi=0):
    """A baked crescent about 11 cm wide with seven rolls of dough."""
    N = 42; pts, rad = [], []
    for i in range(N + 1):
        t = i / N * 2 - 1; a = t * 1.25; pts.append((.050 * s * math.sin(a), -.040 * s * math.cos(a) + .018 * s)); w = (1 - abs(t) ** 2.2) ** .62
        rad.append(max(.0015, (.0235 * w * (.86 + .14 * abs(math.cos(t * math.pi * 3.5)) ** .6)) * s))
    sweep(bm, pts, rad, 12, mi, place((c[0], c[1], c[2] + .0195 * s), rot), .84)

def banana(bm, c, rot=(0, 0, 0), s=1.0, mi=0, tip=1):
    N = 14; pts = [(.095 * s * math.sin(t), .095 * s * math.cos(t) - .080 * s) for t in (-.95 + 1.9 * i / N for i in range(N + 1))]; M = place(c, rot)
    sweep(bm, pts, [(.0045 if i == 0 else .0050 if i == N else .0165 * min(1, .55 + .45 * min(i, N - i) / 3)) * s for i in range(N + 1)], 7, mi, M)
    e, d = Vector((*pts[-1], 0)), (Vector((*pts[-1], 0)) - Vector((*pts[-2], 0))).normalized(); sweep(bm, [e, e + d * .012 * s, e + d * .020 * s], [.0046 * s, .0042 * s, .0052 * s], 7, tip, M)

def leaf(bm, L, W, c, rot, seed=0, mi=0, wave=.12, bend=.35):
    """A ruffled salad leaf, seen from both sides."""
    M = place(c, rot); G = []; o = Vector((seed * 3.7, seed, 0)); NX, NY = 6, 5
    for i in range(NX + 1):
        t = i / NX; w = W * (.25 + .75 * math.sin(math.pi * min(1, .15 + .85 * t) * .93)); G.append([])
        for j in range(NY + 1):
            q = j / NY * 2 - 1; z = bend * L * t * t + wave * L * noise.noise(Vector((t * 4, q * 3, 0)) + o) * abs(q) + .10 * L * q * q
            G[-1].append(M @ Vector((L * t, w * q / 2, z)))
    for up in (0, 1):
        V = [[bm.verts.new(p + Vector((0, 0, .0004 * up))) for p in r] for r in G]
        for a, b in zip(V, V[1:]):
            for j in range(NY): f = bm.faces.new((a[j], b[j], b[j + 1], a[j + 1]) if up else (a[j], a[j + 1], b[j + 1], b[j])); f.material_index = mi; f.smooth = True

def disc(bm, r, h, c, rot=(0, 0, 0), mi=0, top=None, n=20, soft=.2):
    """A slice: side in mi, faces in top."""
    M = place(c, rot); top = mi if top is None else top; k = h * soft
    R = [[bm.verts.new(M @ Vector((q * math.cos(a), q * math.sin(a), z))) for a in (2 * math.pi * j / n for j in range(n))] for q, z in ((r - k, 0), (r, k), (r, h - k), (r - k, h))]
    for a, b in zip(R, R[1:]):
        for j in range(n): f = bm.faces.new((a[j], a[(j + 1) % n], b[(j + 1) % n], b[j])); f.material_index = mi; f.smooth = True
    for q, w in ((R[0][::-1], top), (R[-1], top)): bm.faces.new(q).material_index = w
