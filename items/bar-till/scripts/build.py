"""A till for the bar: a touch screen on a foot, a receipt printer and a cash drawer that opens. 0.41 x 0.42 m, 0.42 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from bar import *
a = args()
root = start("bar-till")
bd, lg, sc = mat("till_dark", "#2b2c30", .45), mat("till_light", "#d9dadb", .45), mat("screen_base", "#f4f1ea", .35); st = brushed(); W, D = .41, .42
def px(n, x, y, w, h, c, k=0): box(n, (w, .0004, h), (x, -.0004 * k - .0008, y), root, mat("screen_" + c[1:], c, .4, emit=c, estr=.7), bevel=0, parent=sv)
box("drawer_case", (W, D - .020, .100), (0, .010, .0540), root, bd, bevel=.003)
for i, (x, y) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))): cyl(f"foot_{i+1}", .012, .0038, (x * .17, .01 + y * .16, 0), root, black(), 20)
pv = empty("drawer", root, (0, -D / 2 + .020, 0)); box("drawer_front", (W - .004, .0190, .0900), (0, -.0100, .0540), root, bd, bevel=.003, parent=pv); cyl("drawer_lock", .0090, .0030, (.140, -.0210, .0540), root, st, 28, bev=.0006, axis="y", parent=pv); box("drawer_grip", (.120, .004, .010), (0, -.0212, .0800), root, st, bevel=.001, parent=pv)
z = .1046; box("printer", (.130, .190, .110), (.125, .060, z + .0550), root, bd, bevel=.008, seg=3); box("printer_slot", (.088, .012, .0012), (.125, .020, z + .1104), root, black(), bevel=0)
bm = bmesh.new(); n = 12; V = []
for i in range(n + 1): q = i / n; V.append([bm.verts.new((.125 + s * .040, .020 - .030 * q * q - .004, z + .1080 + .070 * math.sin(1.35 * q))) for s in (-1, 1)])
for A, B_ in zip(V, V[1:]): bm.faces.new((A[0], A[1], B_[1], B_[0]))
from_bm("receipt", bm, root, mat("receipt_paper", "#fbfaf6", .8, double=True), smooth=60)
box("stand_foot", (.190, .170, .012), (-.075, .060, z + .0062), root, lg, bevel=.004, seg=3); box("stand_neck", (.070, .028, .150), (-.075, .085, z + .0868), root, lg, bevel=.006, seg=3)
sv = empty("screen", root, (-.075, .030, z + .180)); sv.rotation_euler = (math.radians(-22), 0, 0); w, h = .240, .180
box("screen_case", (w, .024, h), (0, .0130, 0), root, lg, bevel=.005, seg=3, parent=sv); box("screen_glass", (w - .012, .0016, h - .012), (0, .0006, 0), root, mat("screen_dark", "#16181c", .12, coat=.5), bevel=.0004, parent=sv)
px("page", -.040, 0, .136, .156, "#f4f1ea"); px("bill", .071, 0, .074, .156, "#ffffff"); cs = ("#c9861a", "#b3372c", "#3f7f95", "#5c8f2c", "#a5641f", "#7a4f8a")
for i in range(3):
    for j in range(4): px(f"key_{i}_{j}", -.085 + .045 * i, .046 - .036 * j, .040, .030, cs[(i + 2 * j) % 6], 1)
px("bar", -.040, .070, .136, .012, "#2b2c30", 1)
for j in range(5): px(f"line_{j}", .060, .062 - .016 * j, .044, .004, "#8a8c90", 1); px(f"sum_{j}", .099, .062 - .016 * j, .012, .004, "#8a8c90", 1)
px("pay", .071, -.062, .064, .022, "#2f8a56", 1)
finish(a, {"02_screen": dict(direction=(-.3, -1, .5), box=((-.2, -.02, .2), (.06, .05, .4)), lens=70)}, hero=(-.45, -1, .5))
