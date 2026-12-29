"""Parking sign: a blue square with a white P on a steel post, and a small panel with an arrow and the word GUESTS."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
from lettering import letters
a = args()
root = start("parking-sign")
steel = mat("metal_galvanised", "#a9acad", .42, metal=.9)
blue = mat("sign_blue", "#1f5a9c", .35, coat=.3)
white = mat("sign_white", "#f4f4f1", .35, coat=.3)
black = mat("plastic_black", "#222426", .6)
stone = mat("concrete_light", "#b3aea5", .9)
cyl("footing", .150, .040, (0, 0, 0), root, stone, 48, bev=.008)
lathe("post_foot", [(.0295, .040), (.052, .040), (.052, .050), (.040, .058), (.0295, .060)], root, steel, 40)
cyl("post", .030, 2.385, (0, 0, .040), root, steel, 40); lathe("post_cap", [(0, 2.44), (.018, 2.438), (.030, 2.430), (.0335, 2.420), (.0335, 2.395), (.0295, 2.395)][::-1], root, black, 40)
def panel(n, z, w, h, r, front):
    y = -.050
    loft(f"{n}_plate", [[Vector((x, yy, z + v)) for x, v in rounded_rect(w - d, h - d, r, 8)] for yy, d in ((y + .006, .003), (y + .0045, 0), (y + .0015, 0), (y, .003))][::-1], root, steel, smooth=30)
    for k, dy, d, m in (("border", .0008, .008, white), ("face", .0016, .030, front)):
        loft(f"{n}_{k}", [[Vector((x, y - dy, z + v)) for x, v in rounded_rect(w - d, h - d, max(.004, r - d / 2), 8)], [Vector((x, y + (.001 if k == "border" else .002), z + v)) for x, v in rounded_rect(w - d, h - d, max(.004, r - d / 2), 8)]], root, m, smooth=30)
    for i, s in enumerate((-1, 1)):                          # a clip behind the plate that holds the post
        zz = z + s * h * .28
        box(f"{n}_rail_{i+1}", (w * .55, .012, .030), (0, y + .012, zz), root, steel, bevel=.002)
        bm = bmesh.new(); ring_ = [(.0345 * math.cos(t), .0345 * math.sin(t)) for t in (math.radians(-20 + 220 * j / 16) for j in range(17))]
        o = [(-.0345, -.034), *[(-x, y_) for x, y_ in ring_[1:-1]], (.0345, -.034)]; i_ = [(x * .0300 / .0345, y_ if j in (0, len(o) - 1) else y_ * .0300 / .0345) for j, (x, y_) in enumerate(o)]
        A = [[bm.verts.new((x, y_, zz + dz)) for x, y_ in P] for P in (o, i_) for dz in (-.012, .012)]
        for j in range(len(o) - 1):
            for p, q in ((0, 1), (1, 3), (3, 2), (2, 0)): bm.faces.new((A[p][j], A[p][j + 1], A[q][j + 1], A[q][j]))
        for j in (0, -1): bm.faces.new((A[0][j], A[1][j], A[3][j], A[2][j]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); from_bm(f"{n}_clip_{i+1}", bm, root, steel)
panel("sign", 2.120, .500, .500, .040, blue)
letters("sign_letter", "P", .460, root, white, (-.014, -.0522, 2.101), res=14)
panel("guest_panel", 1.735, .500, .180, .022, blue)
letters("guest_text", "GUESTS", .060, root, white, (.076, -.0522, 1.735), res=8)
bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x, -.0522, 1.735 + z)) for x, z in ((-.212, 0), (-.172, .040), (-.172, .014), (-.120, .014), (-.120, -.014), (-.172, -.014), (-.172, -.040))]); f.normal_update()
if f.normal.y > 0: f.normal_flip()
from_bm("guest_arrow", bm, root, white)
finish(a, {
    "02_closeup_panels": dict(direction=(.5, -1, .1), box=((-.26, -.06, 1.62), (.26, .04, 2.45)), lens=60),
    "03_behind": dict(direction=(.7, 1, .2), box=((-.26, -.06, 1.62), (.26, .04, 2.45)), lens=60),
}, hero=(.5, -1, .12))
