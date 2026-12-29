"""Bookcase: walnut, four rows of books, two cupboard doors, and a brass rail for the ladder."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from books import *
a = args()
root = start("bookcase")
wood = mat("wood_walnut", "#ffffff", .42, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.35)
back = mat("wood_walnut_inside", "#b89f8c", .55, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.25)
brass = mat("metal_brass", "#c39a55", .26, metal=1)
B = materials(); rnd = random.Random(11)
W, D, H, T = 1.20, .36, 2.36, .024
Y1 = -.0; Y0 = -D; LOW, LD = .78, .06                   # the cupboard is a little deeper than the shelves
IN = W - 2 * T
# frame
for s, n in ((-1, "left"), (1, "right")):
    box(f"side_{n}", (T, D, H - .10), (s * (W - T) / 2, -D / 2, (H - .10) / 2), root, wood, bevel=.0015, grain="z")
    box(f"cupboard_side_{n}", (T, LD - .0005, LOW - .0005), (s * (W - T) / 2, Y0 - LD / 2 - .0003, LOW / 2 - .0003), root, wood, bevel=.0015, grain="z")
box("back", (IN - .001, .008, H - .16), (0, -.010, (H - .16) / 2 + .05), root, back, bevel=0, grain="z")
box("plinth", (IN - .001, .020, .080), (0, Y0 - LD + .035, .0402), root, wood, bevel=.001, grain="x")
box("bottom", (IN - .001, D + LD - .020, T), (0, -(D + LD) / 2 - .006, .092), root, back, bevel=.001, grain="x")
box("cupboard_top", (W + .004, D + LD + .035, .030), (0, -(D + LD + .035) / 2, LOW + .0150), root, wood, bevel=.004, seg=3, grain="x")
Z = [LOW + .030, 1.170, 1.525, 1.880]; TOPZ = H - .10
box("cupboard_shelf", (1.151, .360, T), (0, -.215, .440), root, back, bevel=.001, grain="x")
row("books_cupboard", -.560, .560, -.385, .4524, .270, .23, root, B, random.Random(5), .72)
for i, z in enumerate(Z[1:]): box(f"shelf_{i+1}", (IN - .001, D - .030, T), (0, -D / 2 - .004, z - T / 2), root, wood, bevel=.0015, grain="x")
box("top_board", (W - .001, D - .001, T), (0, -D / 2, TOPZ + T / 2 + .0003), root, wood, bevel=.001, grain="x")
# crown: a moulding round the front and the two sides
prof = [(0, 0), (.006, 0), (.006, .014), (.012, .020), (.020, .040), (.036, .058), (.040, .064), (.040, .076), (0, .076)]
bm = bmesh.new(); R = []
for (x, y, dx, dy) in ((-W / 2, 0, -1, 0), (-W / 2, Y0, -1, -1), (W / 2, Y0, 1, -1), (W / 2, 0, 1, 0)): R.append([bm.verts.new((x + dx * p, y + dy * p, TOPZ + T + .0006 + z)) for p, z in prof])
for p, q in zip(R, R[1:]):
    for i in range(len(prof)): bm.faces.new([p[i], p[(i + 1) % len(prof)], q[(i + 1) % len(prof)], q[i]])
bm.faces.new(R[0]); bm.faces.new(R[-1][::-1]); from_bm("crown", bm, root, wood, smooth=30, grain="x")
box("crown_top", (W - .001, D - .001, .012), (0, -D / 2, TOPZ + T + .068), root, wood, bevel=0, grain="x")
box("crown_back", (W - .001, .010, .060), (0, -.006, TOPZ + T + .032), root, wood, bevel=0, grain="x")
box("crown_band", (IN - .001, .016, .050), (0, Y0 + .0105, TOPZ - .0255), root, wood, bevel=.001, grain="x")
# books
for i, z in enumerate(Z):
    top = (Z[1:] + [TOPZ - .02])[i] - T - z
    row(f"books_{i+1}", -IN / 2 + .004, IN / 2 - .004, Y0 + .040, z + .0004, min(top - .03, .275), .23, root, B, rnd, (.985, .78, .985, .86)[i], lean=i in (1, 3))
# a lying pile fills the open end of row two
bm = bmesh.new(); z = Z[1] + .0004; x1 = IN / 2 - .006
for t, h, mi in ((.030, .13, 3), (.024, .125, 2), (.028, .12, 0)):
    bm_book(bm, t, h * 1.25, h, mi, Matrix.Translation((x1 - h * 1.25, Y0 + .045, z + t)) @ Matrix.Rotation(math.pi / 2, 4, "Y"), 2); z += t + .0004
from_bm("books_lying", bm, root, B, smooth=40, uv=.05)
# doors with a raised panel
F = Y0 - LD
for s, n in ((-1, "left"), (1, "right")):
    w = W / 2 - .003; h0, h1 = .1055, LOW - .004; hx = s * (W / 2 - .0005)
    P = empty(f"door_{n}", root, (hx, F - .0010, h0)); cx = -s * w / 2; hh = h1 - h0
    for e, nn in ((0, "hinge"), (1, "middle")): box(f"door_{n}_stile_{nn}", (.070, .022, hh), (-s * (.035 + e * (w - .070)), -.011, hh / 2), root, wood, bevel=.0015, grain="z", parent=P)
    for e, nn in ((.035, "bottom"), (hh - .035, "top")): box(f"door_{n}_rail_{nn}", (w - .1404, .0216, .070), (cx, -.011, e), root, wood, bevel=.0015, grain="x", parent=P)
    w2, h2 = w - .1404, hh - .1404
    rr = lambda i, y: [Vector((cx + x, y, hh / 2 + z)) for x, z in ((-w2 / 2 + i, -h2 / 2 + i), (w2 / 2 - i, -h2 / 2 + i), (w2 / 2 - i, h2 / 2 - i), (-w2 / 2 + i, h2 / 2 - i))]
    loft(f"door_{n}_panel", [rr(0, -.004), rr(0, -.010), rr(.030, -.018), rr(.034, -.018)], root, wood, smooth=20, grain="z", parent=P)
    lathe(f"door_{n}_knob", [(r, -y) for r, y in ((0, 0), (.0110, 0), (.0110, .0020), (.0050, .0040), (.0045, .0120), (.0100, .0180), (.0125, .0240), (.0110, .0290), (.0060, .0315), (0, .0320))], root, brass, 24, loc=(-s * (w - .035), -.0222, hh * .60), axis="y", parent=P)
# rail for the ladder
RZ, RY = 1.868, Y0 - .062
cyl("rail", .0110, W + .0010, (-(W + .0010) / 2, RY, RZ), root, brass, 20, axis="x")
for i, x in enumerate((-.588, .588)):
    box(f"rail_plate_{i+1}", (.022, .004, .070), (x, Y0 - .0022, RZ), root, brass, bevel=.001)
    tube(f"rail_arm_{i+1}", [(x, Y0 - .004, RZ), (x, RY + .010, RZ)], .0060, root, brass, 12)
finish(a, {
    "02_closeup_books": dict(direction=(-.5, -1, .20), box=((-.50, -.42, 1.17), (.15, -.2, 1.55)), lens=65),
    "03_doors": dict(direction=(.5, -1, .35), box=((-.35, -.45, .30), (.35, -.36, .82)), lens=65),
}, hero=(-.55, -1, .16))
