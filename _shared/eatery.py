"""Colors and parts that the restaurant's pieces share. Its rooms are 3.9 m high and its floors are 4.2 m apart."""
from hotelkit import *

WALL_H, RISE = 3.90, 4.20                # a wall inside, and from one floor to the next
FONT = os.path.join(HERE, "..", "walkthrough", "page", "fonts", "poppins-latin-600-normal.woff2")

white = lambda: mat("render_white", "#eeebe4", .84, normal="paint_n.jpg", nstr=.14)                  # the plaster outside
stone = lambda: mat("stone_grey", "#bdbab4", .66, normal="paint_n.jpg", nstr=.10)                   # pale grey tiles and steps
grout = lambda: mat("grout_grey", "#8f8b84", .90)
maroon = lambda: mat("steel_maroon", "#5b2d27", .42, metal=.25, coat=.2)
slat = lambda: mat("wood_slat", "#e6b9a0", .52, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.3)
black = lambda: mat("metal_black", "#1d1d1e", .42, metal=.5)
steel = lambda: mat("steel_brushed", "#b9babb", .30, metal=1)
tint = lambda: mat("glass_tint", "#7fb0c6", .04, alpha=.36)                                         # the blue glass of the front
clear = lambda: mat("glass_clear", "#dfeaea", .03, alpha=.14)
glow = lambda c="#ffd9a0", e=4: mat("light_warm", c, .4, emit=c, estr=e)
leaf = lambda c="#5f7f3c": mat("leaf_green", c, .60, double=True)


# what the furniture is made of
paint = lambda c="#f1efea": mat("paint_white", c, .38, coat=.15)                                    # lacquered tops, feet and frames
plaster = lambda c="#f0eee8": mat("plaster_white", c, .80, normal="paint_n.jpg", nstr=.10)          # the walls inside
wool = lambda c="#f3efe6": mat("wool_loop", c, .95, tex="boucle.jpg", normal="boucle_n.jpg", nstr=.9, sheen=.3)
canvas = lambda c="#ece7dc": mat("canvas_cream", c, .92, normal="linen_n.jpg", nstr=.5, sheen=.15)
rattan = lambda c="#ffffff": mat("rattan_brown", c, .55, tex="rattan.jpg", normal="rattan_n.jpg", nstr=.9)
oak = lambda c="#f2ead8": mat("wood_oak", c, .48, tex="wood_honey.jpg")
walnut = lambda c="#ffffff": mat("wood_walnut", c, .42, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.35)
teak = lambda c="#a98f7e": mat("wood_teak", c, .58, tex="wood_honey.jpg")
lime = lambda c="#ffffff": mat("limewash_grey", c, .90, tex="limewash.jpg")
beton = lambda c="#ffffff": mat("concrete_polished", c, .30, tex="concrete.jpg", coat=.25)
sheer = lambda al=.06: mat("glass_thin", "#b4c2c0", .03, alpha=al)                                      # clear glass with something to see behind it
clay = lambda c="#efe9de": mat("stoneware_speckled", c, .38, tex="speckle.jpg", coat=.2)            # cups, jugs and plates

_lathe = lathe


def lathe(name, prof, root, m, n=32, loc=(0, 0, 0), axis="z", **k):
    """As in the kit, but a profile that ends where it starts gives a closed ring."""
    ob = _lathe(name, prof, root, m, n, loc, axis, **k)
    if prof[0] == prof[-1] and prof[0][0] > 1e-6:
        bm = bmesh.new(); bm.from_mesh(ob.data); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-7); bm.to_mesh(ob.data); bm.free()
    return ob


def puff(name, w, d, z0, z1, r, root, m, n=40, e=3.0, crown=.012, c=(0, 0), grow=0.0, back=None, uv=.35, **k):
    """A padded seat: a soft-cornered pad from z0 to z1 with edge radius r. e = how square it is (2 = round), grow makes the front wider."""
    def ring(s, z):
        R = []
        for i in range(n):
            t = 2 * math.pi * i / n; ct, st = math.cos(t), math.sin(t); x = math.copysign(abs(ct) ** (2 / e), ct); y = math.copysign(abs(st) ** (2 / e), st)
            R.append(Vector((c[0] + x * (w / 2 - s) * (1 - grow * y), c[1] + y * (d / 2 - s), z)))
        return R
    S = [ring(r * (1 - math.sin(a)), z0 + r * (1 - math.cos(a))) for a in [math.pi / 2 * i / 4 for i in range(5)]] + [ring(r * (1 - math.cos(a)), z1 - r + r * math.sin(a)) for a in [math.pi / 2 * i / 5 for i in range(6)]]
    S = [ring(r + min(w, d) * .22, z0)] + S
    for f, h in ((.35, .5), (.62, .86), (.85, .98)): S.append(ring(r + (min(w, d) / 2 - r) * f, z1 + crown * h))
    return loft(name, S, root, m, cap=True, dome=0, smooth=80, uv=uv, **k)


def sweep(name, pts, prof, root, m, closed=False, cap=True, up=(0, 0, 1), smooth=50, along=True, **k):
    """Draw the flat outline prof [(side, up)] along pts. prof may also be a function of t (0 to 1)."""
    P = [Vector(p) for p in pts]; N = len(P); R = []; up = Vector(up)
    for i in range(N):
        a, b = (P[i - 1], P[(i + 1) % N]) if closed else (P[max(i - 1, 0)], P[min(i + 1, N - 1)]); t = (b - a).normalized(); s = t.cross(up).normalized(); u = s.cross(t)
        R.append([P[i] + s * x + u * y for x, y in (prof(i / (N - 1)) if callable(prof) else prof)])
    bm = bmesh.new(); V = [[bm.verts.new(p) for p in r] for r in R]; n = len(V[0])
    for a, b in zip(V, V[1:] + (V[:1] if closed else [])):
        for i in range(n): bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    if cap and not closed: bm.faces.new(V[0][::-1]); bm.faces.new(V[-1])
    if along:                                                                     # the grain runs along the path, also round a bend
        lay = bm.loops.layers.uv.new("UVMap"); uv = k.pop("uv", 1.0); k["keep_uv"] = True; Q = P + (P[:1] if closed else []); bm.verts.index_update()
        far = [0]; [far.append(far[-1] + (q - p).length) for p, q in zip(Q, Q[1:])]; mid = R[N // 2]; rim = [0]; [rim.append(rim[-1] + (mid[(i + 1) % n] - mid[i]).length) for i in range(n)]
        at = {v.index: (i, j) for i, r in enumerate(V) for j, v in enumerate(r)}
        for f in bm.faces:
            J = [at[l.vert.index] for l in f.loops]; ends = len({i for i, _ in J}) == 1; wrap = {j for _, j in J} == {0, n - 1}; turn = closed and {i for i, _ in J} == {0, N - 1}
            for l, (i, j) in zip(f.loops, J): l[lay].uv = (l.vert.co.x / uv, l.vert.co.z / uv) if ends else (rim[n if wrap and j == 0 else j] / uv, far[N if turn and i == 0 else i] / uv)
    return from_bm(name, bm, root, m, smooth=smooth, **k)


def grain_round(ob, uv=.9, c=(0, 0)):
    """Lets one long grain run round the edge of a round top or foot. The seam is at the back."""
    me = ob.data; L = me.uv_layers[0].data; R = max((v.co.xy - Vector(c)).length for v in me.vertices)
    for p in me.polygons:
        if abs(p.normal.z) > .75: continue
        t0 = math.atan2(p.center.x - c[0], c[1] - p.center.y)
        for i in p.loop_indices:
            q = me.vertices[me.loops[i].vertex_index].co; t = math.atan2(q.x - c[0], c[1] - q.y); t += 2 * math.pi * round((t0 - t) / (2 * math.pi)); L[i].uv = (q.z / uv, t * R / uv)
    return ob


def weave_wide(ob, k=2.0):
    """Makes the strands of the cane weave k times wider than high."""
    for d in ob.data.uv_layers[0].data: d.uv.x /= k
    return ob


def ball_ends(P, r):
    """The path and the thickness of a fat roll that closes with a half ball at both ends, for bm_tube."""
    T = [math.pi / 2 * i / 7 for i in range(1, 7)] + [math.pi / 2 * .985]; a, b = (P[0] - P[1]).normalized(), (P[-1] - P[-2]).normalized()
    return [P[0] + a * r * math.sin(t) for t in T[::-1]] + P + [P[-1] + b * r * math.sin(t) for t in T], [r * math.cos(t) for t in T[::-1]] + [r] * len(P) + [r * math.cos(t) for t in T]


def leg(name, a, b, r0, r1, root, m, n=16, sq=2.0, **k):
    """A straight leg from a (floor) to b, r0 thick below and r1 above. sq makes it squarer."""
    a, b = Vector(a), Vector(b); R = []
    def ring(p, r): return [p + Vector((math.copysign(abs(math.cos(t)) ** (2 / sq), math.cos(t)) * r, math.copysign(abs(math.sin(t)) ** (2 / sq), math.sin(t)) * r, 0)) for t in [2 * math.pi * i / n for i in range(n)]]
    for f, q in ((0, .80), (.006, 1), (.35, 1), (.7, 1), (1, 1)): R.append(ring(a.lerp(b, f), (r0 + (r1 - r0) * f) * q))
    bm = bmesh.new(); V = [[bm.verts.new(p) for p in r] for r in R]
    for p, q in zip(V, V[1:]):
        for i in range(n): bm.faces.new((p[i], p[(i + 1) % n], q[(i + 1) % n], q[i]))
    bm.faces.new(V[0][::-1]); bm.faces.new(V[-1])
    return from_bm(name, bm, root, m, smooth=45, grain="z", **k)


def fluted(name, r, z0, z1, n, root, m, depth=.10, seg=6, c=(0, 0), **k):
    """An upright drum of n round ribs."""
    a = 2 * math.pi / n; o = []
    for i in range(n):
        for j in range(seg):
            t = (j / seg) * 2 - 1; q = r - depth * r * (1 - math.sqrt(max(0, 1 - (t * .98) ** 2))) * .9; o.append((c[0] + q * math.cos((i + j / seg) * a), c[1] + q * math.sin((i + j / seg) * a)))
    return prism(name, o, z0, z1, root, m, plane="xy", smooth=50, grain="z", **k)


def top(name, outline, z0, z1, root, m, bevel=.004, seg=2, **k):
    """A table top from an outline."""
    return prism(name, outline, z0, z1, root, m, plane="xy", bevel=bevel, seg=seg, smooth=40, **k)


circle = lambda r, n=64, c=(0, 0): [(c[0] + r * math.cos(2 * math.pi * i / n), c[1] + r * math.sin(2 * math.pi * i / n)) for i in range(n)]


def stadium(w, d, n=20):
    """A long top with round ends."""
    return rounded_rect(w, d, d / 2 - 1e-4, n)


def solid(name, text, size, depth, root, m, loc=(0, 0, 0), font=FONT, res=6, spacing=1.0, **k):
    """Letters with real thickness that face the front (-y). loc is the middle of their back."""
    cu = bpy.data.curves.new(name, "FONT"); cu.body = text; cu.font = bpy.data.fonts.load(font, check_existing=True)
    cu.size, cu.extrude, cu.align_x, cu.align_y, cu.resolution_u, cu.space_character = size, depth / 2, "CENTER", "CENTER", res, spacing
    tmp = bpy.data.objects.new("tmp", cu); bpy.context.scene.collection.objects.link(tmp)
    me = bpy.data.meshes.new_from_object(tmp.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    bm = bmesh.new(); bm.from_mesh(me); bpy.data.objects.remove(tmp); bpy.data.meshes.remove(me)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=1e-5)
    for v in bm.verts: v.co = Vector((v.co.x, -depth / 2 - v.co.z, v.co.y))
    bmesh.ops.triangulate(bm, faces=bm.faces)
    return from_bm(name, bm, root, m, loc=loc, smooth=30, **k)


def bm_join(bm, other, M=None):
    """Put a copy of one mesh into another and throw the first away."""
    if M is not None: other.transform(M)
    me = bpy.data.meshes.new("t"); other.to_mesh(me); other.free(); bm.from_mesh(me); bpy.data.meshes.remove(me)


def pebbles(name, x0, x1, y0, y1, z, r, n, root, m, seed=1, keep=None, sub=1):
    """A bed of round stones lying on z. keep(x, y) says where stones may lie; sub=2 makes them rounder."""
    rnd = random.Random(seed); bm = bmesh.new()
    for _ in range(n):
        x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1)
        if keep and not keep(x, y): continue
        b = bmesh.new(); bmesh.ops.create_icosphere(b, subdivisions=sub, radius=1); s = r * rnd.uniform(.7, 1.25)
        if sub == 1:
            for v in b.verts: v.co *= rnd.uniform(.97, 1.03)
        bm_join(bm, b, Matrix.Translation((x, y, z + rnd.uniform(-.2, .35) * r)) @ Matrix.Rotation(rnd.uniform(0, 6.3), 4, "Z") @ Matrix.Rotation(rnd.uniform(-.4, .4), 4, "X") @ Matrix.Diagonal((s * 1.25, s, s * .7, 1)))
    return one_uv(bm, name, root, m, smooth=180)


def stones(name, x0, x1, y0, y1, z, r, root, m, seed=1, keep=None, gap=1.9, layers=2, tries=9000):
    """A bed of flat rounded stones of about radius r that lie beside each other. gap = smallest distance between two middles, in radii; the second layer fills the holes."""
    rnd = random.Random(seed); bm = bmesh.new(); first = []
    for l in range(layers):
        g = gap * r * (1 if l == 0 else 1.45); cell = {}; k = 9
        for _ in range(tries):
            x, y = rnd.uniform(x0, x1), rnd.uniform(y0, y1); c = (int(x // g), int(y // g))
            if keep and not keep(x, y): continue
            if any((x - p) ** 2 + (y - q) ** 2 < g * g for i in (-1, 0, 1) for j in (-1, 0, 1) for p, q in cell.get((c[0] + i, c[1] + j), ())): continue
            if l and any((x - p) ** 2 + (y - q) ** 2 < (1.30 * r) ** 2 for p, q in first): continue
            if not l: first.append((x, y))
            cell.setdefault(c, []).append((x, y)); s = r * rnd.uniform(.85, 1.15); w, h = s * rnd.uniform(.72, .95), s * rnd.uniform(.42, .58); a = rnd.uniform(0, 6.3); zz = z + l * r * .50; lean = rnd.uniform(-.14, .14)
            M = Matrix.Translation((x, y, zz)) @ Matrix.Rotation(a, 4, "Z") @ Matrix.Rotation(lean, 4, "X"); f = [rnd.uniform(.93, 1.07) for _ in range(k)]
            R = [[bm.verts.new(M @ Vector((s * q * f[i] * math.cos(6.2832 * i / k), w * q * f[i] * math.sin(6.2832 * i / k), h * u))) for i in range(k)] for q, u in ((.86, -.45), (1, .05), (.78, .68))]; top_ = bm.verts.new(M @ Vector((0, 0, h)))
            for A, B in zip(R, R[1:]):
                for i in range(k): bm.faces.new((A[i], A[(i + 1) % k], B[(i + 1) % k], B[i]))
            for i in range(k): bm.faces.new((R[-1][i], R[-1][(i + 1) % k], top_))
            bm.faces.new(R[0][::-1])
    return one_uv(bm, name, root, m, smooth=75)


def one_uv(bm, name, root, m, s=1.0, **k):
    """Small plain parts such as leaves, stones and lights: one place in the picture for each corner keeps the file small."""
    lay = bm.loops.layers.uv.get("UVMap") or bm.loops.layers.uv.new("UVMap")
    for f in bm.faces:
        for l in f.loops: c = l.vert.co; l[lay].uv = (c.x / s + c.z * .31 / s, c.y / s + c.z * .83 / s)
    return from_bm(name, bm, root, m, keep_uv=True, **k)


def blades(bm, c, n, h, lean, w, rnd, seg=4, spread=.05):
    """A tuft of grass: n thin blades that bend outwards from the place c."""
    for _ in range(n):
        t = rnd.uniform(0, 2 * math.pi); q = spread * math.sqrt(rnd.random()); a = t + rnd.uniform(-.7, .7)
        H, L = h * rnd.uniform(.65, 1.1), lean * rnd.uniform(.3, 1.2); d = Vector((math.cos(a), math.sin(a), 0)); s = Vector((-d.y, d.x, 0))
        p = Vector(c) + Vector((math.cos(t) * q, math.sin(t) * q, 0)); R = []
        for i in range(seg):
            u = i / seg; o = p + d * (L * u ** 2) + Vector((0, 0, H * (u - .22 * u ** 3 * (L / H))))
            e = s * w / 2 * (1 - u ** 2 * .8); R.append((bm.verts.new(o - e), bm.verts.new(o + e)))
        tip = bm.verts.new(p + d * L + Vector((0, 0, H * (1 - .22 * L / H))))
        for a_, b_ in zip(R, R[1:]): bm.faces.new((a_[0], a_[1], b_[1], b_[0]))
        bm.faces.new((R[-1][0], R[-1][1], tip))


def relief(name, x0, x1, z0, z1, nx, nz, top, root, m, y=0, a1=.07, a2=.16, back=.02, uv=1.2):
    """A wall face with a raised lattice of diamonds: nx of them side by side and nz above each other."""
    bm = bmesh.new(); w, h = (x1 - x0) / nx / 2, (z1 - z0) / nz / 2; V = {}
    def v(x, z, d):
        k = (round(x, 5), round(z, 5), round(d, 5))
        if k not in V: V[k] = bm.verts.new((x, y - d, z))
        return V[k]
    for i in range(2 * nx):
        for k in range(2 * nz):
            f = (i + k) % 2; X = lambda u: x0 + (i + (1 - u if f else u)) * w; Z = lambda u: z0 + (k + u) * h
            P = lambda u, t, d: v(X(u), Z(t), d)
            bm.faces.new([P(*q, top) for q in ((0, 0), (a1, 0), (1, 1 - a1), (1, 1), (1 - a1, 1), (0, a1))])
            for s in (0, 1):
                S = lambda u, t, d: P(t, u, d) if s else P(u, t, d)
                bm.faces.new([S(a1, 0, top), S(a2, 0, 0), S(1, 1 - a2, 0), S(1, 1 - a1, top)]); bm.faces.new([S(a2, 0, 0), S(1, 0, 0), S(1, 1 - a2, 0)])
    E = [e for e in bm.edges if len(e.link_faces) == 1]; new = {}                  # close the sides, back to the wall
    for e in E:
        p, q = e.verts
        for u in (p, q): new.setdefault(u, bm.verts.new((u.co.x, y + .0025, u.co.z))) if u not in new else 0
        bm.faces.new((p, q, new[q], new[p]))
    bm.normal_update(); bmesh.ops.reverse_faces(bm, faces=[f for f in bm.faces if f.normal.y > 1e-4])
    return from_bm(name, bm, root, m, smooth=20, uv=uv, grain="z")


def pad(name, w, d, z0, z1, root, m, r=.03, crown=.014, c=(0, 0), e=9, piping=True, parent=None, n=72):
    """A box cushion with a seam rope round its top and bottom edge."""
    puff(name, w, d, z0, z1, r, root, m, n=n, e=e, crown=crown, c=c, uv=.3, parent=parent)
    if piping:
        for s, z in (("below", z0 + r * .55), ("above", z1 - r * .55)):
            q = r * .16; o = [(c[0] + math.copysign(abs(math.cos(t)) ** (2 / e), math.cos(t)) * (w / 2 - q), c[1] + math.copysign(abs(math.sin(t)) ** (2 / e), math.sin(t)) * (d / 2 - q), z) for t in [2 * math.pi * i / n for i in range(n)]]
            tube(f"{name}_seam_{s}", o, .0042, root, m, 6, closed=True, parent=parent, uv=.3)


def slat_top(w, d, b, z0, z1, n, root, m, gap=.006, c=(0, 0)):
    """A square top: four boards round the edge with cut corners, and n slats between them."""
    X, Y, g = w / 2, d / 2, .0008
    for nm, p in (("front", [(-X + g, -Y), (X - g, -Y), (X - b - g, -Y + b), (-X + b + g, -Y + b)]), ("back", [(-X + g, Y), (-X + b + g, Y - b), (X - b - g, Y - b), (X - g, Y)]),
                  ("left", [(-X, -Y + g), (-X + b, -Y + b + g), (-X + b, Y - b - g), (-X, Y - g)]), ("right", [(X, -Y + g), (X, Y - g), (X - b, Y - b - g), (X - b, -Y + b + g)])):
        top(f"edge_board_{nm}", [(c[0] + x, c[1] + y) for x, y in p], z0, z1, root, m, bevel=.0025, uv=.8)
    t = (d - 2 * b - gap * (n + 1)) / n
    for i in range(n): box(f"slat_{i+1:02d}", (w - 2 * b - .003, t, (z1 - z0) * .8), (c[0], c[1] - d / 2 + b + gap + t / 2 + i * (t + gap), z1 - .0006 - (z1 - z0) * .4), root, m, bevel=.002, uv=.8)


def arc_path(w, d, z, lean=0, n=8, y0=0.0, zf=None, square=2.6):
    """A U seen from above: open to the front, w wide, from y0 - d to y0. z at the back, zf at the front ends."""
    zf = z if zf is None else zf; P = []; N = 8 * n
    for i in range(N + 1):
        t = math.pi * i / N; x = math.copysign(abs(math.cos(t)) ** (2 / square), math.cos(t)) * w / 2; y = y0 - d + d * abs(math.sin(t)) ** (2 / square); u = (y - (y0 - d)) / d
        P.append(Vector((x, y, zf + (z - zf) * u * u * (3 - 2 * u))))
    return P


def flat(w, h, r=.006, n=4, rot=0.0):
    """Outline of a board w x h with round edges, turned by rot, for sweep()."""
    c, s = math.cos(rot), math.sin(rot); return [(x * c - y * s, x * s + y * c) for x, y in rounded_rect(w, h, min(r, w / 2 - 1e-4, h / 2 - 1e-4), n)]


def arch_pts(a, z0, zs, n=28, x=0):
    """Outline of an opening 2a wide with a round top: up from z0, round above zs, and down again."""
    return [(x - a, z0)] + [(x - a * math.cos(math.pi * i / n), zs + a * math.sin(math.pi * i / n)) for i in range(n + 1)] + [(x + a, z0)]


def arch_band(name, a, b, z0, zs, y0, y1, root, m, n=28, **k):
    """A flat band that runs up, round an arch and down: a inside and b outside, half the width each. It is open at the foot."""
    P, Q = arch_pts(a, z0, zs, n), arch_pts(b, z0, zs, n); bm = bmesh.new()
    R = [[bm.verts.new(v) for v in ((p[0], y0, p[1]), (q[0], y0, q[1]), (q[0], y1, q[1]), (p[0], y1, p[1]))] for p, q in zip(P, Q)]
    for s, t in zip(R, R[1:]):
        for i in range(4): bm.faces.new((s[i], s[(i + 1) % 4], t[(i + 1) % 4], t[i]))
    bm.faces.new(R[0]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return from_bm(name, bm, root, m, smooth=40, **k)


def lime_wall(w, root, h=WALL_H, t=.12, arches=(), holes=(), m=None):
    """A section of inside wall with the limewash picture laid so that it runs on into the next section. arches and holes = outlines and rectangles to cut out."""
    import facade
    ob = facade.wall("wall", w, h, root, m or lime(), holes, y0=0, y1=t, uv=2.4)
    return facade.cut(ob, arches, -.05, t + .05) if arches else ob


def turned(name, prof, root, m, n=64, loc=(0, 0, 0), axis="z", reps=(1, 1), swap=False, smooth=40, **k):
    """A turned part whose picture runs once (or reps[0] times) round it without a break; the seam is at the back. prof closes on itself when its last point is its first."""
    bm = bmesh.new(); uv = bm.loops.layers.uv.new("UVMap"); closed = prof[0] == prof[-1]; P = prof[:-1] if closed else prof
    A = [math.pi / 2 + 2 * math.pi * i / n for i in range(n)]; D = [0]
    for p, q in zip(prof, prof[1:]): D.append(D[-1] + math.dist(p, q))
    def at(r, z, t): p = (r * math.cos(t), r * math.sin(t), z); return p if axis == "z" else (p[0], p[2], p[1]) if axis == "y" else (p[2], p[0], p[1])
    V = [[bm.verts.new(at(r, z, t)) for t in A] if r > 1e-6 else [bm.verts.new(at(0, z, 0))] * n for r, z in P]
    for a in range(len(prof) - 1):
        b = (a + 1) % len(P)
        for i in range(n):
            j = (i + 1) % n; c = [(V[a][i], i, a), (V[a][j], i + 1, a), (V[b][j], i + 1, a + 1), (V[b][i], i, a + 1)]
            c = [q for e, q in enumerate(c) if q[0] not in [w[0] for w in c[:e]]]
            if len(c) < 3: continue
            f = bm.faces.new([q[0] for q in c])
            for l, q in zip(f.loops, c): u = (q[1] / n * reps[0], D[q[2]] / D[-1] * reps[1]); l[uv].uv = u[::-1] if swap else u
    return from_bm(name, bm, root, m, loc=loc, smooth=smooth, keep_uv=True, **k)


def aim(ob, p, d):
    """Turns a part that was drawn upright so that it points along d from the place p."""
    ob.data.transform(Matrix.Translation(p) @ Vector(d).to_track_quat("Z", "Y").to_matrix().to_4x4()); return ob


def wrap(ob, r):
    """Bends a flat part that faces the front round an upright cylinder of radius r."""
    for v in ob.data.vertices: a, q = v.co.x / r, r - v.co.y; v.co = Vector((q * math.sin(a), -q * math.cos(a), v.co.z))
    return ob


LONG = [(0, 0), (.20, .16), (.52, .21), (.82, .11), (1, 0)]                                      # outlines of half a leaf: how far along, how far out
IVY = [(0, 0), (-.06, .30), (.20, .52), (.36, .27), (.64, .33), (1, 0)]


def bm_leaf(bm, p, out, L, shape=LONG, fold=.10, bend=.12, twist=0.0):
    """One leaf that starts at p and points along out. It folds along the middle and its tip bends down."""
    d = Vector(out).normalized(); s = d.cross(Vector((0, 0, 1))); s = s.normalized() if s.length > 1e-3 else Vector((1, 0, 0)); s = Matrix.Rotation(twist, 3, d) @ s; u = s.cross(d); u = u if u.z > 0 else -u; p = Vector(p)
    at = lambda a, b: p + d * a * L + s * b * L + u * L * (fold * abs(b) * 2 - bend * a * a)
    mid = bm.verts.new(at(.42, 0)); R = [bm.verts.new(at(a, b)) for a, b in shape] + [bm.verts.new(at(a, -b)) for a, b in shape[-2:0:-1]]
    for i in range(len(R)): bm.faces.new((mid, R[i], R[(i + 1) % len(R)]))


def rib_line(path, pitch, depth, seg=6):
    """Half-round ribs along a path: path(s) gives the place and the outward direction s metres along. Starts and ends in a groove."""
    def line(length):
        n = round(length / pitch); o = []
        for i in range(n):
            for j in range(seg + (i == n - 1)):
                u = j / seg * 2 - 1; p, d = path((i + j / seg) * length / n); o.append(tuple(Vector(p) - Vector(d) * depth * (1 - math.sqrt(max(0, 1 - (u * .97) ** 2)))))
        return o
    return line
