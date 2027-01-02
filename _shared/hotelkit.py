"""Shared kit for the hotel item models.

Metres, Z up, item stands on z=0, centred in plan, front faces Blender -Y
(which becomes +Z in three.js). Every item is one root empty with named parts.
"""
import bpy, bmesh, math, os, sys, json, argparse, random
from mathutils import Vector, Matrix, Euler, noise

HERE = os.path.dirname(os.path.abspath(__file__))
TEX = os.path.join(HERE, "textures")
_mats = {}


def args():
    p = argparse.ArgumentParser()
    p.add_argument("out")
    p.add_argument("--samples", type=int, default=14)
    p.add_argument("--res-scale", type=int, default=100)
    p.add_argument("--views", default="")
    p.add_argument("--no-render", action="store_true")
    a = p.parse_args(sys.argv[1:])
    a.out = os.path.abspath(a.out)
    os.makedirs(a.out, exist_ok=True)
    return a


def start(key):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    _mats.clear()
    sc = bpy.context.scene
    sc.unit_settings.system = "METRIC"
    col = bpy.data.collections.new(key)
    sc.collection.children.link(col)
    root = bpy.data.objects.new(key, None)
    root.empty_display_size = 0.2
    col.objects.link(root)
    sc["item"] = key
    return root


# ---------------------------------------------------------------- materials
def srgb(h):
    h = h.lstrip("#")
    v = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in v) + (1,)


def mat(name, color="#cccccc", rough=0.6, metal=0.0, tex=None, normal=None, nstr=0.5,
        coat=0.0, alpha=1.0, emit=None, estr=0.0, sheen=0.0, trans=0.0, rough_tex=None, double=False):
    """Plain Principled material. tex/normal are file names in _shared/textures."""
    if name in _mats:
        return _mats[name]
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    c = srgb(color) if isinstance(color, str) else color
    b.inputs["Base Color"].default_value = c
    m.diffuse_color = c
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if coat:
        b.inputs["Coat Weight"].default_value = coat
        b.inputs["Coat Roughness"].default_value = 0.12
    if sheen:
        b.inputs["Sheen Weight"].default_value = sheen
        b.inputs["Sheen Roughness"].default_value = 0.45
        b.inputs["Sheen Tint"].default_value = c
    if trans:
        b.inputs["Transmission Weight"].default_value = trans
    if alpha < 1:
        b.inputs["Alpha"].default_value = alpha
        m.surface_render_method = "BLENDED"
    if emit:
        b.inputs["Emission Color"].default_value = srgb(emit)
        b.inputs["Emission Strength"].default_value = estr
    m.use_backface_culling = not (double or alpha < 1)

    def img(f, data):
        n = nt.nodes.new("ShaderNodeTexImage")
        i = bpy.data.images.load(os.path.join(TEX, f), check_existing=True)
        i.colorspace_settings.name = "Non-Color" if data else "sRGB"
        if not i.packed_file:
            i.pack()
        n.image = i
        uv = nt.nodes.new("ShaderNodeUVMap")
        uv.uv_map = "UVMap"
        nt.links.new(uv.outputs[0], n.inputs[0])
        return n
    if tex:
        n = img(tex, False)
        if color in ("#cccccc", "#ffffff"):
            nt.links.new(n.outputs[0], b.inputs["Base Color"])
        else:                                    # tint: exports as baseColorFactor
            mx = nt.nodes.new("ShaderNodeMix")
            mx.data_type = "RGBA"
            mx.blend_type = "MULTIPLY"
            mx.inputs[0].default_value = 1.0
            nt.links.new(n.outputs[0], mx.inputs[6])
            mx.inputs[7].default_value = c
            nt.links.new(mx.outputs[2], b.inputs["Base Color"])
    if normal:
        n = img(normal, True)
        nm = nt.nodes.new("ShaderNodeNormalMap")
        nm.uv_map = "UVMap"
        nm.inputs[0].default_value = nstr
        nt.links.new(n.outputs[0], nm.inputs[1])
        nt.links.new(nm.outputs[0], b.inputs["Normal"])
    if rough_tex:
        n = img(rough_tex, True)
        s = nt.nodes.new("ShaderNodeSeparateColor")
        nt.links.new(n.outputs[0], s.inputs[0])
        nt.links.new(s.outputs[1], b.inputs["Roughness"])
    _mats[name] = m
    return m


# ---------------------------------------------------------------- geometry
def link(ob, root, loc=None, rot=None, parent=None):
    root.users_collection[0].objects.link(ob)
    ob.parent = parent or root
    if loc:
        ob.location = loc
    if rot:
        ob.rotation_euler = rot
    return ob


def from_bm(name, bm, root, mats, loc=(0, 0, 0), rot=None, smooth=35, uv=1.0, grain="auto", parent=None, keep_uv=False):
    """uv = metres per texture tile; grain = axis the texture's V runs along."""
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if all(len(e.link_faces) == 2 for e in bm.edges) and bm.calc_volume(signed=True) < 0:
        bmesh.ops.reverse_faces(bm, faces=bm.faces)
    if not keep_uv:
        box_uv(bm, uv, grain)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    for m in (mats if isinstance(mats, (list, tuple)) else [mats]):
        me.materials.append(m)
    if smooth:
        me.shade_smooth()
        me.set_sharp_from_angle(angle=math.radians(smooth))
    ob = bpy.data.objects.new(name, me)
    return link(ob, root, loc, rot, parent)


def box_uv(bm, scale=1.0, grain="auto"):
    bm.normal_update()
    lay = bm.loops.layers.uv.get("UVMap") or bm.loops.layers.uv.new("UVMap")
    if grain == "auto":
        lo = [min(v.co[i] for v in bm.verts) for i in range(3)]
        hi = [max(v.co[i] for v in bm.verts) for i in range(3)]
        g = max(range(3), key=lambda i: hi[i] - lo[i])
    else:
        g = "xyz".index(grain)
    for f in bm.faces:
        n = f.normal
        a = max(range(3), key=lambda i: abs(n[i]))
        o = [i for i in range(3) if i != a]
        v = g if g in o else o[1]
        u = o[0] if o[1] == v else o[1]
        for l in f.loops:
            l[lay].uv = (l.vert.co[u] / scale + a * 0.37, l.vert.co[v] / scale + a * 0.21)


def bm_box(bm, size, c=(0, 0, 0), bevel=0.0, seg=2, mi=0, edges="all"):
    r = bmesh.ops.create_cube(bm, size=1.0)
    vs = r["verts"]
    for v in vs:
        v.co = Vector((v.co.x * size[0] + c[0], v.co.y * size[1] + c[1], v.co.z * size[2] + c[2]))
    fs = {f for v in vs for f in v.link_faces}
    if bevel:
        es = {e for v in vs for e in v.link_edges}
        if edges != "all":
            ax = "xyz".index(edges)
            es = {e for e in es if abs((e.verts[0].co - e.verts[1].co).normalized()[ax]) > .9}
        g = bmesh.ops.bevel(bm, geom=list(es), offset=bevel, segments=seg, profile=0.5, affect="EDGES", clamp_overlap=True)
        fs = {f for f in fs if f.is_valid} | set(g["faces"])
    for f in fs:
        f.material_index = mi
    return fs


def box(name, size, c, root, m, bevel=0.002, seg=2, uv=1.0, grain="auto", **k):
    """Box as its own object, origin at its centre."""
    bm = bmesh.new()
    bm_box(bm, size, (0, 0, 0), bevel, seg)
    return from_bm(name, bm, root, m, loc=c, uv=uv, grain=grain, **k)


def bm_lathe(bm, prof, n=32, c=(0, 0, 0), mi=0, axis="z"):
    """prof: [(r,z)...] bottom to top; r==0 closes with a pole."""
    rings = []
    def P(r, z, a):
        p = (r * math.cos(a), r * math.sin(a), z)
        if axis == "x":
            p = (z, p[0], p[1])
        elif axis == "y":
            p = (p[0], z, p[1])
        return Vector(p) + Vector(c)
    for r, z in prof:
        if r < 1e-6:
            rings.append([bm.verts.new(P(0, z, 0))])
        else:
            rings.append([bm.verts.new(P(r, z, 2 * math.pi * i / n)) for i in range(n)])
    fs = []
    for a, b in zip(rings, rings[1:]):
        if len(a) == len(b) == 1:
            continue                                         # two points on the axis, nothing to fill
        for i in range(n):
            j = (i + 1) % n
            q = [a[0], b[j], b[i]] if len(a) == 1 else [a[i], a[j], b[0]] if len(b) == 1 else [a[i], a[j], b[j], b[i]]
            f = bm.faces.new(q)
            f.material_index = mi
            fs.append(f)
    return fs


def bm_cyl(bm, r, z0, z1, n=32, c=(0, 0, 0), bev=0.0, mi=0, axis="z"):
    if bev:
        pr = [(0, z0), (r - bev, z0), (r - bev * .3, z0 + bev * .3), (r, z0 + bev), (r, z1 - bev), (r - bev * .3, z1 - bev * .3), (r - bev, z1), (0, z1)]
    else:
        pr = [(0, z0), (r, z0), (r, z1), (0, z1)]
    return bm_lathe(bm, pr, n, c, mi, axis)


def lathe(name, prof, root, m, n=32, loc=(0, 0, 0), axis="z", **k):
    bm = bmesh.new()
    bm_lathe(bm, prof, n, axis=axis)
    return from_bm(name, bm, root, m, loc=loc, **k)


def cyl(name, r, h, loc, root, m, n=32, bev=0.0, axis="z", **k):
    """Cylinder with its origin at the bottom/start centre."""
    bm = bmesh.new()
    bm_cyl(bm, r, 0, h, n, bev=bev, axis=axis)
    return from_bm(name, bm, root, m, loc=loc, **k)


def rod(name, r, h, mid, root, m, n=32, bev=0.0, axis="z", **k):
    """Cylinder with its origin in the middle of its length."""
    c = list(mid); c["xyz".index(axis)] -= h / 2
    return cyl(name, r, h, c, root, m, n, bev, axis, **k)


def smooth_path(pts, n=8, closed=False):
    """Catmull-Rom through pts."""
    P = [Vector(p) for p in pts]
    out = []
    N = len(P)
    for i in range(N if closed else N - 1):
        g = (lambda k: P[k % N]) if closed else (lambda k: P[min(max(k, 0), N - 1)])
        p0, p1, p2, p3 = g(i - 1), g(i), g(i + 1), g(i + 2)
        for s in range(n):
            t = s / n
            out.append(.5 * ((2 * p1) + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3))
    if not closed:
        out.append(P[-1])
    return out


def bm_tube(bm, pts, r, n=10, closed=False, mi=0, cap=True):
    P = [Vector(p) for p in pts]
    N = len(P)
    T = []
    for i in range(N):
        a, b = (P[i - 1], P[(i + 1) % N]) if closed else (P[max(i - 1, 0)], P[min(i + 1, N - 1)])
        T.append((b - a).normalized())
    up = Vector((0, 0, 1)) if abs(T[0].z) < .9 else Vector((1, 0, 0))
    nrm = (up - T[0] * up.dot(T[0])).normalized()
    rings = []
    for i in range(N):
        nrm = (nrm - T[i] * nrm.dot(T[i])).normalized()
        bi = T[i].cross(nrm)
        rr = r[i] if isinstance(r, (list, tuple)) else r
        rings.append([bm.verts.new(P[i] + (nrm * math.cos(2 * math.pi * k / n) + bi * math.sin(2 * math.pi * k / n)) * rr) for k in range(n)])
    for i in range(N if closed else N - 1):
        a, b = rings[i], rings[(i + 1) % N]
        off = 0
        if closed and i == N - 1:                 # match twist at the seam
            off = min(range(n), key=lambda o: (a[0].co - b[o].co).length)
        for k in range(n):
            f = bm.faces.new([a[k], a[(k + 1) % n], b[(k + 1 + off) % n], b[(k + off) % n]])
            f.material_index = mi
    if cap and not closed:
        for rg, s in ((rings[0], -1), (rings[-1], 1)):
            f = bm.faces.new(rg if s > 0 else rg[::-1])
            f.material_index = mi


def tube(name, pts, r, root, m, n=10, closed=False, loc=(0, 0, 0), **k):
    bm = bmesh.new()
    bm_tube(bm, pts, r, n, closed)
    return from_bm(name, bm, root, m, loc=loc, smooth=k.pop("smooth", 50), **k)


def bm_prism(bm, poly, y0, y1, mi=0, plane="xz"):
    """Extrude a 2D polygon (no holes) between y0 and y1 on the axis normal to plane."""
    def P(p, d):
        return {"xz": (p[0], d, p[1]), "xy": (p[0], p[1], d), "yz": (d, p[0], p[1])}[plane]
    a = [bm.verts.new(P(p, y0)) for p in poly]
    b = [bm.verts.new(P(p, y1)) for p in poly]
    n = len(poly)
    fs = [bm.faces.new(a), bm.faces.new(b[::-1])]
    fs += [bm.faces.new([a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]]) for i in range(n)]
    for f in fs:
        f.material_index = mi
    return fs


def loft(name, rings, root, m, cap=True, closed=False, dome=0, smooth=50, soft_end=0, **k):
    """Skin over a row of same-length closed rings of points. dome bulges the two end caps outwards (metres).
    soft_end rounds the edge between the skin and the end caps with that radius."""
    if soft_end:
        def turn(r, q):
            r = [Vector(p) for p in r]; c = sum(r, Vector()) / len(r)
            out = (c - sum((Vector(p) for p in q), Vector()) / len(q)).normalized()
            return [[p + (c - p).normalized() * soft_end * (1 - math.cos(t)) + out * soft_end * math.sin(t) for p in r] for t in (math.radians(22 * i) for i in range(1, 5))]
        rings = turn(rings[0], rings[1])[::-1] + list(rings) + turn(rings[-1], rings[-2])
    bm = bmesh.new()
    R = [[bm.verts.new(p) for p in r] for r in rings]
    n = len(R[0])
    for a_, b_ in zip(R, R[1:] + (R[:1] if closed else [])):
        for i in range(n):
            bm.faces.new([a_[i], a_[(i + 1) % n], b_[(i + 1) % n], b_[i]])
    if cap and not closed:
        for r, q in ((R[0], rings[1]), (R[-1], rings[-2])):
            c = sum((v.co for v in r), Vector()) / n
            out = (c - sum((Vector(p) for p in q), Vector()) / n).normalized()
            last = r
            for t, h in ((.86, .55), (.6, .85), (.3, .98)):
                now = [bm.verts.new(c + (v.co - c) * t + out * dome * h) for v in r]
                for i in range(n):
                    bm.faces.new([last[i], last[(i + 1) % n], now[(i + 1) % n], now[i]])
                last = now
            bm.faces.new(last)
    return from_bm(name, bm, root, m, smooth=smooth, **k)


def dshape(w, d, z, back=0.0, e=2.3, eb=7, n=56):
    """Ring for ceramics: a flat-ish back at y = back, a rounded front at y = back - d. e and eb = how square front and back are."""
    out = []
    yc = back - d * .42
    for i in range(n):
        t = 2 * math.pi * i / n
        c, s_ = math.cos(t), math.sin(t)
        q = eb if s_ > 0 else e
        q = e + (q - e) * min(1, abs(s_) * 1.6) if s_ > 0 else e
        x = math.copysign(abs(c) ** (2 / q), c) * w / 2
        y = math.copysign(abs(s_) ** (2 / q), s_) * (back - yc if s_ > 0 else d - (back - yc))
        out.append(Vector((x, yc + y, z)))
    return out


def rounded_rect(w, h, r, n=6, c=(0, 0)):
    out = []
    for cx, cy, a0 in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)):
        for i in range(n + 1):
            a = math.radians(a0 + 90 * i / n)
            out.append((c[0] + cx + r * math.cos(a), c[1] + cy + r * math.sin(a)))
    return out


def prism(name, poly, d0, d1, root, m, plane="xz", bevel=0.0, seg=2, loc=(0, 0, 0), **k):
    bm = bmesh.new()
    bm_prism(bm, poly, d0, d1, plane=plane)
    if bevel:
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        cap = [e for e in bm.edges if e.calc_face_angle(0) > math.radians(40)]
        bmesh.ops.bevel(bm, geom=cap, offset=bevel, segments=seg, profile=.5, affect="EDGES", clamp_overlap=True)
    return from_bm(name, bm, root, m, loc=loc, **k)


def empty(name, root, loc=(0, 0, 0), parent=None):
    """Pivot for a part that moves: a door leaf on its hinge line, a drawer on its runners."""
    e = bpy.data.objects.new(name, None)
    e.empty_display_size = .1
    return link(e, root, loc, None, parent)


def bm_slab(bm, xs, zs, y0, y1, holes=(), mi=0):
    """Upright slab cut into a grid at xs and zs; holes lists the (column, row) cells left open."""
    nx, nz = len(xs) - 1, len(zs) - 1
    solid = {(i, k) for i in range(nx) for k in range(nz)} - set(holes)
    V = {}
    def v(i, k, y):
        if (i, k, y) not in V:
            V[i, k, y] = bm.verts.new((xs[i], y, zs[k]))
        return V[i, k, y]
    for i, k in solid:
        q = [(i, k), (i + 1, k), (i + 1, k + 1), (i, k + 1)]
        fs = [[v(*p, y0) for p in q], [v(*p, y1) for p in q[::-1]]]
        for (a, b), n in zip(zip(q, q[1:] + q[:1]), ((i, k - 1), (i + 1, k), (i, k + 1), (i - 1, k))):
            if n not in solid:
                fs.append([v(*b, y0), v(*a, y0), v(*a, y1), v(*b, y1)])
        for f in fs:
            bm.faces.new(f).material_index = mi


def slab(name, xs, zs, y0, y1, root, m, holes=(), bevel=.002, seg=2, loc=(0, 0, 0), **k):
    bm = bmesh.new()
    bm_slab(bm, xs, zs, y0, y1, holes)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if bevel:
        es = [e for e in bm.edges if e.calc_face_angle(0) > math.radians(40)]
        bmesh.ops.bevel(bm, geom=es, offset=bevel, segments=seg, profile=.5, affect="EDGES", clamp_overlap=True)
    return from_bm(name, bm, root, m, loc=loc, **k)


def apply_mods(ob):
    dg = bpy.context.evaluated_depsgraph_get()
    me = bpy.data.meshes.new_from_object(ob.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg)
    old = ob.data
    ob.modifiers.clear()
    ob.data = me
    me.name = ob.name
    if old.users == 0:
        bpy.data.meshes.remove(old)
    return ob


def flat_faces(ob):
    """Weight the shading by face area, so a flat face with rounded edges really reflects like a flat face."""
    ob.modifiers.new("weighted", "WEIGHTED_NORMAL").keep_sharp = True
    ob.modifiers["weighted"].weight = 100
    return apply_mods(ob)


def soft(ob, levels=1):
    m = ob.modifiers.new("sub", "SUBSURF")
    m.levels = m.render_levels = levels
    return apply_mods(ob)


def cushion(name, w, h, t, root, m, loc=(0, 0, 0), rot=None, n=36, seed=1, pinch=0.10, wr=0.010, uv=0.25, parent=None):
    """Stuffed pillow/cushion lying in XY, thickness t, softly pinched corners and seam creases."""
    bm = bmesh.new()
    lay = bm.loops.layers.uv.new("UVMap")
    grid = {}
    seam = min(.0035, t * .06)                               # half the thickness of the sewn edge
    def pt(i, j, s):
        u, v = 2 * i / n - 1, 2 * j / n - 1
        au, av = abs(u), abs(v)
        # sides pull in between the corners
        x = u * w / 2 * (1 - pinch * (1 - av ** 2) * au ** 3)
        y = v * h / 2 * (1 - pinch * (1 - au ** 2) * av ** 3)
        cr = min(w, h) * .10                                 # corners are rounded, never needle sharp
        cx, cy = w / 2 - cr, h / 2 - cr
        if abs(x) > cx and abs(y) > cy:
            a_, b_ = (abs(x) - cx) / cr, (abs(y) - cy) / cr
            x = math.copysign(cx + cr * a_ * math.sqrt(1 - b_ * b_ / 2), x)
            y = math.copysign(cy + cr * b_ * math.sqrt(1 - a_ * a_ / 2), y)
        e = max(0, (1 - au ** 2.4)) ** .55 * max(0, (1 - av ** 2.4)) ** .55
        rad = min(1 - au, 1 - av)
        p = Vector((x * 7 + seed * 3.1, y * 7, s * 5 + seed))
        wrk = noise.noise(p) * wr * 1.6 + noise.noise(p * 2.3) * wr * .7
        ang = math.atan2(v, u)
        crease = math.sin(ang * 26 + noise.noise(p * .8) * 5) * wr * .55 * math.exp(-rad * 9) * min(1, rad * 14)
        return Vector((x, y, s * (seam + e * (t / 2 - seam) + (wrk + crease) * min(1, e * 1.6))))
    for s in (1, -1):
        for i in range(n + 1):
            for j in range(n + 1):
                grid[s, i, j] = bm.verts.new(pt(i, j, s))
    for s in (1, -1):
        for i in range(n):
            for j in range(n):
                q = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
                if s < 0:
                    q = q[::-1]
                f = bm.faces.new([grid[s, a, b] for a, b in q])
                for l, (a, b) in zip(f.loops, q):
                    l[lay].uv = (a / n * w / uv, b / n * h / uv + (s < 0) * .5)
    rim = [(i, 0) for i in range(n)] + [(n, j) for j in range(n)] + [(i, n) for i in range(n, 0, -1)] + [(0, j) for j in range(n, 0, -1)]
    for p, q in zip(rim, rim[1:] + rim[:1]):
        f = bm.faces.new([grid[-1, *p], grid[-1, *q], grid[1, *q], grid[1, *p]])
        for l, (a, b, k) in zip(f.loops, ((*p, 0), (*q, 0), (*q, .02), (*p, .02))):
            l[lay].uv = ((a * w + b * h) / n / uv, k)
    return from_bm(name, bm, root, m, loc=loc, rot=rot, smooth=100, keep_uv=True, parent=parent)


# ---------------------------------------------------------------- output
def item_objects():
    return [o for o in bpy.data.collections[bpy.context.scene["item"]].all_objects]


def bounds():
    bpy.context.view_layer.update()
    lo, hi = Vector((9e9,) * 3), Vector((-9e9,) * 3)
    for o in item_objects():
        if o.type == "MESH":
            for c in o.data.vertices:
                w = o.matrix_world @ c.co
                for i in range(3):
                    lo[i] = min(lo[i], w[i])
                    hi[i] = max(hi[i], w[i])
    return lo, hi


def _area(name, loc, target, size, power, col, color=(1, 1, 1)):
    l = bpy.data.lights.new(name, "AREA")
    l.shape = "RECTANGLE"
    l.size = l.size_y = size
    l.energy = power
    l.color = color
    o = bpy.data.objects.new(name, l)
    o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    col.objects.link(o)


def studio(lo, hi, exposure=-0.35, lift=0):
    sc = bpy.context.scene
    col = bpy.data.collections.new("studio")
    sc.collection.children.link(col)
    ctr = (lo + hi) / 2
    R = max((hi - lo).length / 2, .05)
    # one-piece cyclorama scaled to the item, open all round so every view works
    bm = bmesh.new()
    bm_lathe(bm, [(0, 0), (R * 9, 0), (R * 12, R * 1.0), (R * 13.5, R * 4), (R * 14, R * 12)], 96)
    me = bpy.data.meshes.new("backdrop")
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(me)
    bm.free()
    me.shade_smooth()
    b = bpy.data.objects.new("backdrop", me)
    b.location = (ctr.x, ctr.y, lo.z - .0008 - lift * R)
    col.objects.link(b)
    bm_ = mat("studio_backdrop", "#bdb7ad", .9)
    bm_.use_backface_culling = False
    me.materials.append(bm_)
    w = bpy.data.worlds.new("w")
    sc.world = w
    w.use_nodes = True
    w.node_tree.nodes["Background"].inputs[0].default_value = (.80, .82, .86, 1)
    w.node_tree.nodes["Background"].inputs[1].default_value = .55
    k = R * R
    _area("key", ctr + Vector((-2.6, -3.0, 3.4)) * R, ctr, 1.9 * R, 270 * k, col, (1, .96, .90))
    _area("fill", ctr + Vector((3.6, -2.0, 1.8)) * R, ctr, 3.2 * R, 75 * k, col, (.92, .96, 1))
    _area("rim", ctr + Vector((1.6, 3.6, 3.0)) * R, ctr, 2.0 * R, 150 * k, col)
    sc.view_settings.view_transform = "AgX"
    try:
        sc.view_settings.look = "AgX - Medium High Contrast"
    except TypeError:
        pass
    sc.view_settings.exposure = exposure


def camera(name, lo, hi, direction, lens=60, fill=0.86, target=None, dist=None, box=None):
    """Aim along direction and back off until box (default: whole item) fits the frame."""
    sc = bpy.context.scene
    a, b = box or (lo, hi)
    a, b = Vector(a), Vector(b)
    d = Vector(direction).normalized()
    cam = bpy.data.cameras.new(name)
    cam.lens = lens
    cam.clip_start = .005
    o = bpy.data.objects.new(name, cam)
    bpy.data.collections["studio"].objects.link(o)
    q = (-d).to_track_quat("-Z", "Y")
    o.rotation_euler = q.to_euler()
    ax = q @ Vector((1, 0, 0)), q @ Vector((0, 1, 0))
    t = Vector(target) if target else (a + b) / 2
    hx = 18 / lens
    hy = hx * sc.render.resolution_y / sc.render.resolution_x
    cs = [Vector((x, y, z)) for x in (a.x, b.x) for y in (a.y, b.y) for z in (a.z, b.z)]
    for _ in range(4 if not target else 1):       # centre then fit
        need = max(max(abs((c - t).dot(ax[0])) / hx, abs((c - t).dot(ax[1])) / hy) / fill + (c - t).dot(d) for c in cs)
        if not target:
            loc = t + d * need
            px = [((c - loc).dot(ax[0]) / -(c - loc).dot(d) if (c - loc).dot(d) < 0 else 0, (c - loc).dot(ax[1]) / max(1e-6, -(c - loc).dot(d))) for c in cs]
            mx = (max(p[0] for p in px) + min(p[0] for p in px)) / 2
            my = (max(p[1] for p in px) + min(p[1] for p in px)) / 2
            t = t + (ax[0] * mx + ax[1] * my) * need
    o.location = t + d * (dist or need)
    return o


STD = {"01_hero_three_quarter": (-.62, -1, .50), "04_front": (0, -1, .10), "05_side": (1, 0, .10),
       "06_top_down": (0, -.02, 1), "07_back": (.55, 1, .42)}


def both_sides(*names):
    """These meshes are thin sheets that you see from both sides, such as a folded cloth or the rim of a pan."""
    for n in names:
        for m in bpy.data.objects[n].data.materials: m.use_backface_culling = False


def outward(*names):
    """Turn the pieces of these meshes that face the wrong way: a face is only seen from its front in a web page. The front of a piece is the side that sees more of the open air."""
    from mathutils.bvhtree import BVHTree
    bpy.context.view_layer.update(); V, F = [], []
    for o in bpy.data.objects:
        if o.type != "MESH" or o.hide_render: continue
        b = len(V); V += [o.matrix_world @ v.co for v in o.data.vertices]; F += [[b + i for i in p.vertices] for p in o.data.polygons]
    tree = BVHTree.FromPolygons(V, F); rnd = random.Random(1); dirs = [Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(0, 1))).normalized() for _ in range(48)]
    for name in names:
        o = bpy.data.objects[name]; M = o.matrix_world; N = M.to_3x3().inverted().transposed(); bm = bmesh.new(); bm.from_mesh(o.data); bm.faces.ensure_lookup_table(); left = set(bm.faces); turned = 0
        while left:
            f = left.pop(); part, todo = [f], [f]
            while todo:
                for l in todo.pop().loops:
                    for m in l.edge.link_loops:                    # a neighbour that is wound the same way runs along the edge the other way round
                        if m.face in left and m.vert != l.vert: left.discard(m.face); part.append(m.face); todo.append(m.face)
            score = 0
            for f in rnd.sample(part, min(24, len(part))):
                n = (N @ f.normal).normalized(); c = M @ f.calc_center_median()
                for d in dirs:
                    s = 1 if d.dot(n) > 0 else -1
                    if tree.ray_cast(c + n * s * 2e-4, d)[0] is None: score += s * f.calc_area()
            if score < 0: bmesh.ops.reverse_faces(bm, faces=part); turned += len(part)
        bm.to_mesh(o.data); bm.free(); print(f"outward: {name}: {turned} of {len(o.data.polygons)} faces turned")


def finish(a, details, exposure=-0.35, hero=None, views=None, lift=0):
    """details: {'02_closeup_x': dict(direction=, box=((lo),(hi)), lens=)}. Saves .blend, GLB, renders.
    lift floats a wall or ceiling item above the studio floor, in item radii.
    A view with pose=(0,) shows the item after the first move in its item.json."""
    sc = bpy.context.scene
    key = sc["item"]
    lo, hi = bounds()
    for o in item_objects():
        if o.type == "MESH":
            assert max(abs(s - 1) for s in o.scale) < 1e-6, o.name
    for o in item_objects():
        if o.type == "MESH" and len(o.data.polygons) < 3000 and o.data.users == 1:
            flat_faces(o)
    bpy.ops.object.select_all(action="DESELECT") if bpy.context.mode == "OBJECT" and bpy.context.view_layer.objects.active else None
    sc.render.resolution_x, sc.render.resolution_y = 1280, 800
    studio(lo, hi, exposure, lift)
    V = {k: dict(direction=d) for k, d in STD.items()}
    if hero:
        V["01_hero_three_quarter"]["direction"] = hero
    V.update(details)
    V.update(views or {})
    global POSES
    POSES = {k: v["pose"] for k, v in V.items() if "pose" in v}
    cams = {k: camera(k, lo, hi, **{i: j for i, j in v.items() if i != "pose"}) for k, v in sorted(V.items())}
    sc.camera = cams["01_hero_three_quarter"]
    glb = os.path.join(a.out, key + ".glb")
    lc = bpy.context.view_layer.layer_collection.children[key]
    bpy.context.view_layer.active_layer_collection = lc
    bpy.ops.export_scene.gltf(filepath=glb, export_format="GLB", use_active_collection=True, export_apply=True,
                              export_yup=True, export_image_format="JPEG", export_image_quality=88,
                              export_cameras=False, export_lights=False, export_extras=False, export_animations=False)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(a.out, key + ".blend"), compress=True)
    d = hi - lo
    tris = sum(len(p.vertices) - 2 for o in item_objects() if o.type == "MESH" for p in o.data.polygons)
    print(f"ITEM {key} size {d.x:.3f} x {d.y:.3f} x {d.z:.3f} m, {tris} tris, {os.path.getsize(glb)/1e6:.2f} MB, "
          f"{sum(o.type=='MESH' for o in item_objects())} parts")
    json.dump(dict(key=key, w=round(d.x, 3), d=round(d.y, 3), h=round(d.z, 3), tris=tris), open(os.path.join(a.out, key + ".json"), "w"))
    if not a.no_render:
        render(a)


POSES = {}


def posed(a, moves):
    """Put moving parts where the moves of item.json take them (that file uses y up). Returns what puts them back."""
    M = json.load(open(os.path.join(a.out, "item.json")))["moves"]; old = []
    for m in [p for i in moves for p in [M[i]] + M[i].get("also", [])]:
        o = bpy.data.objects[m["node"]]; old.append((o, o.location.copy(), o.rotation_euler.copy()))
        if "slide" in m: x, y, z = m["slide"]; o.location += o.rotation_euler.to_matrix() @ Vector((x, -z, y)) if o.parent is None else Vector((x, -z, y))
        if "turn" in m: x, y, z = (math.radians(q) for q in m["turn"]); o.rotation_euler = (o.rotation_euler.to_matrix() @ Euler((x, -z, y)).to_matrix()).to_euler()
    return old


def render(a):
    """Take every picture, or only the ones named in --views."""
    sc = bpy.context.scene
    cams = {o.name: o for o in sorted(bpy.data.objects, key=lambda o: o.name) if o.type == "CAMERA"}
    sc.render.engine = "CYCLES"
    cy = sc.cycles
    cy.transparent_max_bounces = 24                          # clear things behind clear things, or they turn black
    cy.device = "CPU"
    cy.samples = a.samples
    cy.use_adaptive_sampling = True
    cy.adaptive_threshold = .08
    cy.adaptive_min_samples = 6
    cy.use_denoising = True
    cy.denoiser = "OPENIMAGEDENOISE"
    cy.max_bounces = 4
    cy.sample_clamp_indirect = 3
    sc.render.use_persistent_data = True
    sc.render.resolution_percentage = a.res_scale
    want = [v for v in a.views.split(",") if v]
    rd = os.path.join(a.out, "renders")
    os.makedirs(rd, exist_ok=True)
    for k, c in cams.items():
        if want and not any(k.startswith(v) for v in want):
            continue
        old = posed(a, POSES[k]) if k in POSES else []
        sc.camera = c
        sc.render.image_settings.file_format = "JPEG"
        sc.render.image_settings.quality = 92
        sc.render.filepath = os.path.join(rd, k + ".jpg")
        bpy.ops.render.render(write_still=True)
        for o, l, r in old: o.location, o.rotation_euler = l, r
    if not want:
        montage(rd)


def montage(rd):
    from PIL import Image
    fs = sorted(f for f in os.listdir(rd) if f.endswith(".jpg") and not f.startswith("00"))
    W, H, g = 640, 400, 10
    n = 3
    rows = math.ceil(len(fs) / n)
    im = Image.new("RGB", (n * W + (n + 1) * g, rows * H + (rows + 1) * g), (240, 239, 236))
    for i, f in enumerate(fs):
        im.paste(Image.open(os.path.join(rd, f)).convert("RGB").resize((W, H)), (g + i % n * (W + g), g + i // n * (H + g)))
    im.save(os.path.join(rd, "00_all_views.jpg"), quality=90)
