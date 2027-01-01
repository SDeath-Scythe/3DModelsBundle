"""Materials and shapes that the hammam, the sauna and the massage room share."""
from hotelkit import *
from food import *
from linen import pile, bottle


def marble(): return mat("marble_grey", "#ffffff", .22, tex="marble_grey.jpg", coat=.35)
def red_marble(): return mat("marble_red", "#ffffff", .24, tex="marble_red.jpg", coat=.3)
def brass(): return mat("brass_polished", "#c9a251", .26, metal=1)
def steel(): return mat("steel_brushed", "#c6c8c9", .30, metal=1)
def mosaic(): return mat("mosaic_aqua", "#ffffff", .24, tex="mosaic_aqua.jpg", normal="mosaic_aqua_n.jpg", nstr=.7, coat=.3)
def zellige(): return mat("zellige_wall", "#ffffff", .22, tex="zellige_wall.jpg", normal="zellige_wall_n.jpg", nstr=.8, coat=.4)
def pine(): return mat("wood_spa", "#ffffff", .60, tex="wood_spruce.jpg")
def walnut(): return mat("wood_walnut", "#ffffff", .42, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.3, coat=.15)
def water(): return mat("water_clear", "#a9cfd2", .05, alpha=.45)
def dark(): return mat("shadow_dark", "#2c2a28", .8)


def ngon(r, n=8, turn=None, c=(0, 0)):
    """A regular outline with its corners at r. Without turn it lies flat on one side."""
    t = math.pi / n if turn is None else turn
    return [(c[0] + r * math.cos(t + 2 * math.pi * i / n), c[1] + r * math.sin(t + 2 * math.pi * i / n)) for i in range(n)]


def star(r, k=.765, n=8, c=(0, 0), turn=0):
    return [(c[0] + (r if i % 2 == 0 else r * k) * math.cos(turn + math.pi * i / n), c[1] + (r if i % 2 == 0 else r * k) * math.sin(turn + math.pi * i / n)) for i in range(2 * n)]


def ring(name, outer, inner, d0, d1, root, m, plane="xy", bevel=0, **k):
    """A flat frame between two outlines with the same number of points."""
    P = lambda p, d: {"xz": (p[0], d, p[1]), "xy": (p[0], p[1], d), "yz": (d, p[0], p[1])}[plane]
    bm = bmesh.new(); n = len(outer); V = [[bm.verts.new(P(p, d)) for p in pts] for d in (d0, d1) for pts in (outer, inner)]
    for a in range(n):
        b = (a + 1) % n
        for q in ((V[0][a], V[0][b], V[1][b], V[1][a]), (V[2][a], V[3][a], V[3][b], V[2][b]), (V[0][a], V[2][a], V[2][b], V[0][b]), (V[1][a], V[1][b], V[3][b], V[3][a])): bm.faces.new(q)
    if bevel:
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        bmesh.ops.bevel(bm, geom=[e for e in bm.edges if e.calc_face_angle(0) > math.radians(40)], offset=bevel, segments=2, profile=.5, affect="EDGES", clamp_overlap=True)
    return from_bm(name, bm, root, m, **k)


def lobed(name, prof, lobes, root, m, n=96, loc=(0, 0, 0), **k):
    """A turned body with soft ribs: prof = [(radius, height, depth of the ribs), ...] from the axis round to the axis again."""
    bm = bmesh.new(); R = []
    for r, z, d in prof:
        if r < 1e-6: R.append([bm.verts.new((0, 0, z))]); continue
        R.append([bm.verts.new(((r - d * (1 - abs(math.sin(lobes * a / 2)) ** .8)) * math.cos(a), (r - d * (1 - abs(math.sin(lobes * a / 2)) ** .8)) * math.sin(a), z)) for a in (2 * math.pi * i / n for i in range(n))])
    for a, b in zip(R, R[1:]):
        for i in range(n):
            j = (i + 1) % n
            bm.faces.new([a[0], b[j], b[i]] if len(a) == 1 else [a[i], a[j], b[0]] if len(b) == 1 else [a[i], a[j], b[j], b[i]])
    return from_bm(name, bm, root, m, loc=loc, smooth=50, **k)


def face(name, w, h, t, loc, turn, root, m, uv, n=1):
    """An upright tiled face, w wide, with n whole stars of the pattern side by side from its foot. loc = the middle of its foot; turn = where it looks."""
    dx, dz = ((.5 if n % 2 else 0) - .37) * uv, -.21 * uv
    bm = bmesh.new(); bm_box(bm, (w, t, h), (dx, 0, h / 2 + dz)); o = from_bm(name, bm, root, m, uv=uv, grain="z")
    for v in o.data.vertices: v.co.x -= dx; v.co.z -= dz
    o.location = loc; o.rotation_euler = (0, 0, turn); return o


def tiles(name, poly, d0, d1, root, m, uv=.300, star=(0, 0), loc=(0, 0, 0), **k):
    """An upright tiled sheet (prism in xz) with the middle of a star of the pattern at the point star of the poly."""
    sx, sz = .13 * uv - star[0], .29 * uv - star[1]
    return prism(name, [(x + sx, z + sz) for x, z in poly], d0, d1, root, m, uv=uv, loc=(loc[0] - sx, loc[1], loc[2] - sz), **k)


def arch(w, h, n=14, rise=None):
    """The outline of a pointed arch standing on z = 0, w wide and h high."""
    rise = rise or w * .62; s = h - rise; R = (w * w / 4 + rise * rise) / w; out = [(w / 2, 0)]
    a1 = math.asin(rise / R)
    right = [(w / 2 - R + R * math.cos(a1 * i / n), s + R * math.sin(a1 * i / n)) for i in range(n + 1)]
    return out + right + [(-x, z) for x, z in right[-2::-1]] + [(-w / 2, 0)]


def boards(name, n, size, step, first, root, m, bevel=.003, rot=None, **k):
    """A row of equal boards as one part: size of one, the way from one to the next, the middle of the first."""
    bm = bmesh.new()
    for i in range(n): bm_box(bm, size, tuple(first[a] + step[a] * i for a in range(3)), bevel, 1)
    return from_bm(name, bm, root, m, **k)


def petals(name, n, L, W, c, root, m, up=.25, seed=1, turn=0):
    """A small open flower lying at c."""
    bm = bmesh.new()
    for i in range(n): leaf(bm, L, W, c, (0, -math.degrees(up), turn + 360 * i / n), seed + i, 0, .05, -.15)
    return from_bm(name, bm, root, m, smooth=60)
