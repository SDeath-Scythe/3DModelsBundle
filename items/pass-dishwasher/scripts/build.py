"""Hotel dishwasher with a hood that lifts: the rack of plates slides through from one side to the other. The hood moves. The back is on y = 0, the front faces -Y."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
import food as F, random
a = args(); root = start("pass-dishwasher")
steel = mat("steel_brushed", "#c3c6c8", .32, metal=1); dark = mat("metal_dark", "#3a3b3d", .4, metal=.9); black = mat("plastic_black", "#1f1f21", .5); china = mat("ceramic_white", "#f6f5f1", .1, coat=.5); blue = mat("rack_blue", "#3f7aa8", .5); disp = mat("display_lit", "#0f1d2b", .2, emit="#5fc4e8", estr=.6); green = mat("light_on", "#7fd08c", .3, emit="#6fe08a", estr=2)
W, D, H = .700, .760, .860
for i, (x, y) in enumerate(((-1, -D + .08), (1, -D + .08), (-1, -.08), (1, -.08))): lathe(f"leg_{i + 1}", [(0, 0), (.022, 0), (.022, .008), (.017, .014), (.017, .132), (0, .132)], root, steel, 24, loc=(x * (W / 2 - .06), y, 0), smooth=35)
box("body", (W, D - .010, H - .130), (0, -(D - .010) / 2, (H + .130) / 2), root, steel, bevel=.004, seg=3); box("rim", (W + .012, D + .006, .024), (0, -D / 2, H + .002), root, steel, bevel=.005, seg=3)
box("front", (W - .060, .014, .420), (0, -D + .004, .400), root, steel, bevel=.004, seg=3); box("controls", (W - .060, .016, .130), (0, -D + .003, .715), root, dark, bevel=.004, seg=3)
prism("display", rounded_rect(.130, .046, .005, 5, (-.190, .718)), -D - .0066, -D - .004, root, disp, bevel=.0005)
for i in range(3): lathe(f"button_{i + 1}", [(0, 0), (.017, 0), (.016, -.007), (0, -.008)], root, green if i == 0 else steel, 28, loc=(.020 + .070 * i, -D - .0048, .718), axis="y", smooth=35)
box("back_column", (W - .020, .080, .760), (0, -.040, 1.240), root, steel, bevel=.004)
bm = bmesh.new()                                            # runners for the rack
for s in (-1, 1): bm_box(bm, (W - .060, .020, .020), (0, -.390 + s * .235, H + .024), bevel=.003)
from_bm("runners", bm, root, steel)
h = empty("hood", root, (0, 0, 0)); HD, HH = .640, .430; y0, y1, z0 = -.735, -.090, H + .018
bm = bmesh.new()                                            # an open box that comes down over the rack
P = lambda g: [(-W / 2 + .012 + g, y0 + g), (W / 2 - .012 - g, y0 + g), (W / 2 - .012 - g, y1 - g), (-W / 2 + .012 + g, y1 - g)]
A = [[bm.verts.new((*p, z)) for p in P(g)] for g, z in ((0, z0), (0, z0 + HH), (.003, z0 + HH - .003), (.003, z0))]
for q, w_ in ((0, 1), (2, 3), (3, 0)):
    for j in range(4): bm.faces.new((A[q][j], A[q][(j + 1) % 4], A[w_][(j + 1) % 4], A[w_][j]))
bm.faces.new(A[1]); bm.faces.new(A[2][::-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
bmesh.ops.bevel(bm, geom=[e for e in bm.edges if e.calc_face_angle(0) > .7 and min(v.co.z for v in e.verts) > z0 - 1e-4 and max(v.co.z for v in e.verts) > z0 + .01], offset=.0014, segments=1, affect="EDGES", clamp_overlap=True)
from_bm("hood_shell", bm, root, steel, smooth=25, parent=h)
tube("hood_handle", smooth_path([(-W / 2 - .008, -.200, z0 + .060), (-W / 2 - .020, -.600, z0 + .060), (-W / 2 + .010, -.785, z0 + .060), (0, -.800, z0 + .060), (W / 2 - .010, -.785, z0 + .060), (W / 2 + .020, -.600, z0 + .060), (W / 2 + .008, -.200, z0 + .060)], 8), .0125, root, black, 14, parent=h)
for s in (-1, 1): box(f"hood_lug_{'lr'[s > 0]}", (.030, .050, .040), (s * (W / 2 + .001), -.215, z0 + .060), root, dark, bevel=.004, parent=h)
bm = bmesh.new(); zr = H + .036                              # the rack
for s in (-1, 1): bm_box(bm, (.500, .012, .100), (0, -.390 + s * .244, zr + .050), bevel=.003); bm_box(bm, (.012, .476, .100), (s * .244, -.390, zr + .050), bevel=.003)
for i in range(9):
    bm_box(bm, (.490, .006, .006), (0, -.590 + .050 * i, zr + .010)); bm_box(bm, (.006, .490, .006), (-.200 + .050 * i, -.390, zr + .010))
    for j in range(8): bm_cyl(bm, .0028, zr + .012, zr + .070, 6, (-.200 + .050 * i, -.565 + .050 * j, 0))
from_bm("rack", bm, root, blue)
for i in range(7):
    o = lathe(f"plate_{i + 1}", [(0, .0030), (.078, .0030), (.080, 0), (.086, 0), (.092, .008), (.119, .018), (.120, .0195), (.118, .0205), (.090, .0110), (.080, .0055), (0, .0055)], root, china, 48, loc=(-.166 + .050 * i, -.390, zr + .140), smooth=50); o.rotation_euler = (0, math.radians(78), 0)
finish(a, {"02_controls": dict(direction=(-.3, -1, .1), box=((-.35, -.80, .58), (.35, -.76, .92)), lens=60)}, hero=(-.6, -1, .4))
