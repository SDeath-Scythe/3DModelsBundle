"""Plates, bowls, glasses and the small bits of food for the tables of the restaurant."""
from eatery import *
from mathutils import noise
from mathutils.bvhtree import BVHTree
import random

china = lambda: mat("china_white", "#f3f0e8", .30, coat=.3)
matt = lambda: mat("stoneware_black", "#29292c", .58)
iron = lambda: mat("rim_brown", "#5d4737", .50)                                                                 # the dark edge of stoneware
bare = lambda c="#d3c3a8": mat("clay_bare", c, .78, tex="speckle.jpg")                                            # clay without a glaze
brass = lambda c="#c89d52": mat("metal_gold", c, .28, metal=1)
cream = lambda c="#fbf4e4": mat("cream_white", c, .42, coat=.15)
toast = lambda c="#ffffff": mat("toast_brown", c, .74, tex="food_crust.jpg")
herb = lambda c="#4f7f34": mat("herb_green", c, .60, double=True)


def dish_prof(r, h, base, t=.0045, bend=None, foot=.0016):
    """Outline of a plate or bowl: a flat floor of radius base, a round turn up to the wall at r, a round lip at height h."""
    bend = bend or h * .7; n = 7; z0 = t + foot
    o = [(0, foot), (base - .007, foot), (base - .005, 0), (base, 0)] + [(base + (r - base) * math.sin(a), foot * .6 + (bend - foot * .6) * (1 - math.cos(a))) for a in [math.pi / 2 * i / n for i in range(1, n + 1)]]
    i_ = [(base + (r - t - base) * math.sin(a), z0 + (bend - z0) * (1 - math.cos(a))) for a in [math.pi / 2 * i / n for i in range(n, -1, -1)]]
    lip = [(r - t / 2 + t / 2 * math.cos(a), h - t / 2 + t / 2 * math.sin(a)) for a in [math.pi * i / 6 for i in range(7)]]
    return o + lip + i_ + [(0, z0)]


def paint_rim(ob, m, test):
    """Gives the faces of a part that pass test(x, y, z of the middle) a second material."""
    ob.data.materials.append(m)
    for p in ob.data.polygons:
        if test(*p.center): p.material_index = len(ob.data.materials) - 1
    return ob


def white_plate(root, r=.130, name="plate", c=(0, 0, 0)): lathe(name, dish_prof(r, .020, r - .012, .0050, .014), root, china(), 96, c, uv=.2); return .0066 + c[2]


def speckled_plate(root, r=.135, name="plate"): paint_rim(lathe(name, dish_prof(r, .017, r - .022, .0048, .015), root, clay("#f0ece3"), 96, uv=.2), iron(), lambda x, y, z: z > .0142); return .0064


def wide_bowl(root, name="bowl"):
    """A deep round well in a wide flat rim. Gives the inside radius at a height."""
    S = lambda q: [p[:2] for p in smooth_path([(x, z, 0) for x, z in q], 5)]
    P = [(0, .0020), (.038, .0020), (.040, 0), (.046, 0)] + S(((.0475, .0030), (.064, .0125), (.0745, .0270), (.0790, .0400), (.0860, .0440))) + [(.110, .0480), (.1335, .0520), (.1350, .0532), (.1352, .0548), (.1338, .0560),
         (.110, .0528)] + S(((.0850, .0492), (.0768, .0452), (.0735, .0400), (.0695, .0290), (.0600, .0172), (.0450, .0092))) + [(.030, .0072), (0, .0070)]
    lathe(name, P, root, clay("#f2eee6"), 112, uv=.2); I = P[P.index((.110, .0528)):]
    def at(z):
        for (r1, z1), (r0, z0) in zip(I, I[1:]):
            if z0 <= z <= z1: return r0 + (r1 - r0) * (z - z0) / (z1 - z0)
        return .11
    return at


def deep_bowl(root, m, r=.080, h=.062, base=.036, t=.0050, name="bowl"):
    """A plain bowl. Gives the inside radius at a height."""
    b = h * .86; lathe(name, dish_prof(r, h, base, t, b), root, m, 96, uv=.2); z0 = t + .0016
    return lambda z: base + (r - t - base) * math.sqrt(max(0, 1 - (1 - min(1, max(0, (z - z0) / (b - z0)))) ** 2))


def strip(bm, st, t, c=.28):
    """A flat bar with thin edges through stations (x, y0, y1, z): the handle of a spoon, a blade, the tine of a fork."""
    R = []
    for x, y0, y1, z in st:
        q = min(t * 1.2, (y1 - y0) * c); h = t / 2; R.append([bm.verts.new((x, *p)) for p in ((y0, z), (y0 + q, z - h), (y1 - q, z - h), (y1, z), (y1 - q, z + h), (y0 + q, z + h))])
    for a, b in zip(R, R[1:]): [bm.faces.new((a[i], a[(i + 1) % 6], b[(i + 1) % 6], b[i])) for i in range(6)]
    bm.faces.new(R[0][::-1]); bm.faces.new(R[-1])


def bm_fork(bm, L=.195, z=0):
    """A fork that lies along x with its tines at the +x end, middle of the handle end at x = 0."""
    s = L / .195; H = lambda x: z + .0045 * math.sin(max(0, (x / s - .125) / .07) * 2.6) * (x / s > .125)
    strip(bm, [(x * s, -w, w, H(x * s)) for x, w in ((0, .0030), (.002, .0052), (.012, .0066), (.045, .0052), (.085, .0034), (.118, .0030), (.128, .0044), (.137, .0092), (.146, .0115), (.154, .0118))], .0022)
    for k in range(4): y = -.0095 + .00633 * k; strip(bm, [(x * s, y - w, y + w, H(x * s)) for x, w in ((.1525, .0022), (.165, .0020), (.180, .0017), (.190, .0013), (.195, .0006))], .0019)


def bm_knife(bm, L=.215, z=0):
    """A table knife along x, blade at the +x end."""
    s = L / .215; strip(bm, [(x * s, a, b, z) for x, a, b in ((0, -.0035, .0035), (.002, -.0060, .0060), (.014, -.0072, .0072), (.060, -.0062, .0062), (.096, -.0050, .0050), (.104, -.0052, .0052))], .0040)
    strip(bm, [(x * s, a, b, z) for x, a, b in ((.102, -.0046, .0046), (.112, -.0066, .0052), (.135, -.0082, .0056), (.170, -.0090, .0058), (.195, -.0084, .0058), (.2030, -.0074, .0057), (.2080, -.0058, .0052), (.2115, -.0038, .0044), (.2138, -.0014, .0032), (.2148, .0004, .0018))], .0017)


def bm_spoon(bm, L=.135, z=0):
    """A small spoon along x, its bowl at the +x end."""
    s = L / .135; strip(bm, [(x * s, -w, w, z + d) for x, w, d in ((0, .0022, 0), (.002, .0042, 0), (.010, .0052, 0), (.040, .0036, .0008), (.080, .0022, .0020), (.098, .0024, .0015))], .0019)
    G = []
    for k, (u, h) in enumerate(((1, 0), (.96, .0004), (.72, -.0034), (.40, -.0052), (0, -.0058))): G.append([bm.verts.new(((.114 + .0185 * u * math.cos(a)) * s, .0118 * u * math.sin(a) * s, z + .0012 + h)) for a in ([2 * math.pi * i / 24 for i in range(24)] if u else [0])])
    U = [[bm.verts.new(v.co - Vector((0, 0, .0009))) for v in r] for r in G]
    for S, f in ((G, 1), (U, 0)):
        for a, b in zip(S, S[1:]):
            for i in range(24):
                j = (i + 1) % 24; q = (a[i], a[j], b[j], b[i]) if len(b) > 1 else (a[i], a[j], b[0]); bm.faces.new(q if f else q[::-1])
    for i in range(24): j = (i + 1) % 24; bm.faces.new((U[0][i], U[0][j], G[0][j], G[0][i]))


def bm_lump(bm, size, M=Matrix(), r=.3, amp=.0012, freq=60, n=9, seed=0, pinch=0):
    """A soft block with a rough skin: size (w, d, h) round the middle, r = how round the corners are (share of the smallest side)."""
    b = bmesh.new(); bmesh.ops.create_cube(b, size=1); bmesh.ops.subdivide_edges(b, edges=b.edges[:], cuts=n, use_grid_fill=True); H = Vector(size) / 2; q = min(size) * r; o = Vector((seed * 3.1, seed * 1.7, seed * .9))
    for v in b.verts:
        p = Vector(v.co[i] * 2 * H[i] for i in range(3)); c = Vector(max(-H[i] + q, min(H[i] - q, p[i])) for i in range(3)); d = (p - c); d = d.normalized() if d.length > 1e-9 else Vector(v.co).normalized()
        p = c + d * q if (p - c).length > 1e-9 else p
        p += d * amp * (noise.noise(p * freq + o) + .6 * noise.noise(p * freq * 2.6 + o)) * 1.4
        v.co = M @ p
    bm_join(bm, b)


def bm_ball(bm, c, r, u=8, v=5, sq=(1, 1, 1), rot=None):
    b = bmesh.new(); bmesh.ops.create_uvsphere(b, u_segments=u, v_segments=v, radius=r); bm_join(bm, b, Matrix.Translation(c) @ (rot or Matrix()) @ Matrix.Diagonal((*sq, 1)))


def field(name, r, z, root, m, n=18, k=56, c=(0, 0), skirt=.0, uv=.1, **kw):
    """A round surface with a shape of its own: z(x, y) gives the height, r is a radius or r(angle). The edge can drop by skirt."""
    R = r if callable(r) else (lambda a: r); bm = bmesh.new(); mid = bm.verts.new((*c, z(*c))); G = []
    for i in range(1, n + 1):
        G.append([])
        for j in range(k): a = 2 * math.pi * j / k; q = R(a) * (i / n) ** .8; x, y = c[0] + q * math.cos(a), c[1] + q * math.sin(a); G[-1].append(bm.verts.new((x, y, z(x, y))))
    if skirt: G.append([bm.verts.new(v.co - Vector((0, 0, skirt))) for v in G[-1]])
    for j in range(k): bm.faces.new((mid, G[0][j], G[0][(j + 1) % k]))
    for a, b in zip(G, G[1:]): [bm.faces.new((a[j], b[j], b[(j + 1) % k], a[(j + 1) % k])) for j in range(k)]
    if skirt: bm.faces.new(G[-1][::-1])
    return from_bm(name, bm, root, m, smooth=180 if not skirt else 60, uv=uv, **kw)


def puddle(name, c, r, z, root, m, h=.0012, seed=0, wob=.3, n=7, k=40, front=0.0, **kw):
    """Sauce that lies on a surface z(x, y): thick in the middle, its edge runs just under that surface. front makes it longer towards -y."""
    o = Vector((seed * 5.3, seed * 2.1, 0)); R = lambda a: r * (1 + wob * (noise.noise(Vector((math.cos(a), math.sin(a), 0)) * 1.3 + o) + .5 * noise.noise(Vector((math.cos(a), math.sin(a), 0)) * 3 + o)) * 1.6) * (1 + front * max(0, -math.sin(a)) ** 2)
    def q(x, y): a = math.atan2(y - c[1], x - c[0]); u = math.hypot(x - c[0], y - c[1]) / R(a); return z(x, y) + h * (1 - u ** 6) - .0006 * u ** 12
    return field(name, R, q, root, m, n, k, c, **kw)


def scatter(name, P, root, m, size, seed=1, kind="chip", lift=.35):
    """Small bits on the places P = (x, y, z). kind: chip = chopped nut or herb, flake = flat shaving, leaf = small leaf."""
    rnd = random.Random(seed); bm = bmesh.new()
    for p in P:
        s = size * rnd.uniform(.6, 1.3); M = Matrix.Translation(Vector(p) + Vector((0, 0, s * lift))) @ Matrix.Rotation(rnd.uniform(0, 6.28), 4, "Z") @ Matrix.Rotation(rnd.uniform(-.6, .6), 4, "X")
        if kind == "leaf": bm_leaf(bm, p[:2] + (p[2] + s * .15,), (math.cos(a := rnd.uniform(0, 6.28)), math.sin(a), rnd.uniform(.05, .5)), s * 2.2, IVY, .15, .1, rnd.uniform(-.4, .4)); continue
        b = bmesh.new(); bmesh.ops.create_cube(b, size=1)
        for v in b.verts: v.co = Vector((v.co.x * rnd.uniform(.7, 1.1), v.co.y * rnd.uniform(.6, 1.0), v.co.z * rnd.uniform(.7, 1.1)))
        bm_join(bm, b, M @ Matrix.Diagonal((s, s * .6, s * (.55 if kind == "chip" else .12), 1)))
    return one_uv(bm, name, root, m, .05, smooth=25)


def spread(n, r, z, seed=1, c=(0, 0), r0=0.0):
    """n places on a round patch, each on the surface z(x, y)."""
    rnd = random.Random(seed); o = []
    for _ in range(n): a = rnd.uniform(0, 6.283); q = math.sqrt(rnd.uniform((r0 / r) ** 2, 1)) * r; x, y = c[0] + q * math.cos(a), c[1] + q * math.sin(a); o.append((x, y, z(x, y)))
    return o


def over(*obs):
    """The top of parts already made, as a surface z(x, y); below it all is z = miss."""
    V, F = [], []
    for ob in obs: n = len(V); V += [ob.matrix_basis @ v.co for v in ob.data.vertices]; F += [[n + i for i in p.vertices] for p in ob.data.polygons]
    T = BVHTree.FromPolygons(V, F)
    def z(x, y, miss=0.0): h = T.ray_cast(Vector((x, y, 1)), Vector((0, 0, -1)))[0]; return h.z if h else miss
    return z


def scoop(name, c, r, root, m, seed=1):
    """A ball of ice cream with a rough skin and a ragged foot."""
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=5, radius=r); o = Vector((seed * 2.7, seed, 0))
    for v in bm.verts:
        p = v.co / r; k = 1 + .030 * noise.noise(p * 5 + o) + .016 * noise.noise(Vector((p.x * 9, p.y * 9, p.z * 22)) + o); w = max(0, 1 - abs(p.z + .62) / .20)
        k += w * (.15 + .11 * noise.noise(Vector((p.x, p.y, 0)) * 5 + o)); q = p * k * r; q.z = max(q.z, -.72 * r); v.co = Vector(c) + q + Vector((0, 0, .72 * r))
    return from_bm(name, bm, root, m, smooth=180, uv=.1)


def dollop(name, c, r, root, m, seed=1, h=.9, turns=1.6):
    """Whipped cream: ridges that wind up to a point."""
    def ring(t): q = r * (1 - t) ** .62 * (1 + .05 * math.sin(t * 9)); return [(c[0] + q * (1 + .13 * math.cos(7 * a + t * turns * 6.28 + seed)) * math.cos(a), c[1] + q * (1 + .13 * math.cos(7 * a + t * turns * 6.28 + seed)) * math.sin(a), c[2] + h * r * t) for a in [2 * math.pi * j / 70 for j in range(70)]]
    return loft(name, [ring(t) for t in [i / 16 * .985 for i in range(17)]], root, m, smooth=70, uv=.1)


def bm_berry(bm, c, r, seed=0, tilt=0.0):
    """A raspberry: rows of small balls round a cone."""
    M = Matrix.Translation(c) @ Matrix.Rotation(seed * 1.9, 4, "Z") @ Matrix.Rotation(tilt, 4, "X")
    for i, (q, z, n) in enumerate(((.62, .30, 9), (.78, .62, 11), (.72, .96, 10), (.52, 1.26, 8), (.24, 1.46, 4))):
        for j in range(n): a = 2 * math.pi * (j + .5 * (i % 2)) / n; b = bmesh.new(); bmesh.ops.create_uvsphere(b, u_segments=6, v_segments=4, radius=r * .30); bm_join(bm, b, M @ Matrix.Translation((q * r * math.cos(a), q * r * math.sin(a), z * r)))
    b = bmesh.new(); bmesh.ops.create_uvsphere(b, u_segments=10, v_segments=7, radius=r * .70); bm_join(bm, b, M @ Matrix.Translation((0, 0, .80 * r)))


def straw(root, m, a, b, r=.0034, parent=None, name="straw"):
    """An open tube from a to b."""
    a, b = Vector(a), Vector(b); L = (b - a).length; ob = lathe(name, [(r, 0), (r, L), (r - .0006, L), (r - .0006, 0), (r, 0)], root, m, 20, uv=.05, parent=parent); aim(ob, a, b - a); return ob


def glass(root, name, r0, r1, h, t=.0022, floor=.006, n=72, al=.07):
    """A plain tumbler with a thick foot."""
    lathe(name, [(0, .0012), (r0 - .004, .0012), (r0 - .002, 0), (r0, .0016), (r0 + (r1 - r0) * floor / h, floor + .0006), (r1, h - .0010), (r1 - t / 2, h), (r1 - t, h - .0010), (r0 - t, floor + .004), (r0 - t - .005, floor), (0, floor)], root, sheer(al), n); paint_rim(bpy.data.objects[name], mat("glass_edge", "#8ea09e", .05, alpha=.34), lambda x, y, z: z > h - .0016 or z < floor + .0005); return lambda z: r0 - t + (r1 - r0) * z / h


def soft_over(z, r=.004, k=8):
    """The same surface with its steps smoothed: the mean over a small ring."""
    Q = [(r * f * math.cos(2 * math.pi * i / k), r * f * math.sin(2 * math.pi * i / k)) for f in (.5, 1) for i in range(k)] + [(0, 0)]
    return lambda x, y: max(z(x, y), sum(z(x + a, y + b) for a, b in Q) / len(Q))


def poached(name, c, root, seed=1, size=(.054, .048, .030)):
    """A poached egg: a soft white lump with folds round its foot."""
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=5, radius=1); o = Vector((seed * 3.3, seed * 1.9, 0))
    for v in bm.verts:
        p = v.co.copy(); n_ = noise.noise(p * 1.5 + o) * .16 + noise.noise(p * 4 + o) * .05; low = max(0, .35 - p.z); k = 1 + n_ + low * (.14 + .16 * noise.noise(Vector((p.x * 3.5, p.y * 3.5, 0)) + o)); z = max(p.z * k, -.55)
        v.co = Vector(c) + Vector((p.x * k * size[0] / 2, p.y * k * size[1] / 2, (z + .55) * size[2] / 1.55))
    return from_bm(name, bm, root, mat("egg_white", "#fbf7ee", .32, coat=.25), smooth=180, uv=.1)


def bm_ribbon(bm, P, w, t, flat=True):
    """A flat noodle along the closed line P."""
    P = [Vector(p) for p in P]; N = len(P); R = []
    for i in range(N): d = (P[(i + 1) % N] - P[i - 1]).normalized(); s = d.cross(Vector((0, 0, 1))).normalized(); u = s.cross(d); R.append([bm.verts.new(P[i] + s * x + u * y) for x, y in ((-w / 2, 0), (-w * .36, t / 2), (w * .36, t / 2), (w / 2, 0), (w * .36, -t / 2), (-w * .36, -t / 2))])
    for i in range(N): a, b = R[i], R[(i + 1) % N]; [bm.faces.new((a[j], a[(j + 1) % 6], b[(j + 1) % 6], b[j])) for j in range(6)]


def drizzle(name, P, z, r, root, m, lift=.3, w=1.5, n=8, step=.0025):
    """A thread of sauce laid over a surface z(x, y) along the flat line P."""
    Q = smooth_path([(x, y, 0) for x, y in P], 10); H = [z(p[0], p[1]) for p in Q]; H = [max(H[max(0, i - 2):i + 3]) * .5 + sum(H[max(0, i - 3):i + 4]) / len(H[max(0, i - 3):i + 4]) * .5 for i in range(len(H))]
    return sweep(name, [(p[0], p[1], h + r * lift) for p, h in zip(Q, H)], lambda t: [(x * w * min(1, .25 + 6 * t, .25 + 6 * (1 - t)), y * min(1, .25 + 6 * t, .25 + 6 * (1 - t))) for x, y in circle(r, n)], root, m, smooth=80, uv=.1)


def juice(root, name, r0, r1, h, z, m, floor=.006, t=.0022):
    """What is in a glass() made with the same numbers, up to the height z."""
    R = lambda q: r0 - t - .0004 + (r1 - r0) * (q - floor - .004) / (h - floor - .005)
    return lathe(name, [(0, floor + .0006), (r0 - t - .0056, floor + .0006), (R(floor + .005), floor + .005), (R(z), z + .0012), (R(z) - .0014, z), (0, z)], root, m, 64)


def box_uv(ob, M, size, k=.16):
    """Lays a picture on a soft block by the six sides it was made from, so a rough skin does not break it into patches."""
    I = M.inverted(); H = Vector(size) / 2; L = ob.data.uv_layers.active.data
    for p in ob.data.polygons:
        c = I @ Vector(p.center); i = max(range(3), key=lambda j: abs(c[j]) / H[j] if abs(c[j]) < H[j] * 2 else 9); u, v = [(1, 2), (0, 2), (0, 1)][i]
        for l in p.loop_indices: q = I @ ob.data.vertices[ob.data.loops[l].vertex_index].co; L[l].uv = (q[u] / k, q[v] / k + i * .31)
    return ob


def flow(name, P, w, z, root, m, h=.0010, n=10):
    """A flat thread of something runny on a surface z(x, y), along the flat line P. w(t) is its width, t from 0 to 1."""
    Q = [Vector(p) for p in smooth_path([(x, y, 0) for x, y in P], 8)]; N = len(Q); bm = bmesh.new(); G = []
    for i, p in enumerate(Q):
        d = (Q[min(i + 1, N - 1)] - Q[max(i - 1, 0)]).normalized(); s = Vector((-d.y, d.x, 0)); t = i / (N - 1); G.append([])
        for j in range(n + 1): u = 2 * j / n - 1; c = p + s * u * w(t) / 2; G[-1].append(bm.verts.new((c.x, c.y, z(c.x, c.y) + h * (1 - u ** 4) * min(1, .3 + 6 * t, .3 + 6 * (1 - t)) - .0005 * u ** 8)))
    for a, b in zip(G, G[1:]): [bm.faces.new((a[j], b[j], b[j + 1], a[j + 1])) for j in range(n)]
    return from_bm(name, bm, root, m, smooth=180, uv=.1)


def cut(ob, tool):
    """Takes the solid part tool out of ob, and removes tool."""
    q = ob.modifiers.new("cut", "BOOLEAN"); q.object = tool; q.operation = "DIFFERENCE"; q.solver = "EXACT"; bpy.context.view_layer.update()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(bpy.context.evaluated_depsgraph_get())); ob.modifiers.clear(); ob.data = me; bpy.data.objects.remove(tool); return ob


def shaving(bm, p, L, W, t, rnd, n=7):
    """A thin curl of hard cheese with an uneven edge that lies on the place p."""
    M = Matrix.Translation(p) @ Matrix.Rotation(rnd.uniform(0, 6.28), 4, "Z") @ Matrix.Rotation(rnd.uniform(-.25, .25), 4, "X") @ Matrix.Rotation(rnd.uniform(-.3, .3), 4, "Y"); c = rnd.uniform(14, 34); G = []
    for i in range(n + 1):
        u = 2 * i / n - 1; w = W / 2 * (1 - .55 * u * u) * rnd.uniform(.80, 1.15); o = rnd.uniform(-.1, .1) * W; x = u * L / 2
        G.append([[bm.verts.new(M @ Vector((x + k * .0008, v * w + o, c * x * x + 30 * (v * w) ** 2 + s * t / 2))) for v in (-1, 0, 1)] for k, s in ((0, 1), (0, -1))])
    for a, b in zip(G, G[1:]):
        for j in (0, 1): bm.faces.new((a[0][j], b[0][j], b[0][j + 1], a[0][j + 1])); bm.faces.new((a[1][j + 1], b[1][j + 1], b[1][j], a[1][j]))
        bm.faces.new((a[1][0], b[1][0], b[0][0], a[0][0])); bm.faces.new((a[0][2], b[0][2], b[1][2], a[1][2]))
    for g in (G[0], G[-1]): [bm.faces.new((g[0][j], g[0][j + 1], g[1][j + 1], g[1][j])) for j in (0, 1)]
