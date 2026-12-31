"""Parts the Ramadan decorations share: crescents, stars, small lanterns, light bulbs, wires and Arabic words."""
from moorish import *
from mathutils.geometry import delaunay_2d_cdt
from shapely.geometry import Point, Polygon

_words = {}
def gold(): return mat("brass", "#b98a3e", .28, metal=1)
def gold_light(): return mat("gold_light", "#e2b862", .40, metal=.55)      # for flat faces and letters, which look dark in plain brass
def navy(): return mat("paint_navy", "#1b2a50", .55)
def warm(): return mat("light_warm", "#ffe2ae", .5, emit="#ffc877", estr=1.6)
def wire_mat(): return mat("wire_green", "#27331f", .6)
def pane(n):
    c, e = dict(amber=("#e8a02c", "#ff9c1a"), red=("#b3261c", "#e0301c"), blue=("#1f4f9c", "#2a62c8"), green=("#1f7a4a", "#25a05c"))[n]
    return mat("glass_" + n, c, .15, emit=e, estr=.55)


def crescent_pts(R, turn=0, n=40, r=.80, d=.34):
    """Outline of a crescent whose opening looks to +x, turned by `turn` degrees. r and d = size and shift of the cut, as parts of R."""
    r, d = r * R, d * R; x = (d * d + R * R - r * r) / (2 * d); y = math.sqrt(R * R - x * x); A, B = math.atan2(y, x), math.atan2(y, x - d)
    P = [(R * math.cos(t), R * math.sin(t)) for t in (A + (2 * math.pi - 2 * A) * i / n for i in range(n + 1))]
    P += [(d + r * math.cos(t), r * math.sin(t)) for t in (2 * math.pi - B - (2 * math.pi - 2 * B) * i / n for i in range(1, n))]
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn)); return [(px * c - py * s, px * s + py * c) for px, py in P]
def crescent_in(R, m, turn=0, n=40):
    """The same crescent, m smaller all round"""
    return crescent_pts(R - m, turn, n, (.80 * R + m) / (R - m), .34 * R / (R - m))
def star_pts(R, n=5, r=.45, turn=90):
    return [((R if i % 2 == 0 else R * r) * math.cos(math.radians(turn) + math.pi * i / n), (R if i % 2 == 0 else R * r) * math.sin(math.radians(turn) + math.pi * i / n)) for i in range(2 * n)]
def bm_plate(bm, pts, x, z, y0, y1, mi=0, turn=0, about=None):
    """Flat shape standing in the x z plane, from y0 to y1, turned about its upright axis"""
    n0 = len(bm.verts); bm_prism(bm, [(x + p, z + q) for p, q in pts], y0, y1, mi); bm.verts.ensure_lookup_table()
    if turn:
        ax = about or x; c, s = math.cos(turn), math.sin(turn)
        for v in bm.verts[n0:]: px, py = v.co.x - ax, v.co.y; v.co.x, v.co.y = ax + px * c - py * s, px * s + py * c
def scaled(pts, k): return [(p * k, q * k) for p, q in pts]


def bm_bulb(bm, p, r=.009, mi=0, cap=1, n=16):
    """Small light bulb that hangs from p, with its cap"""
    x, y, z = p; bm_lathe(bm, [(0, -r * 3.0), (r * .6, -r * 2.75), (r, -r * 2.0), (r * .8, -r * 1.1), (r * .5, -r * .62), (0, -r * .62)], n, (x, y, z), mi)
    bm_lathe(bm, [(0, -r * .7), (r * .58, -r * .7), (r * .58, r * .25), (0, r * .25)], n, (x, y, z), cap)


def bm_mini_lantern(bm, p, h=.12, glass=1, metal=0, n=6):
    """Little six-sided lantern that hangs from p, h high. Metal and glass are material numbers."""
    x, y, z = p; k = h / .12
    def L(prof, mi): bm_lathe(bm, [(r * k, q * k) for r, q in prof], n, (x, y, z), mi)
    L([(0, -.018), (.006, -.018), (.010, -.024), (.024, -.036), (.036, -.044), (.036, -.049), (0, -.049)][::-1], metal)
    L([(0, -.0485), (.029, -.0485), (.024, -.094), (0, -.094)][::-1], glass)
    L([(0, -.0935), (.028, -.0935), (.028, -.099), (.018, -.105), (.018, -.110), (.004, -.115), (0, -.120)][::-1], metal)
    for i in range(n):
        a = 2 * math.pi * i / n; bm_tube(bm, [Vector((x + r * k * math.cos(a), y + r * k * math.sin(a), z + q * k)) for r, q in ((.0300, -.048), (.0250, -.0945))], .0016 * k, 5, mi=metal)
    bm_tube(bm, [Vector((x + .008 * k * math.cos(t), y, z - .0095 * k + .008 * k * math.sin(t))) for t in (2 * math.pi * i / 12 for i in range(12))], .0013 * k, 5, closed=True, mi=metal)


def words(name, text, root, m, width=None, height=None, depth=.012, loc=(0, 0, 0), bevel=.0015, parent=None):
    """An Arabic word as raised letters that look to -Y; its back is at loc and its middle is on loc. Shapes come from tools/make_arabic.py."""
    if not _words: _words.update(json.load(open(os.path.join(HERE, "arabic.json"))))
    w = _words[text]; k = width / w["w"] if width else height / w["h"]
    bm = bmesh.new()
    for sh in w["shapes"]:                                                   # the front and its sloping edge are cut into triangles in 2D, so thin strokes and sharp tips can't fold
        P = Polygon(sh[0], sh[1:]); q = P.buffer(-bevel / k, join_style=2, mitre_limit=2).simplify(.0004); I = [g for g in getattr(q, "geoms", [q]) if not g.is_empty]
        def cut(polys):
            pts, eds, low = [], [], []
            for lv, g in polys:
                for r in (g.exterior, *g.interiors):
                    c = list(r.coords)[:-1]; o = len(pts); pts += [Vector(p_) for p_ in c]; low += [lv] * len(c); eds += [(o + i, o + (i + 1) % len(c)) for i in range(len(c))]
            vs, _, fs, ov, _, _ = delaunay_2d_cdt(pts, eds, [], 0, 1e-7)
            return vs, [f for f in fs if P.contains(Point(sum((vs[i] for i in f), Vector((0, 0))) / 3))], [any(low[i] for i in o_) for o_ in ov]
        vs, fs, low = cut([(True, P)] + [(False, g) for g in I]); front = [bm.verts.new((v.x * k, -depth + (bevel if l else 0), v.y * k)) for v, l in zip(vs, low)]
        for f in fs: bm.faces.new([front[i] for i in f])
        vb, fb, _ = cut([(True, P)]); back = [bm.verts.new((v.x * k, 0, v.y * k)) for v in vb]
        for f in fb: bm.faces.new([back[i] for i in reversed(f)])
        near = lambda L, p_: min(range(len(L)), key=lambda i: (L[i] - p_).length_squared); lows = [i for i, l in enumerate(low) if l]
        for r in (P.exterior, *P.interiors):
            c = [Vector(p_) for p_ in list(r.coords)[:-1]]; F = [front[lows[near([vs[i] for i in lows], p_)]] for p_ in c]; K = [back[near(vb, p_)] for p_ in c]
            for i in range(len(c)): j = (i + 1) % len(c); bm.faces.new((F[i], F[j], K[j], K[i]))
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS"); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return from_bm(name, bm, root, m, loc=loc, smooth=30, uv=.3, parent=parent)
def sag(x0, x1, drop, n=40):
    """points of a wire that hangs between (x0, 0) and (x1, 0)"""
    c = (x0 + x1) / 2; h = (x1 - x0) / 2; return [Vector((x0 + (x1 - x0) * i / n, 0, -drop * (1 - ((x0 + (x1 - x0) * i / n - c) / h) ** 2))) for i in range(n + 1)]
