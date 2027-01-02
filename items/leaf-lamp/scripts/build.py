"""A large hanging lamp in the shape of a leaf or a drop, 1.3 m long, hung nearly level. The fabric below glows yellow, and a white rim runs round it."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("leaf-lamp")
import bisect
L, W, C, n = 1.30, .68, -.84, 72; glowing = mat("fabric_glow", "#ffffff", .85, tex="leaf_glow.jpg", emit="#ffffff", estr=.75); nt = glowing.node_tree; b = nt.nodes["Principled BSDF"]
nt.links.new(b.inputs["Base Color"].links[0].from_socket, b.inputs["Emission Color"])       # lighter in the middle, amber towards the rim
cream = canvas("#f4f0e6")
def drop(t):                                                                             # the outline: a round end to the right and a point to the left
    x = -math.cos(t); y = math.sin(t) * (math.sin(t / 2)) ** 1.35; return Vector((x * L / 2, y * W / 2 * 1.18, 0))
def lift(p): u = p.x / (L / 2); return C + .070 * u * u - .050 * u + .035 * math.sin(2.2 * u) * 1 - .10 * (p.y / W) ** 2
T = [2 * math.pi * i / n for i in range(n)]; c = Vector((.14, 0, 0)); O = [drop(t) for t in T]
def sheet(name, sign, h, m, d):
    bm = bmesh.new(); R = []
    for f in (.995, .9, .75, .58, .4, .22):
        row = []
        for p in O: q = c + (p - c) * f; z = lift(q) + sign * (d + h * (1 - f ** 2)); row.append(bm.verts.new((q.x, q.y, z)))
        R.append(row)
    for p, q in zip(R, R[1:]):
        for i in range(n): bm.faces.new((p[i], p[(i + 1) % n], q[(i + 1) % n], q[i]))
    m_ = bm.verts.new((c.x, c.y, lift(c) + sign * (d + h)))
    for i in range(n): bm.faces.new((R[-1][i], R[-1][(i + 1) % n], m_))
    bm.normal_update()
    if sum(f.normal.z for f in bm.faces) * sign < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    return from_bm(name, bm, root, m, smooth=80, uv=1.1)
ob = sheet("fabric_below", -1, .045, glowing, .0015); u = ob.data.uv_layers[0].data
for l in ob.data.loops: q = ob.data.vertices[l.vertex_index].co; u[l.index].uv = (q.x / L + .5, q.y / W + .5)
sheet("cloth_above", 1, .025, cream, .0015)
bm = bmesh.new()                                                                        # thin ribs in the fabric, like the veins of a leaf
def under(x, y): p = Vector((x, y, 0)); return Vector((x, y, lift(p) - .0015 - .045 * (1 - radius(p) ** 2) - .0006))
O2 = [drop(2 * math.pi * i / 1440) - c for i in range(1440)]; A2 = sorted((math.atan2(o.y, o.x), o.length) for o in O2)
def radius(p):                                                                          # how far out a point lies: 0 in the middle, 1 on the rim
    d = p - c; i = bisect.bisect(A2, (math.atan2(d.y, d.x), 0)) % len(A2); return min(1, d.length / A2[i][1])
bm_tube(bm, [under(-.60 + 1.22 * i / 30, 0) for i in range(31)], .0019, 8)
for x in (-.34, -.20, -.06, .08, .22, .36):
    for s in (-1, 1):
        q = []
        for i in range(151):                                                             # each side rib ends the same way in from the rim
            f = i / 150; p = (x + .16 * f - .03 * f * f, s * .36 * f)
            if i and radius(Vector((*p, 0))) > .93: break
            q.append(under(p[0], p[1] if i else s * .001))
        bm_tube(bm, [q[round(i * (len(q) - 1) / 12)] for i in range(13)], .0013, 6)
from_bm("ribs", bm, root, mat("rib_amber", "#d9a03c", .8, emit="#d98a24", estr=.35), smooth=60)
tube("rim", [Vector((p.x, p.y, lift(p))) for p in O], .0075, root, cream, 10, closed=True)
k = black(); E = [(-.28, 0), (.42, .0)]
lathe("ceiling_cup", [(0, -.030), (.044, -.030), (.058, -.024), (.062, -.012), (.062, 0), (0, 0)], root, k, 40)
for i, (x, y) in enumerate(E):
    f = 1 - ((x - c.x) / (((-L / 2) if x < c.x else L / 2) - c.x)) ** 2; z = lift(Vector((x, y, 0))) + .0015 + .025 * f
    tube(f"cord_{i+1}", [Vector((x * .06, 0, -.028)), Vector((x, y, z + .006))], .0022, root, k, 8); lathe(f"cord_foot_{i+1}", [(0, z - .003), (.016, z - .003), (.016, z + .004), (.005, z + .010), (0, z + .010)], root, k, 20, (x, y, 0))
finish(a, {"02_closeup_fabric": dict(direction=(-.3, -1, -.9), box=((-.1, -.35, -.95), (.65, .35, -.75)), lens=60),
           "03_from_above": dict(direction=(-.5, -1, .8), box=((-.65, -.35, -.95), (.65, .35, -.6)), lens=55)}, hero=(-.35, -1, -.95), lift=3)
