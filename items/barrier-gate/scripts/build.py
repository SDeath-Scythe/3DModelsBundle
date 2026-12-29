"""Car park barrier: a drive cabinet with a striped arm that turns up, and a post that the arm rests on. Cars drive through along Y."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
from lettering import letters
a = args()
root = start("barrier-gate")
body = mat("metal_orange", "#d9731a", .42, metal=.1, coat=.4)
dark = mat("metal_charcoal", "#303437", .5, metal=.5)
white = mat("paint_white", "#f0efea", .4, coat=.3)
red = mat("paint_red", "#b3231d", .4, coat=.3)
rubber = mat("rubber_black", "#1d1e20", .8)
steel = mat("metal_silver", "#b9bcbd", .3, metal=1)
stone = mat("concrete_light", "#b3aea5", .9)
lit = mat("light_red", "#c21a16", .25, emit="#ff2a1a", estr=1.2)
X = 1.75                                                    # the cabinet stands at +X, the arm reaches to -X
box("footing", (.52, .46, .050), (X, 0, .025), root, stone, bevel=.010, seg=3)
box("cabinet_plinth", (.350, .290, .060), (X, 0, .080), root, dark, bevel=.004)
loft("cabinet", [[Vector((X + x, y, z)) for x, y in rounded_rect(w, d, r, 6)] for z, w, d, r in ((.110, .356, .296, .024), (.114, .360, .300, .026), (.985, .360, .300, .026), (1.000, .352, .292, .026))], root, body, smooth=40)
loft("cabinet_lid", [[Vector((X + x, y, z)) for x, y in rounded_rect(w, d, r, 6)] for z, w, d, r in ((1.000, .372, .312, .030), (1.004, .380, .320, .034), (1.030, .380, .320, .034), (1.046, .364, .304, .034), (1.054, .320, .260, .030))], root, dark, smooth=40)
loft("cabinet_door", [[Vector((X + x, y, z)) for x, z in rounded_rect(w, h, .012, 5, (0, .500))] for y, w, h in ((.146, .300, .700), (.1535, .300, .700), (.1555, .296, .696))], root, body, smooth=30)
bm = bmesh.new(); bm_cyl(bm, .013, .154, .1595, 24, c=(-.115 + X, 0, .56), axis="y"); from_bm("door_lock", bm, root, steel)
bm = bmesh.new()
for i in range(6): bm_box(bm, (.150, .006, .008), (X, .1555, .235 + i * .020), bevel=.002, seg=1)
from_bm("door_vents", bm, root, dark)
box("name_plate", (.180, .004, .060), (X, -.1515, .340), root, dark, bevel=.0015)
letters("name_plate_text", "PARKING", .034, root, white, (X, -.1537, .340), res=5)
# the arm turns on a shaft that comes out of the front of the cabinet
Z = .880
cyl("shaft_ring", .070, .016, (X, -.166, Z), root, dark, 40, bev=.004, axis="y")
P = empty("arm", root, (X, -.205, Z))
cyl("shaft", .030, .080, (0, -.016, 0), root, steel, 32, bev=.003, axis="y", parent=P)
box("arm_clamp", (.260, .050, .150), (-.060, 0, 0), root, dark, bevel=.012, seg=3, parent=P)
bm = bmesh.new()
for x in (-.155, -.060, .035):
    for z in (-.050, .050): bm_cyl(bm, .009, -.0325, -.024, 6, c=(x, 0, z), axis="y")
from_bm("clamp_bolts", bm, root, steel, parent=P)
box("counterweight", (.150, .060, .120), (.140, 0, 0), root, dark, bevel=.010, seg=3, parent=P)
L0, L1, N = -.185, -3.43, 11; W = (L1 - L0) / N
bm = bmesh.new(); h = lambda x: .098 - .026 * (x - L0) / (L1 - L0)
R_ = [[bm.verts.new((L0 + i * W, y, z)) for y, z in rounded_rect(.042, h(L0 + i * W), .016, 6)] for i in range(N + 1)]
for i in range(N):                                          # one tube, painted in stripes
    n = len(R_[0])
    for q in range(n): bm.faces.new((R_[i][q], R_[i][(q + 1) % n], R_[i + 1][(q + 1) % n], R_[i + 1][q])).material_index = i % 2
bm.faces.new(R_[0]); bm.faces.new(R_[-1][::-1]).material_index = 0; bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
from_bm("arm_tube", bm, root, (white, red), parent=P)
box("arm_core", (.050, .034, .080), (L0 - .005, 0, 0), root, dark, bevel=.003, parent=P)
loft("arm_end_cap", [[Vector((x, y, z)) for y, z in rounded_rect(w, h, r, 6)] for x, w, h, r in ((L1 + .012, .047, .078, .018), (L1 - .010, .047, .078, .018), (L1 - .018, .038, .068, .016))], root, rubber, parent=P, smooth=40)
bm = bmesh.new(); hh = lambda x: (.098 - .026 * (x - L0) / (L1 - L0)) / 2
xs = [L0 - .005, L1 + .012]; V = [[bm.verts.new((x, y, -hh(x) + z)) for y, z in ((-.012, .003), (-.014, -.020), (-.008, -.030), (.008, -.030), (.014, -.020), (.012, .003))] for x in xs]
for j in range(6): bm.faces.new((V[0][j], V[0][(j + 1) % 6], V[1][(j + 1) % 6], V[1][j]))
bm.faces.new(V[0][::-1]); bm.faces.new(V[1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
from_bm("arm_soft_edge", bm, root, rubber, parent=P)
for i, x in enumerate((-.3325, -1.5125, -2.6925)):
    bm = bmesh.new()
    for s in (-1, 1): bm_cyl(bm, .020, *sorted((s * .020, s * .0265)), 28, c=(x, 0, 0), axis="y", bev=.002)
    from_bm(f"arm_light_{i+1}", bm, root, lit, parent=P); bm = bmesh.new()
    for s in (-1, 1): bm_cyl(bm, .025, *sorted((s * .0195, s * .0245)), 28, c=(x, 0, 0), axis="y", bev=.0015)
    from_bm(f"arm_light_ring_{i+1}", bm, root, dark, parent=P)
# the post that holds the free end
R = X + L1 + .10
box("rest_foot", (.150, .150, .014), (R, -.205, .007), root, dark, bevel=.004)
bm = bmesh.new()
for x in (-1, 1):
    for y in (-1, 1): bm_cyl(bm, .009, .013, .023, 6, c=(R + x * .055, -.205 + y * .055, 0))
from_bm("rest_bolts", bm, root, steel)
cyl("rest_post", .030, .752, (R, -.205, .013), root, dark, 32)
bm = bmesh.new(); prof = [(-.050, .762), (.050, .762), (.050, .900), (.044, .905), (.036, .900), (.030, .813), (-.030, .813), (-.036, .900), (-.044, .905), (-.050, .900)]
bm_prism(bm, prof, R - .035, R + .035, plane="yz"); bmesh.ops.translate(bm, verts=bm.verts, vec=(0, -.205, 0)); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
from_bm("rest_fork", bm, root, rubber)
if os.environ.get("OPEN"): P.rotation_euler.y = math.radians(86)
finish(a, {
    "02_closeup_cabinet": dict(direction=(-.75, -1, .35), box=((1.45, -.25, .10), (2.0, .16, 1.06)), lens=60),
    "03_rest": dict(direction=(-.7, -1, .3), box=((R - .15, -.30, .55), (R + .25, -.10, 1.0)), lens=60),
}, hero=(-.45, -1, .35))
