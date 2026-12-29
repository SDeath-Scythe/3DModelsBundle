"""Street lamp: a tapered post with two flat light heads, one each side."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("street-lamp")
paint = mat("metal_charcoal", "#33373a", .45, metal=.6, coat=.2)
steel = mat("metal_silver", "#b9bcbd", .3, metal=1)
glow = mat("light_warm", "#fff1d6", .5, emit="#ffe3b0", estr=5)
stone = mat("concrete_light", "#b3aea5", .9)
box("footing", (.46, .46, .060), (0, 0, .030), root, stone, bevel=.012, seg=3)
box("base_plate", (.30, .30, .016), (0, 0, .068), root, paint, bevel=.004)
for i, (x, y) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
    cyl(f"anchor_bolt_{i+1}", .009, .036, (x * .115, y * .115, .076), root, steel, 16, bev=.002); cyl(f"anchor_nut_{i+1}", .017, .014, (x * .115, y * .115, .079), root, steel, 6, bev=.0015); cyl(f"anchor_washer_{i+1}", .022, .0032, (x * .115, y * .115, .0759), root, steel, 28, bev=.0008)
lathe("post", [(0, .076), (.088, .076), (.092, .080), (.092, 1.02), (.089, 1.045), (.076, 1.075), (.072, 1.10), (.064, 2.4), (.054, 3.9), (.047, 4.955), (.047, 5.02), (0, 5.02)], root, paint, 48, smooth=30)
lathe("post_collar", [(.0905, .076), (.108, .076), (.108, .094), (.100, .104), (.0905, .106)], root, paint, 48)
bm = bmesh.new(); A = []                                    # the service door is bent around the post
for r, d in ((.0900, 0), (.0935, 0), (.0945, .0015)):
    A.append([bm.verts.new((r * math.sin(x / .0935), -r * math.cos(x / .0935), z)) for x, z in rounded_rect(.098 - d * 2, .330 - d * 2, .012, 5, (0, .600))])
n = len(A[0])
for p, q in zip(A, A[1:]):
    for j in range(n): bm.faces.new((p[j], p[(j + 1) % n], q[(j + 1) % n], q[j]))
for r, rev in ((A[0], True), (A[2], False)):                 # strips across, so the bend stays round
    o = sorted(r, key=lambda v: (round(v.co.x, 5), v.co.z)); cols = {}
    for v in o: cols.setdefault(round(v.co.x, 5), []).append(v)
    c = [cols[k_] for k_ in sorted(cols)]
    for u, w in zip(c, c[1:]):
        loop = [u[0], w[0], w[-1], u[-1]] if len(u) > 1 and len(w) > 1 else None
        if loop: bm.faces.new(loop)
bmesh.ops.recalc_face_normals(bm, faces=bm.faces); from_bm("service_door", bm, root, paint, smooth=30)
bm = bmesh.new(); bm_cyl(bm, .006, -.0975, -.090, 6, c=(0, 0, .735), axis="y"); from_bm("service_door_lock", bm, root, steel)
lathe("post_cap", [(0, 4.98), (.058, 4.98), (.060, 4.985), (.060, 5.095), (.056, 5.105), (.030, 5.114), (0, 5.116)], root, paint, 40, smooth=30)
for s, n in ((1, "left"), (-1, "right")):
    H = empty(f"lamp_{n}", root, (s * .045, 0, 5.045)); H.rotation_euler = (0, math.radians(-4) * s, 0)
    loft(f"arm_{n}", [[Vector((s * x, y, z)) for y, z in rounded_rect(w, h, r, 5)] for x, w, h, r in ((0, .070, .060, .014), (.26, .070, .050, .014), (.34, .085, .044, .012))], root, paint, parent=H, smooth=40)
    def outline(k, z, d=0): return [Vector((s * (.56 + x), y, z)) for x, y in rounded_rect(.56 + d, .235 + d, .055 + d / 2, 8)]
    loft(f"head_{n}", [outline(0, -.030, -.010), outline(0, -.026, 0), outline(0, .012, 0), outline(0, .026, -.016), outline(0, .032, -.050)], root, paint, parent=H, smooth=40)
    bm = bmesh.new()
    for i in range(7): bm_box(bm, (.34, .006, .020), (s * .56, -.075 + i * .025, .040), bevel=.002, seg=1)
    from_bm(f"cooling_fins_{n}", bm, root, paint, parent=H)
    loft(f"light_{n}", [[Vector((s * (.585 + x), y, z)) for x, y in rounded_rect(w, d, .030, 6)] for z, w, d in ((-.0385, .420, .150), (-.0365, .426, .156), (-.029, .426, .156))], root, glow, parent=H, smooth=30)
    bm = bmesh.new()
    for x in (.350, .810): 
        for y in (-.082, .082): bm_cyl(bm, .005, -.0335, -.029, 12, c=(s * x, y, 0))
    from_bm(f"head_screws_{n}", bm, root, steel, parent=H)
finish(a, {
    "02_closeup_head": dict(direction=(.8, -1, -.35), box=((-.05, -.15, 4.90), (.95, .15, 5.15)), lens=60),
    "03_base": dict(direction=(.7, -1, .45), box=((-.25, -.25, 0), (.25, .25, .85)), lens=60),
}, hero=(.6, -1, .12))
