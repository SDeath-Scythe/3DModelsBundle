"""A tall glass of orange juice with a slice of orange on the rim and a paper straw."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from dishes import *

a = args()
root = start("orange-juice")
H = .148; glass(root, "glass", .0270, .0340, H); juice(root, "juice", .0270, .0340, H, .124, mat("juice_orange", "#fb9a0c", .45)); field("foam", .0300, lambda x, y: .1244 + .0006 * noise.noise(Vector((x, y, 0)) * 300), root, mat("juice_foam", "#f9c05c", .6), 10, 48)
E = empty("straw_lift", root); A, B = Vector((-.0165, .006, .0140)), Vector((.0250, -.004, .2000)); straw(root, mat("paper_straw", "#f6f1e6", .7), A, B, .0034, E); D = (B - A).normalized(); u = D.cross(Vector((0, 1, 0))).normalized(); v = D.cross(u); L = (B - A).length; sp = bmesh.new(); W = .0068
for s in range(int(L / .0165)):
    s0 = .004 + s * .0165; G = [[sp.verts.new(A + D * (s0 + .0165 * k / 20 + w * W) + (u * math.cos(2 * math.pi * k / 20) + v * math.sin(2 * math.pi * k / 20)) * .00365) for w in (0, 1)] for k in range(21)]
    for p, q in zip(G, G[1:]): sp.faces.new((p[0], q[0], q[1], p[1]))
ob = from_bm("stripe", sp, root, mat("stripe_teal", "#2f7d76", .7, double=True), smooth=60, parent=E, uv=.05)
for w in [w for w in ob.data.vertices if (Vector(w.co) - A).dot(D) > L - .0002]: w.co -= D * ((Vector(w.co) - A).dot(D) - L + .0002)
M = Matrix.Translation((-.0325, 0, H + .0125)) @ Matrix.Rotation(math.radians(8), 4, "Y"); r = .0290; pe = mat("orange_peel", "#ef8a12", .5); pi_ = mat("orange_pith", "#fbe7bd", .7); fl = mat("orange_flesh", "#f7a021", .25, coat=.4); T_ = .0052
def put(o): o.data.transform(M @ Matrix.Rotation(math.pi / 2, 4, "X")); return o
put(lathe("slice_peel", [(r - .0012, -T_ / 2), (r - .0003, -T_ / 2), (r, -T_ / 2 + .0006), (r, T_ / 2 - .0006), (r - .0003, T_ / 2), (r - .0012, T_ / 2), (r - .0012, -T_ / 2)], root, pe, 72)); put(lathe("slice_pith", [(0, -T_ / 2 + .0003), (r - .0011, -T_ / 2 + .0003), (r - .0011, T_ / 2 - .0003), (0, T_ / 2 - .0003)], root, pi_, 72)); bm = bmesh.new()
for k in range(10):
    t0, t1 = [2 * math.pi * (k + e) / 10 for e in (.05, .95)]; r1 = r - .0032; O = [(.0030 * math.cos((t0 + t1) / 2), .0030 * math.sin((t0 + t1) / 2))] + [(r1 * math.cos(t0 + (t1 - t0) * j / 8) * (1 - .07 * (j in (0, 8))), r1 * math.sin(t0 + (t1 - t0) * j / 8) * (1 - .07 * (j in (0, 8)))) for j in range(9)]
    b = bmesh.new(); bm_prism(b, O, -T_ / 2 - .0003, T_ / 2 + .0003, plane="xy"); bm_join(bm, b)
put(from_bm("slice_flesh", bm, root, fl, smooth=30, uv=.05))
for nm, w_ in (("slice_peel", .0042), ("slice_pith", .0036), ("slice_flesh", .0042)): cut(bpy.data.objects[nm], box("slot", (w_, .020, .040), (-.0326, 0, H + .0003 - .020), root, pi_, bevel=0))                 # the cut that sits on the rim
finish(a, {"02_closeup_slice": dict(direction=(-.5, -1, .35), box=((-.066, -.03, .115), (.0, .03, .192)), lens=75),
           "03_closeup_juice": dict(direction=(.3, -1, .5), box=((-.035, -.035, .10), (.035, .035, .155)), lens=70)}, hero=(-.45, -1, .35))
