"""Soft foam, painted wood and round shapes for the children's playroom. Every edge is round."""
from hotelkit import *
from food import *
import random

COLORS = dict(coral="#e07a5f", mustard="#e9b44c", sage="#81a684", sky="#6fa3bf", cream="#f4ead7", rose="#d99a9a")
def paint(k): return mat("paint_" + k, COLORS[k], .42, coat=.25)
def foam(k): return mat("foam_" + k, COLORS[k], .72, normal="linen_n.jpg", nstr=.08, sheen=.15)
def wood(): return mat("wood_birch", "#ffffff", .5, tex="wood_spruce.jpg", coat=.15)
def dark(): return mat("ink_brown", "#3d2f28", .7)


def text(s, size, name, root, m, loc, depth=.002, parent=None, turn=(90, 0, 0), align="CENTER"):
    """Plain letters standing in the plane that faces the front."""
    c = bpy.data.curves.new(name, "FONT"); c.body = s; c.size = size; c.align_x = align; c.align_y = "CENTER"; c.extrude = depth / 2; c.resolution_u = 3
    o = bpy.data.objects.new(name, c); bpy.context.collection.objects.link(o); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6); q = Matrix.Identity(4)
    for k, ax in zip(turn, "XYZ"): q = Matrix.Rotation(math.radians(k), 4, ax) @ q
    bm.transform(Matrix.Translation(loc) @ q); return from_bm(name, bm, root, m, parent=parent)


def holed(name, outer, holes, d0, d1, root, m, plane="xz", bevel=.004, loc=(0, 0, 0), parent=None):
    """A flat board of any outline with holes of any outline, with soft edges."""
    from mathutils.geometry import delaunay_2d_cdt
    bm = bmesh.new(); loops = [outer[:] if area(outer) > 0 else outer[::-1]] + [h[::-1] if area(h) > 0 else h[:] for h in holes]; P, E = [], []
    for L in loops: k = len(P); P += [Vector(p) for p in L]; E += [(k + i, k + (i + 1) % len(L)) for i in range(len(L))]
    vs, es, fs, *_ = delaunay_2d_cdt(P, E, [], 0, 1e-7); inside = lambda p, L: sum((a[1] > p[1]) != (b[1] > p[1]) and p[0] < (b[0] - a[0]) * (p[1] - a[1]) / (b[1] - a[1]) + a[0] for a, b in zip(L, L[1:] + L[:1])) % 2
    def keep(f): c = sum((vs[i] for i in f), Vector((0, 0))) / 3; return inside(c, outer) and not any(inside(c, h) for h in holes)
    fs = [f for f in fs if keep(f)]; put = (lambda p, d: (p[0], d, p[1])) if plane == "xz" else (lambda p, d: (p[0], p[1], d)) if plane == "xy" else (lambda p, d: (d, p[0], p[1]))
    A = [bm.verts.new(put(v, d0)) for v in vs]; B = [bm.verts.new(put(v, d1)) for v in vs]; cnt = {}
    for f in fs:
        bm.faces.new([A[i] for i in f]); bm.faces.new([B[i] for i in f][::-1])
        for a, b in zip(f, f[1:] + f[:1]): cnt[a, b] = 1
    side = [(a, b) for a, b in cnt if (b, a) not in cnt]
    for a, b in side: bm.faces.new((A[b], A[a], B[a], B[b]))
    for v in [v for v in bm.verts if not v.link_faces]: bm.verts.remove(v)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bmesh.ops.dissolve_limit(bm, angle_limit=.001, verts=bm.verts, edges=bm.edges)
    if bevel:
        ed = [e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle() > 1.2 and len({round(put_back(v.co, plane), 5) for v in e.verts}) == 1]
        bmesh.ops.bevel(bm, geom=ed, offset=bevel, segments=2, affect="EDGES", profile=.5, clamp_overlap=True)
    return from_bm(name, bm, root, m, loc=loc, parent=parent, smooth=40)


def put_back(c, plane): return c.y if plane == "xz" else c.z if plane == "xy" else c.x
def area(P): return sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(P, P[1:] + P[:1])) / 2
def round_(r, c=(0, 0), n=40): return [(c[0] + r * math.cos(2 * math.pi * i / n), c[1] + r * math.sin(2 * math.pi * i / n)) for i in range(n)]
def rr(w, h, r, c=(0, 0), n=6): return [(c[0] + x, c[1] + y) for x, y in rounded_rect(w, h, r, n)]
def cloud(r, n=5, c=(0, 0), k=.34, m=12): return [(c[0] + (r + r * k * abs(math.sin(n * t / 2))) * math.cos(t), c[1] + (r + r * k * abs(math.sin(n * t / 2))) * math.sin(t)) for t in (2 * math.pi * i / (n * m) for i in range(n * m))]
