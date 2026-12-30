"""Pierced brass lantern: eight sides of star lattice over coloured glass, between a dome and a bowl with star holes. It hangs from the
ceiling at z = 0. Run from the repo root: python3 items/riad-lantern/scripts/build.py items/riad-lantern"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from moorish import *

CHAIN = .42                                                     # from the ceiling to the ring of the lantern
A, BODY = .150, .260                                            # middle to a flat side, and the height of the glass
C8 = math.cos(math.pi / 8)

a = args()
root = start("riad-lantern")
br = mat("brass", "#b98a3e", .28, metal=1); dark = mat("brass_dark", "#7d5a28", .38, metal=1)
glow = mat("light_warm", "#ffe2ae", .5, emit="#ffc877", estr=1.6)
GLASS = [mat("glass_" + n, c, .15, alpha=.88, emit=e, estr=.55) for n, c, e in (("amber", "#e8a02c", "#ff9c1a"), ("red", "#b3261c", "#e0301c"), ("blue", "#1f4f9c", "#2a62c8"), ("green", "#1f7a4a", "#25a05c"))]


def pierced(name, prof, cols, rows, solid=(), size=(.80, .46)):
    """Round sheet of brass with an eight-pointed star cut out of every cell. prof = (r, z) points, rows = rings of cells along it,
    solid = rings without holes, size = how far the long and the short points reach, as a part of half a cell."""
    P = smooth_path([(r, 0, z) for r, z in prof], 12); L = [0]
    for p, q in zip(P, P[1:]): L.append(L[-1] + (q - p).length)
    def at(u, v):
        s = max(0, min(1, v)) * L[-1]; i = next(i for i in range(1, len(L)) if s <= L[i] + 1e-9); t = (s - L[i - 1]) / (L[i] - L[i - 1])
        p = P[i - 1].lerp(P[i], t); an = 2 * math.pi * u; return Vector((p.x * math.cos(an), p.x * math.sin(an), p.z))
    bm = bmesh.new()
    for j in range(rows):
        for i in range(cols):
            edge, star = [], []
            for k in range(16):
                t = math.pi * k / 8; c, s = math.cos(t), math.sin(t); m = max(abs(c), abs(s)); f = size[k % 2]
                edge.append(bm.verts.new(at((i + .5 + .5 * c / m) / cols, (j + .5 + .5 * s / m) / rows))); star.append(bm.verts.new(at((i + .5 + .5 * f * c) / cols, (j + .5 + .5 * f * s) / rows)))
            for k in range(16): bm.faces.new((edge[k], edge[(k + 1) % 16], star[(k + 1) % 16], star[k]))
            if j in solid: bm.faces.new(star)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    o = from_bm(name, bm, root, br, smooth=60, uv=.3); m = o.modifiers.new("t", "SOLIDIFY"); m.thickness = .0016; m.offset = -1; apply_mods(o)
    def true_normal(p):                                         # shade it as the round sheet it is, not as the small faces between the holes
        q = Vector((math.hypot(p.x, p.y), 0, p.z)); i = min(range(len(P)), key=lambda i: (P[i] - q).length_squared); t = P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]
        n = Vector((t.z, 0, -t.x)).normalized(); e = p.xy.normalized(); return Vector((n.x * e.x, n.x * e.y, n.z))
    me = o.data; V = [true_normal(v.co) for v in me.vertices]; N = [None] * len(me.loops)
    for f in me.polygons:
        d = f.normal.dot(V[f.vertices[0]])
        for l in f.loop_indices: v = V[me.loops[l].vertex_index]; N[l] = f.normal.copy() if abs(d) < .6 else v if d > 0 else -v
    me.normals_split_custom_set(N); return o


def lit(name, prof, gap=.011):
    """Warm shell just inside a pierced sheet, so that light fills every hole."""
    P = smooth_path([(r, 0, z) for r, z in prof], 4); out = []
    for i, p in enumerate(P):
        t = P[min(i + 1, len(P) - 1)] - P[max(i - 1, 0)]; n = Vector((t.z, 0, -t.x)).normalized(); q = p - n * gap; out.append((max(.004, q.x), q.z))
    return lathe(name, [(0, out[0][1])] + out + [(0, out[-1][1])], root, glow, 40, smooth=60)


def octagon(name, prof, m):
    """Moulding with eight flat sides, one of them to the front. prof: (middle to flat side, z)."""
    bm = bmesh.new(); bm_lathe(bm, [(r / C8, z) for r, z in prof], 8); bmesh.ops.rotate(bm, verts=bm.verts, matrix=Matrix.Rotation(math.pi / 8, 3, "Z"))
    return from_bm(name, bm, root, m, smooth=30, uv=.3)


# ---- cup on the ceiling, chain and ring
lathe("ceiling_cup", [(0, -.0003), (.050, -.0003), (.050, -.006), (.040, -.014), (.030, -.018), (.022, -.032), (.008, -.040), (0, -.040)], root, br, 40, smooth=40)
bm = bmesh.new(); ln, hw = .040, .0085; z0, z1 = -.036, -CHAIN - .004; N = round((z0 - z1) / .031); st = (z0 - z1) / N
for k in range(N):
    zc = z0 - st * (k + .5); h = ln / 2 - .0024; pts = [Vector((hw * math.cos(t), 0, (h - hw) * (1 if math.sin(t) > 0 else -1) + hw * math.sin(t))) for t in [math.radians(15 + 30 * i) for i in range(12)]]
    bm_tube(bm, [(Vector((0, p.x, p.z)) if k % 2 else p) + Vector((0, 0, zc)) for p in pts], .0021, 7, closed=True)
from_bm("chain", bm, root, br, smooth=60)
RZ = -CHAIN - .022
tube("ring", [Vector((.021 * math.cos(2 * math.pi * i / 28), 0, RZ + .021 * math.sin(2 * math.pi * i / 28))) for i in range(28)], .0034, root, br, 10, closed=True)
ZD = RZ - .062                                                  # top of the dome
lathe("crown", [(0, ZD - .002), (.034, ZD - .002), (.036, ZD + .003), (.030, ZD + .008), (.014, ZD + .013), (.011, ZD + .018), (.020, ZD + .027), (.020, ZD + .033), (.010, ZD + .040), (.006, ZD + .0425), (0, ZD + .0430)], root, br, 36, smooth=40)

# ---- dome, body and bowl
ZB = ZD - .165                                                  # foot of the dome
dome = [(.159, ZB), (.166, ZB + .028), (.160, ZB + .062), (.134, ZB + .098), (.092, ZB + .124), (.054, ZB + .144), (.032, ZB + .165)]
pierced("dome", dome, 24, 6, solid=(4, 5))
lit("dome_glow", dome[:-1])
octagon("moulding_top", [(0, ZB - .030), (A - .010, ZB - .030), (A + .004, ZB - .030), (A + .008, ZB - .022), (A + .008, ZB - .017), (A + .017, ZB - .010), (A + .017, ZB - .002), (A + .010, ZB + .002), (0, ZB + .002)], br)
G1 = ZB - .030; G0 = G1 - BODY; hw = A * math.tan(math.pi / 8)
first = None
for i in range(8):                                              # every side: glass, lattice and a thin frame
    pv = empty(f"side_{i+1}", root); pv.rotation_euler = (0, 0, math.pi / 4 * i)
    box(f"glass_{i+1}", (2 * hw - .012, .003, BODY + .002), (0, -A + .010, (G0 + G1) / 2), root, GLASS[(0, 1, 0, 2, 0, 3, 0, 2)[i]], bevel=0, parent=pv)
    g = star_grille(f"lattice_{i+1}", -hw + .010, hw - .010, G0 + .010, G1 - .010, -A + .004, .065, .0036, .0030, root, br, parent=pv, light=True)
    first = first or g; g.data = first.data                     # one mesh for all sides
    for n, z in (("low", G0 + .006), ("high", G1 - .006)): box(f"bar_{n}_{i+1}", (2 * hw - .008, .008, .012), (0, -A + .005, z), root, dark, bevel=.0015, parent=pv)
    x, y = (hw - .0015) * 1, -(A - .0025)
    cyl(f"post_{i+1}", .0062, BODY + .002, (x, y, G0 - .001), root, br, 14, parent=pv)
    lathe(f"post_ring_{i+1}", [(.0060, -.010), (.0095, -.007), (.0072, -.003), (.0105, 0), (.0072, .003), (.0095, .007), (.0060, .010)], root, dark, 14, loc=(x, y, (G0 + G1) / 2), smooth=50, parent=pv)
lathe("bulb", [(0, G0 + .070), (.018, G0 + .074), (.034, G0 + .095), (.036, G0 + .120), (.026, G0 + .150), (.015, G0 + .175), (.015, G1 + .001), (0, G1 + .001)], root, glow, 28, smooth=60)
octagon("moulding_low", [(0, G0 - .030), (A - .006, G0 - .030), (A + .004, G0 - .026), (A + .014, G0 - .018), (A + .014, G0 - .011), (A + .006, G0 - .006), (A + .004, G0), (0, G0)], br)
ZL = G0 - .029                                                  # top of the bowl
bowl = [(.018, ZL - .112), (.050, ZL - .100), (.088, ZL - .076), (.118, ZL - .044), (.136, ZL)]
pierced("bowl", bowl, 20, 4, solid=(0,))
lit("bowl_glow", bowl)
lathe("drop", [(0, ZL - .190), (.003, ZL - .187), (.006, ZL - .176), (.015, ZL - .162), (.018, ZL - .150), (.013, ZL - .137), (.007, ZL - .130), (.007, ZL - .126), (.020, ZL - .118), (.023, ZL - .110), (.016, ZL - .106), (0, ZL - .106)], root, br, 32, smooth=50)

finish(a, {"02_lattice": dict(direction=(-.35, -1, .02), box=((-.14, -.17, G0 + .02), (.14, -.1, G1 + .03)), lens=70),
           "03_dome_and_chain": dict(direction=(-.5, -1, .35), box=((-.16, -.16, ZB - .02), (.16, .16, RZ + .10)), lens=70)}, hero=(-.6, -1, -.10), lift=2, exposure=-.5)
