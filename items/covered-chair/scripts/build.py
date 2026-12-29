"""Party chair under a gold satin cover that reaches the floor, with a black sash tied in a bow at the back.
The sitter faces the front (-Y). The cover follows the size of `banquet-chair`, which it hides."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("covered-chair")
gold = mat("satin_gold", "#c9a56a", .40, normal="linen_n.jpg", nstr=.20, sheen=.35)
black = mat("satin_black", "#17201c", .36, normal="linen_n.jpg", nstr=.06, sheen=.35, double=True)
SEAT = .500
YB = lambda z: .176 + max(0, z - .43) * .196               # middle line of the chair's back, leaning away
def sq(hw, hd, cy, z, e, n=64):
    """rounded square ring, e = how square"""
    o = []
    for i in range(n):
        t = 2 * math.pi * i / n; c, s = math.cos(t), math.sin(t)
        o.append(Vector((math.copysign(abs(c) ** (2 / e), c) * hw, cy + math.copysign(abs(s) ** (2 / e), s) * hd, z)))
    return o
def solid(rings):
    bm = bmesh.new(); R = [[bm.verts.new(p) for p in r] for r in rings]; n = len(R[0])
    for p, q in zip(R, R[1:]):
        for i in range(n): bm.faces.new((p[i], p[(i + 1) % n], q[(i + 1) % n], q[i]))
    bm.faces.new(R[0][::-1]); bm.faces.new(R[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm
# two simple shapes, seat with its skirt and the back, melted into one cloth
seat = solid([sq(.262, .262, .000, .002, 7), sq(.250, .255, .003, .16, 7), sq(.236, .250, .004, .34, 7), sq(.226, .247, .003, SEAT - .030, 7), sq(.222, .239, -.003, SEAT - .012, 7), sq(.208, .225, -.003, SEAT - .002, 7), sq(.15, .16, -.010, SEAT + .003, 5)])
def back_half(z):                                          # half width of the back at height z: straight, then the round crown
    zc, top = .790, .938
    if z < zc: return .213 + .004 * math.sin((z - .45) * 6)
    k = min((z - zc) / (top - zc), 1); return .213 * (1 - k ** 2.7) ** (1 / 2.1)
zs = [.44, .52, .60, .68, .76] + [.79 + .148 * k for k in (.2, .4, .55, .68, .79, .88, .94, .975, .993)]
def back_ring(z):                                          # behind, the cloth hangs straight down from the widest point instead of following the chair in
    hd = .0400 - .010 * max(0, (z - .79) / .148) ** 3; y0, y1 = YB(z) - hd, max(YB(z) + hd, .2520)
    return sq(back_half(z), (y1 - y0) / 2, (y0 + y1) / 2, z, 3.6 + 2.5 * max(0, .66 - z) / .22)
back = solid([back_ring(z) for z in zs])
def tmp(bm, name):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); return o
A, B = tmp(seat, "a"), tmp(back, "b")
bpy.context.view_layer.objects.active = A; A.select_set(True); B.select_set(True); bpy.ops.object.join()
md = A.modifiers.new("r", "REMESH"); md.mode = "VOXEL"; md.voxel_size = .0078
sm = A.modifiers.new("s", "SMOOTH"); sm.factor = .5; sm.iterations = 10
me = bpy.data.meshes.new_from_object(A.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(A)
bm = bmesh.new(); bm.from_mesh(me); bm.normal_update()
SZ = (.655, .760)                                          # the sash sits between these heights
g = lambda x, c, w: math.exp(-((x - c) / w) ** 2)
new = {}
for v in bm.verts:
    x, y, z = v.co; n = v.normal; h = Vector((n.x, n.y, 0)); d = 0
    side = max(0, 1 - abs(n.z) * 1.4)
    if z < SEAT and side:
        low = min(1, max(0, (SEAT - .03 - z) / .40)) ** 1.25
        t = math.atan2(y, x); cor = max(0, abs(math.sin(2 * t))) ** 3       # 1 on the corners, 0 in the middle of a side
        s_ = (x if abs(y) > abs(x) else y)                                   # distance along a side
        fold = math.cos(s_ * 92 + 1.4 * math.sin(t * 3)) * .0115 * cor + math.cos(s_ * 44 + t * 2) * .0050 * (1 - cor)
        d += low * (fold + .008 * cor)
        d += .0016 * noise.noise(Vector((x * 9, y * 9, z * 3))) * side
        # pull lines running down from the seat's front corners
        d += .0040 * cor * math.sin((z * 40 + abs(s_) * 60)) * g(z, .42, .07) * (1 if y < 0 else .4)
    if z > SEAT - .01:
        k = g(z, SZ[0] - .030, .040) + g(z, SZ[1] + .030, .040)
        d += .0024 * k * math.sin(x * 120 + 2 * noise.noise(Vector((x * 14, 0, z * 9)))) * min(1, abs(n.y) * 1.5)   # gathers above and below the sash
        d += .0016 * noise.noise(Vector((x * 8, y * 8, z * 8)))
        d -= .0030 * (g(z, (SZ[0] + SZ[1]) / 2, .060))                       # the sash squeezes the back in
    new[v] = v.co + (h.normalized() if z < SEAT - .05 and h.length > .2 else n) * d
for v, p in new.items(): v.co = p
z0 = min(v.co.z for v in bm.verts)
for v in bm.verts:
    v.co.z -= z0
    if v.co.z < .010: v.co.z = max(0, v.co.z - .004)
bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.normal.z < -.9 and f.calc_center_median().z < .02], context="FACES")
# the hem: the edge turns in and up
rim = [e for e in bm.edges if e.is_boundary]
for off, up in ((.0035, .0004), (.0010, .0120)):
    ex = bmesh.ops.extrude_edge_only(bm, edges=rim)["geom"]; vs = {v for v in ex if isinstance(v, bmesh.types.BMVert)}
    for v in vs: h = Vector((v.co.x, v.co.y, 0)).normalized(); v.co += Vector((-h.x * off, -h.y * off, up))
    rim = [e for e in ex if isinstance(e, bmesh.types.BMEdge) and all(v in vs for v in e.verts)]
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
gold.use_backface_culling = False
cover = from_bm("chair_cover", bm, root, gold, smooth=80, uv=.10)

# ---- sash: a gathered band round the back, following the cover
from mathutils.bvhtree import BVHTree
tr = BVHTree.FromPolygons([v.co for v in cover.data.vertices], [p.vertices[:] for p in cover.data.polygons])
def hit_from(o, d): return tr.ray_cast(o + d * .7, -d)
def seam(name, rays, r, closed, lift=0):
    p = []
    for o, d in rays:
        h, n, *_ = hit_from(o, d)
        if h: p.append(h + n * lift)
    for _ in range(2): p = [(p[i - 1] + p[i] * 2 + p[(i + 1) % len(p)]) / 4 if closed or 0 < i < len(p) - 1 else p[i] for i in range(len(p))]
    tube(name, p, r, root, gold, 6, closed=closed)
flat = lambda t: Vector((math.cos(t), math.sin(t), 0))
ax = lambda t: Vector((math.cos(t), .196 * math.sin(t), math.sin(t))).normalized()
seam("seam_seat", [(Vector((0, -.02, .4865)), flat(math.radians(150 + 240 * i / 160))) for i in range(161)], .0015, False)   # round the front and the sides
seam("seam_back", [(Vector((0, YB(.70), .70)), ax(math.radians(-42 + 264 * i / 180))) for i in range(181)], .0015, False)     # up one side of the back, over the top, down the other
seam("hem_stitch", [(Vector((0, 0, .020)), flat(2 * math.pi * i / 300)) for i in range(300)], .0008, True)
N, M = 120, 18; zm = (SZ[0] + SZ[1]) / 2; rows = []
for j in range(M + 1):
    u = j / M; row = []
    for i in range(N):
        t = 2 * math.pi * i / N; c, s = math.cos(t), math.sin(t)
        rear = max(0, s) ** 6 * max(0, 1 - abs(c) * 2.2)     # gathered tight at the middle of the rear
        z = zm + (u - .5) * (SZ[1] - SZ[0]) * (1 - .52 * rear) + .004 * math.sin(3 * t + 1)
        o = Vector((0, YB(z), z)); q = Vector((c * .30, s * .09, 0)).normalized()
        hit = tr.ray_cast(o + q * .6, -q)[0] or o + q * .2
        out = Vector((c * .35, math.copysign(max(abs(s), .15), s), 0)).normalized()
        pl = .0022 * math.sin(u * math.pi * 7 + 1.2 * math.sin(t * 2) + .8 * math.sin(t * 5)) * (1 + rear)
        row.append(hit + out * (.0042 + pl + .004 * rear) * 1)
    rows.append(row)
def skin(name, rows, closed, m=black, thick=.0016):
    """a strip of cloth with a little thickness"""
    bm = bmesh.new(); V = [[bm.verts.new(p) for p in r] for r in rows]; n = len(V[0])
    for p, q in zip(V, V[1:]):
        for i in range(n if closed else n - 1): bm.faces.new((p[i], p[(i + 1) % n], q[(i + 1) % n], q[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if thick: bmesh.ops.solidify(bm, geom=list(bm.faces), thickness=thick)
    return from_bm(name, bm, root, m, smooth=70, uv=.2)
skin("sash_band", rows, True)
KY = max(p.y for r in rows for p in r) + .012; K = Vector((0, KY, zm))      # the knot
# loops: each a wide ribbon that leaves the knot, goes round and comes back
for sx, s in ((-1, "left"), (1, "right")):
    T_, S_ = 44, 14; rw = []
    for i in range(T_ + 1):
        t = i / T_; w = math.sin(math.pi * t); along = .150 * w ** .85
        open_ = .034 * math.sin(2 * math.pi * t) * (1 if t < .5 else .55)
        half = .013 + .056 * w ** .8; r = []
        for k in range(S_ + 1):
            v = 2 * k / S_ - 1
            pinch = (1 - w) ** 1.5
            fold = .0045 * math.sin(v * 8 + 1.5 * sx) * (pinch + .35) + .010 * v * v * w
            r.append(K + Vector((sx * (.006 + along * (1 - .10 * v * v)), .010 + open_ + fold, v * half - .030 * (along / .15) ** 2 + .012 * w)))
        rw.append(r)
    skin(f"bow_loop_{s}", rw, False)
    rw = []
    for i in range(25):
        t = i / 24; half = .012 + .040 * t ** .7; r = []
        for k in range(S_ + 1):
            v = 2 * k / S_ - 1
            px = sx * (.004 + .080 * t ** .9) + v * half * (1 - .15 * t)
            z = -.004 - .300 * t - (.022 * v * sx if i == 24 else .022 * v * sx * t)
            fold = .0060 * math.sin(v * 7 + 3 * t + sx) * (.5 + .5 * t)
            p = K + Vector((px, 0, z)); r.append(Vector((p.x, 0, p.z, )) + Vector((0, KY + .003 - .046 * min(1, t * 1.5) - .012 * t + fold, 0)))
        rw.append(r)
    for r in rw:                                            # never inside the cover
        for p in r:
            h = tr.ray_cast(Vector((p.x, .6, p.z)), Vector((0, -1, 0)))[0]
            if h and p.y < h.y + .0060: p.y = h.y + .0060 + .25 * abs(p.y - h.y - .006) * .2
    skin(f"bow_tail_{s}", rw, False)
rg = []
for i in range(9):
    t = i / 8; w = .0160 + .0050 * math.sin(math.pi * t) ** .6; ring = []
    for k in range(32):
        q = 2 * math.pi * k / 32
        ring.append(K + Vector((math.cos(q) * w * (1 + .05 * math.sin(q * 6 + t * 4)), .008 + math.sin(q) * w * .95, (t - .5) * .046)))
    rg.append(ring)
loft("bow_knot", rg, root, black, dome=.003, smooth=70, uv=.2)
finish(a, {
    "02_closeup_bow": dict(direction=(-.35, 1, .25), box=((-.20, .2, .42), (.20, .4, .80)), lens=65),
    "03_front": dict(direction=(.6, -1, .4), box=((-.27, -.27, 0), (.27, .3, .95)), lens=55),
}, hero=(-.7, 1, .4))
