"""Door sign for the staff rooms: a dark round-cornered plate with a brass key and the words STAFF ONLY. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from lettering import *
a = args()
root = start("sign-staff")
dark = mat("plate_dark", "#22262b", .38, coat=.3)
brass = mat("brass_brushed", "#c8a45c", .28, metal=1)
W, H = .160, .220
prism("back_box", rounded_rect(W - .012, H - .012, .010, 5), -.0050, 0, root, dark)
prism("plate", rounded_rect(W, H, .016, 8), -.0110, -.0052, root, dark, bevel=.0015, seg=3)
# the key: a ring, a stem and two teeth, upright
Y0, Y1, C = -.0138, -.0108, .056
ring = lambda r, n=48: [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n)) for i in range(n)]
bm = bmesh.new()
o, i_ = ring(.0215), ring(.0115); n = len(o)
V = [[bm.verts.new((x, y, z + C)) for x, z in p] for y in (Y0, Y1) for p in (o, i_)]
for k in range(n):
    j = (k + 1) % n
    for q in ((V[0][k], V[0][j], V[1][j], V[1][k]), (V[2][k], V[3][k], V[3][j], V[2][j]), (V[0][k], V[2][k], V[2][j], V[0][j]), (V[1][k], V[1][j], V[3][j], V[3][k])): bm.faces.new(q)
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
from_bm("key_ring", bm, root, brass)
prism("key_stem", [(-.0040, C - .0205), (-.0040, -.034), (.0040, -.034), (.0170, -.034), (.0170, -.026), (.0040, -.026), (.0040, -.018), (.0130, -.018), (.0130, -.010), (.0040, -.010), (.0040, C - .0205)], Y0 + .0004, Y1, root, brass, bevel=.0005)
letters("word_staff", "STAFF", .0290, root, brass, (0, -.0113, -.0600), spacing=1.12, res=6)
letters("word_only", "ONLY", .0200, root, brass, (0, -.0113, -.0850), spacing=1.25, res=6)
finish(a, {
    "02_closeup": dict(direction=(-.5, -1, .3), box=((-.05, -.014, 0), (.05, 0, .09)), lens=80),
    "03_side": dict(direction=(-1, -.4, .2), box=((-.08, -.014, -.11), (.08, 0, .11)), lens=80),
}, hero=(-.5, -1, .2))
