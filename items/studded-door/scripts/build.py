"""Double cedar door with brass studs in stars, ring knockers and long hinges. Both leaves open."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from moorish import *
a = args()
root = start("studded-door")
W, H, F = 1.30, 2.60, .070; w = cedar(); dark = mat("wood_walnut", "#ffffff", .5, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.4); br = mat("brass", "#b98a3e", .28, metal=1); FD = .14
for n, c, s in (("jamb_left", (-(W - F) / 2, 0, H / 2), (F, FD, H)), ("jamb_right", ((W - F) / 2, 0, H / 2), (F, FD, H)), ("head", (0, 0, H - F / 2), (W - 2 * F, FD, F))): box("frame_" + n, s, c, root, dark, bevel=.005, uv=.8)
box("threshold", (W - 2 * F, FD, .012), (0, 0, .006), root, mat("marble_cream", "#ffffff", .28, tex="marble_cream.jpg", coat=.3), bevel=.003)
LW, LH, LT = (W - 2 * F) / 2 - .003, H - F - .020, .050; Y = FD / 2
def studs(name, pts, y, r, pv, s=1):
    bm = bmesh.new()
    for x, z in pts: bm_lathe(bm, [(r, 0), (r * .92, r * .35), (r * .60, r * .62), (0, r * .74)], 10, c=(0, 0, 0)); [setattr(v, "co", Vector((x + v.co.x, y - s * v.co.z, z + v.co.y))) for v in bm.verts if not v.tag]; [setattr(v, "tag", True) for v in bm.verts]
    return from_bm(name, bm, root, br, parent=pv, smooth=60)
for sd, n in ((-1, "left"), (1, "right")):
    pv = empty("leaf_" + n, root, (sd * (W / 2 - F), Y, 0)); X = lambda u: -sd * u                  # u = away from the hinge
    k = 4; pw = (LW - .002) / k
    for i in range(k): box(f"plank_{n}_{i+1}", (pw - .002, LT, LH), (X(.002 + pw * (i + .5)), -LT / 2, .016 + LH / 2), root, w, bevel=.004, uv=.8, parent=pv, grain="z")
    for j, z in enumerate((.17, .92, 1.67, 2.40)):
        for s_, yy in (("front", -LT - .006), ("back", .004)): box(f"rail_{n}_{j+1}_{s_}", (LW - .012, .016, .11), (X(LW / 2 + .001), yy, z), root, dark, bevel=.004, uv=.8, parent=pv, grain="x")
        studs(f"rail_studs_{n}_{j+1}", [(X(.040 + (LW - .080) * i / 6), z + e) for i in range(7) for e in (-.030, .030)], -LT - .014, .0105, pv)
    pts = []
    for cz in (.545, 1.295, 2.035):                                                               # a star of studs in every field
        c = X(LW / 2 + .001)
        for i in range(16):
            b = math.pi * i / 8; q = .205 if i % 2 == 0 else .128; pts.append((c + q * math.cos(b), cz + q * math.sin(b)))
        out_ = pts[-16:]; pts += [((p[0] + q_[0]) / 2, (p[1] + q_[1]) / 2) for p, q_ in zip(out_, out_[1:] + out_[:1])]   # one more halfway on every edge
        pts += [(c + .066 * math.cos(math.pi * i / 4), cz + .066 * math.sin(math.pi * i / 4)) for i in range(8)]
    studs(f"star_studs_{n}", pts, -LT, .0115, pv); studs(f"star_middle_{n}", [(X(LW / 2 + .001), z) for z in (.545, 1.295, 2.035)], -LT, .026, pv)
    for j, z in enumerate((.35, 2.24)):                                                           # hinges: a strap with a leaf-shaped end
        P = [(0, -.022), (.30, -.016), (.33, -.030), (.375, 0), (.33, .030), (.30, .016), (0, .022)]
        prism(f"hinge_{n}_{j+1}", [(X(.012 + u), z + v) for u, v in P][::(1 if sd < 0 else -1)], .006, .001, root, br, bevel=.0008, parent=pv)
        cyl(f"hinge_pin_{n}_{j+1}", .010, .090, (0, .006, z - .045), root, br, 16, bev=.002, parent=pv)
    x = X(LW - .075); zk = 1.295 + .0                                                             # ring knocker
    lathe(f"knocker_plate_{n}", [(0, 0), (.040, 0), (.043, .003), (.040, .007), (.026, .010), (.018, .018), (0, .021)], root, br, 32, loc=(x, -LT - .0005, 1.53), smooth=50, parent=pv).rotation_euler = (math.radians(90), 0, 0)
    ring = [Vector((x + .046 * math.sin(2 * math.pi * i / 32), -LT - .020 - .004 * (1 - math.cos(2 * math.pi * i / 32)), 1.478 + .046 * math.cos(2 * math.pi * i / 32))) for i in range(32)]
    tube(f"knocker_ring_{n}", ring, .0062, root, br, 10, closed=True, parent=pv)
    lathe(f"pull_{n}", [(0, 0), (.026, 0), (.024, .006), (.010, .012), (.010, .030), (.022, .040), (.024, .050), (.014, .060), (0, .062)], root, br, 28, loc=(X(LW - .06), .001, 1.08), smooth=50, parent=pv).rotation_euler = (math.radians(-90), 0, 0)
box("closing_strip", (.0358, .014, LH), (-LW + .0121, -LT - .006, .016 + LH / 2), root, dark, bevel=.004, uv=.8, parent=bpy.data.objects["leaf_right"], grain="z")
finish(a, {"02_studs": dict(direction=(-.4, -1, .1), box=((-.6, -.1, 1.0), (.1, 0, 1.6)), lens=70), "03_back": dict(direction=(.5, 1, .1), box=((-.65, -.1, .4), (.65, .1, 2.2)), lens=60)}, hero=(-.5, -1, .12))
