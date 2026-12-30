"""Parts the courtyard pieces share: materials, tile sheets, carved panels and the horseshoe arch."""
from hotelkit import *
BAY, SPRING, TOP, THICK, FOOT = 1.80, 2.10, 1.50, .30, .2535       # one arch: width, where it starts, its height, how thick, how wide the wall is where it starts
WALL_H, DADO = 3.60, 1.20

def plaster(): return mat("plaster_smooth", "#ece3d1", .82, normal="paint_n.jpg", nstr=.35)
def carved(): return mat("plaster_carved", "#ffffff", .85, tex="plaster_carved.jpg", normal="plaster_carved_n.jpg", nstr=1.0)
def wall_tiles(): return mat("zellige_wall", "#ffffff", .22, tex="zellige_wall.jpg", normal="zellige_wall_n.jpg", nstr=.8, coat=.4)
def floor_tiles(): return mat("zellige_floor", "#ffffff", .30, tex="zellige_floor.jpg", normal="zellige_floor_n.jpg", nstr=.7, coat=.25)
def glaze(name, c): return mat(name, c, .20, coat=.5)
def cedar(): return mat("wood_cedar", "#ffffff", .55, tex="wood_cedar.jpg")

def arc(r, cz, n=56):
    """points of a horseshoe from its right foot over the top to its left foot, standing on z = 0"""
    a0 = -math.asin(cz / r); return [(r * math.cos(a0 + (math.pi - 2 * a0) * i / n), cz + r * math.sin(a0 + (math.pi - 2 * a0) * i / n)) for i in range(n + 1)]
def around(pts, cz, hw, top):
    """the matching points on the frame round the arch: up the right side, along the top, down the left"""
    a0 = math.atan2(pts[0][1] - cz, pts[0][0]); ac = math.atan2(top - cz, hw); out = []
    for i, p in enumerate(pts):
        a = a0 + (math.pi - 2 * a0) * i / (len(pts) - 1); b = min(a, math.pi - a); sx = 1 if a <= math.pi / 2 else -1
        if b < 0: q = (hw, cz * (b - a0) / -a0)
        elif b < ac: q = (hw, cz + hw * math.tan(b))
        else: q = ((top - cz) / math.tan(b) if b < math.pi / 2 - 1e-6 else 0, top)
        out.append((sx * q[0], q[1]))
    k = min(range(len(out)), key=lambda i: math.dist(out[i], (hw, top))); out[k] = (hw, top); out[len(out) - 1 - k] = (-hw, top)
    return out
def strips(name, rows, root, m, both=True, **k):
    """skin over rows of (x, z) points, each row with its own depth y; both = the back too"""
    bm = bmesh.new()
    for s in ((1, -1) if both else (1,)):
        V = [[bm.verts.new((x, -s * y, z)) for x, z in pts] for pts, y in rows]
        for a, b in zip(V, V[1:]):
            for i in range(len(a) - 1): bm.faces.new((a[i], a[i + 1], b[i + 1], b[i]))
    return from_bm(name, bm, root, m, **k)
def panel(name, x0, x1, z0, z1, y, root, m, uv, du=0, **k):
    """flat face looking to the front, with the picture lined up on x = 0 and z = z0"""
    bm = bmesh.new(); f = bm.faces.new([bm.verts.new(p) for p in ((x0, y, 0), (x1, y, 0), (x1, y, z1 - z0), (x0, y, z1 - z0))]); lay = bm.loops.layers.uv.new("UVMap")
    for l in f.loops: l[lay].uv = (l.vert.co.x / uv + du, l.vert.co.z / uv)
    bm.normal_update()
    if f.normal.y > 0: f.normal_flip()
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m); return link(bpy.data.objects.new(name, me), root, (0, 0, z0), None, k.get("parent"))

# ---- the tiled eave: glazed half-round tiles on cedar brackets, sloping down over the courtyard
E0, E1, RISE_, PITCH = -.90, .30, .44, .15                                 # front edge, back edge, how much it climbs, one row of tiles
def eave(name, x0, x1, root, brackets=(), first=True):
    """Straight run from x0 to x1. Its front edge is at y = E0; the wall below has its face at y = 0. Returns the objects."""
    g, g2, w = glaze("glaze_green", "#1f6a4c"), glaze("glaze_green_dark", "#185940"), cedar(); out = []
    zf = .200; sl = (Vector((0, E1 - E0, RISE_))).normalized(); up = Vector((0, -sl.z, sl.y)); L = math.hypot(E1 - E0, RISE_); at = lambda x, s, h: Vector((x, E0, zf)) + sl * s + up * h
    bm = bmesh.new()                                                       # boards the tiles lie on
    P = [at(0, .02, -.034), at(0, L, -.034), at(0, L, -.012), at(0, .02, -.012)]
    bm_prism(bm, [(p.y, p.z) for p in P], x0 + .001, x1 - .001, plane="yz"); out.append(from_bm(name + "boards", bm, root, w, uv=.8, grain="x"))
    bm = bmesh.new(); n = round((x1 - x0) / PITCH); S = 4; ln = L / S
    for i in range(n):                                                     # troughs, then the round tiles that cover their joints
        xc = x0 + PITCH * (i + .5)
        for k in range(S):
            a, b = ln * k - (.0 if k == 0 else .012), ln * (k + 1); h0, h1 = .012, .0
            for hollow, xx, r, lift, mi in ((True, xc, .070, .040, 1),) + (((False, xc - PITCH / 2, .050, .014, 0),) if i or first else ()):
                ring = []
                for s, dh in ((a, h0), (b, h1)):
                    row = []
                    for j in range(9):
                        t = math.pi * j / 8; row.append(bm.verts.new(at(xx + r * math.cos(t), s, dh + lift + (-.43 if hollow else 1) * r * math.sin(t))))
                    ring.append(row)
                for j in range(8): bm.faces.new((ring[0][j], ring[0][j + 1], ring[1][j + 1], ring[1][j])).material_index = mi
                if not hollow:                                             # the round front of the cover tile
                    c = bm.verts.new(at(xx, a, h0 + lift))
                    for j in range(8): bm.faces.new((ring[0][j], c, ring[0][j + 1])).material_index = 0
    o = from_bm(name + "tiles", bm, root, [g, g2], smooth=60, uv=.5); m = o.modifiers.new("t", "SOLIDIFY"); m.thickness = .009; m.offset = -1; apply_mods(o); out.append(o)
    out.append(box(name + "edge_board", (x1 - x0, .026, .058), ((x0 + x1) / 2, E0 + .035, zf - .022), root, w, bevel=.004, uv=.8, grain="x"))
    out.append(box(name + "wall_board", (x1 - x0, .040, .110), ((x0 + x1) / 2, -.020, .390), root, w, bevel=.005, uv=.8, grain="x"))
    bm = bmesh.new(); bm_prism(bm, [(0, 0), (E1, 0), (E1, .606), (0, .496)], x0, x1, plane="yz"); out.append(from_bm(name + "wall", bm, root, plaster(), uv=.4))
    out.append(box(name + "coping", (x1 - x0, .110, .105), ((x0 + x1) / 2, E1 - .055, zf + RISE_ + .0375), root, g, bevel=.012))
    prof = [(0, 0), (0, .496), (-.80, .203), (-.80, .125), (-.770, .098), (-.70, .092), (-.66, .118), (-.60, .112), (-.55, .060), (-.42, .050), (-.36, .092), (-.30, .088), (-.24, .020), (-.10, 0)]
    for i, x in enumerate(brackets):
        b = prism(f"{name}bracket_{i+1}", prof, x - .035, x + .035, root, w, plane="yz", bevel=.005, uv=.8, grain="y"); out.append(b)
    return out
def rays():
    """lines of the star net, one repeat = 1 x 1, for things made of strips"""
    import importlib.util
    s = importlib.util.spec_from_file_location("z", os.path.join(HERE, "tools", "make_zellige.py")); z = importlib.util.module_from_spec(s); s.loader.exec_module(z); out = []
    for P in (z.OCT, z.SQ): st = z.star(P, 67.5); out += list(zip(st, st[1:] + st[:1]))
    return out
def clip(a, b, x0, x1, z0, z1):
    t0, t1 = 0, 1
    for p, d, lo, hi in ((a[0], b[0] - a[0], x0, x1), (a[1], b[1] - a[1], z0, z1)):
        if abs(d) < 1e-9:
            if p < lo - 1e-9 or p > hi + 1e-9: return None
            continue
        u, v = sorted(((lo - p) / d, (hi - p) / d)); t0, t1 = max(t0, u), min(t1, v)
    return None if t1 - t0 < 1e-4 else tuple((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for t in (t0, t1))
def star_grille(name, x0, x1, z0, z1, y, rep, w, d, root, m, parent=None, light=False):
    """grille of flat strips in the star net, w wide and d deep, inside a rectangle. light = for a grille with a board right behind it:
    it has no back faces, and every strip has its own depth so that no two lie in the same plane where they meet"""
    bm = bmesh.new(); cx = (x0 + x1) / 2; cz = (z0 + z1) / 2; used = {}
    for i in range(-12, 13):
        for j in range(-12, 13):
            for a, b in rays_():
                q = clip((cx + (a[0] + i - .5) * rep, cz + (a[1] + j - .5) * rep), (cx + (b[0] + i - .5) * rep, cz + (b[1] + j - .5) * rep), x0, x1, z0, z1)
                if not q: continue
                ends = [used.setdefault((round((p[0] + i) * 500), round((p[1] + j) * 500)), set()) for p in (a, b)]; lv = next(n for n in range(99) if n not in ends[0] | ends[1]); [e.add(lv) for e in ends]
                (ax, az), (bx, bz) = q; L = math.hypot(bx - ax, bz - az)
                if L < w * .6: continue
                M = Matrix.Translation(((ax + bx) / 2, y, (az + bz) / 2)) @ Matrix.Rotation(-math.atan2(bz - az, bx - ax), 4, "Y")
                n0 = len(bm.verts); fs = bm_box(bm, (L + w * .9, d + .0006 * (round(math.degrees(math.atan2(bz - az, bx - ax)) / 22.5) % 8) if not light else d + .0008 * lv, w)); bm.verts.ensure_lookup_table()
                if light: bm.normal_update(); bmesh.ops.delete(bm, geom=[f for f in fs if f.normal.y > .9], context="FACES_ONLY"); bm.verts.ensure_lookup_table()
                for v in bm.verts[n0:]: v.co = M @ v.co
    return from_bm(name, bm, root, m, uv=.8, parent=parent)
_rays = []
def rays_():
    if not _rays: _rays.extend(rays())
    return _rays
