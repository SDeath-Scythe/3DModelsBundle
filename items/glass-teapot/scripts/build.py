"""A clear round teapot with amber tea and mint leaves, a glass lid with a steel rim and a glass handle."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from dishes import *

a = args()
root = start("glass-teapot")
gl = sheer(.08); O = [p[:2] for p in smooth_path([(.0400, .0010, 0), (.0520, .0120, 0), (.0600, .0330, 0), (.0585, .0560, 0), (.0490, .0760, 0), (.0405, .0850, 0), (.0395, .0920, 0)], 6)]; t_ = .0020
def rim(z): 
    for (r1, z1), (r2, z2) in zip(O, O[1:]):
        if z1 <= z <= z2: return r1 + (r2 - r1) * (z - z1) / (z2 - z1)
    return .04
lathe("pot", [(0, .0012), (.0370, .0012), (.0385, 0)] + O + [(.0385, .0928)] + [(r - t_, z) for r, z in O[::-1] if z > .0045] + [(.0420, .0036), (0, .0036)], root, gl, 96); paint_rim(bpy.data.objects["pot"], mat("glass_edge", "#8ea09e", .05, alpha=.34), lambda x, y, z: z > .0898); gt = mat("glass_tube", "#a9b9b7", .03, alpha=.16)
zt = .064; T = [(r - t_ - .0005, z) for r, z in O if .0045 < z < zt]; lathe("tea", [(0, .0044), (.0400, .0044)] + T + [(rim(zt) - t_ - .0004, zt + .0008), (rim(zt) - t_ - .0016, zt), (0, zt)], root, mat("tea_amber", "#d08a00", .12, alpha=.54), 72)
pts = smooth_path([(-.0530, 0, .0375), (-.0605, 0, .0405), (-.0680, 0, .0455), (-.0735, 0, .0530), (-.0775, 0, .0620), (-.0812, 0, .0705), (-.0860, 0, .0785), (-.0920, 0, .0840), (-.0980, 0, .0865)], 6); solid_ = lambda e: lathe("pot_solid", [(0, .0001)] + [(r + e, z) for r, z in O] + [(0, .0920)], root, gl, 96)
for nm, q, m in (("spout", .0115, gt), ("spout_tea", .0098, mat("tea_amber", "#d08a00"))):
    ob = cut(sweep(nm, pts, lambda t: [(x * (1 - .48 * t), y * (1 - .48 * t)) for x, y in circle(q, 24)], root, m, up=(0, 1, 0), smooth=80), solid_(.0002 if nm != "spout" else 0)); bm = bmesh.new(); bm.from_mesh(ob.data)
    if nm == "spout": bmesh.ops.delete(bm, geom=[f for f in bm.faces if f.calc_center_median().x < -.0976 or (abs(math.hypot(*f.calc_center_median()[:2]) - rim(f.calc_center_median().z)) < .0008 and f.normal.x > .5)], context="FACES")
    else: g_ = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, zt), plane_no=(0, 0, 1), clear_outer=True); bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if len(e.link_faces) == 1])
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS"); bm.to_mesh(ob.data); bm.free(); ob.data.shade_smooth(); ob.data.set_sharp_from_angle(angle=1.0)
tube("handle", smooth_path([(.0470, 0, .0780), (.0620, 0, .0860), (.0820, 0, .0790), (.0900, 0, .0590), (.0850, 0, .0380), (.0700, 0, .0270), (.0560, 0, .0240)], 8), .0044, root, gt, 16)
L = empty("lid", root, (0, 0, .0920)); st = steel()
lathe("lid_rim", [(.0345, -.0060), (.0362, -.0060), (.0362, .0016), (.0402, .0016), (.0408, .0026), (.0402, .0040), (.0350, .0044), (.0345, .0040), (.0345, -.0060)], root, st, 72, parent=L)
lathe("lid_glass", [(0, .0110), (.0150, .0098), (.0260, .0068), (.0347, .0030), (.0347, .0010), (.0255, .0050), (.0145, .0080), (0, .0092)], root, gl, 64, parent=L); lathe("knob", [(0, .0100), (.0060, .0100), (.0048, .0130), (.0052, .0165), (.0100, .0200), (.0112, .0240), (.0095, .0275), (0, .0288)], root, st, 32, parent=L)
rnd = random.Random(5); bm = bmesh.new(); b2 = bmesh.new()
for k in range(4):
    a_ = k * 1.57 + .5; p0 = Vector((.014 * math.cos(a_ + 2), .014 * math.sin(a_ + 2), .010)); p1 = Vector((.022 * math.cos(a_), .022 * math.sin(a_), .060)); P = smooth_path([p0, (p0 + p1) / 2 + Vector((.010 * math.cos(a_ + 1), .010 * math.sin(a_ + 1), 0)), p1], 5); bm_tube(b2, P, .0011, 6)
    for j, p in enumerate(P[2:]):
        for s in (0, math.pi): e = rnd.uniform(0, 6.28) + s; L_ = rnd.uniform(.014, .020); q = Vector(p); o_ = Vector((math.cos(e), math.sin(e), .25)); bm_leaf(bm, q, o_ if math.hypot(q.x + o_.x * L_, q.y + o_.y * L_) < rim(min(max(q.z, .012), .06)) - .006 else -q + Vector((0, 0, .01)), L_, [(0, 0), (.15, .20), (.45, .30), (.80, .17), (1, 0)], .12, .15, rnd.uniform(-.5, .5))
one_uv(bm, "mint_leaves", root, herb("#4f9a2c"), .05, smooth=40); from_bm("mint_stems", b2, root, herb("#4f9a2c"), smooth=60)
finish(a, {"02_closeup_mint": dict(direction=(-.2, -1, .2), box=((-.05, -.05, .005), (.05, .05, .066)), lens=75),
           "03_closeup_spout": dict(direction=(-.8, -1, .5), box=((-.10, -.03, .03), (-.02, .03, .10)), lens=70), "03_lid_up": dict(direction=(-.5, -1, .4), box=((-.10, -.06, 0), (.10, .06, .190)), lens=60, pose=(0,))}, hero=(-.5, -1, .42))
