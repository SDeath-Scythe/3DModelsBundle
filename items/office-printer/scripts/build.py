"""A big office printer that stands on the floor, with paper drawers, a screen and a few printed sheets. 0.6 x 0.62 m, 1.1 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from plant import *
a = args()
root = start("office-printer")
w, g, bk = mat("shell_white", "#f3f2ee", .4, coat=.2), mat("shell_grey", "#8c949a", .45), rubber(); pp = mat("paper_white", "#fbfaf5", .85); W, D = .58, .60
for i, (x, y) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))): rod(f"castor_{i+1}", .022, .024, (x * .24, y * .24, .0222), root, bk, 24, bev=.003, axis="x"); box(f"castor_top_{i+1}", (.040, .040, .0100), (x * .24, y * .24, .0494), root, g, bevel=.002)
box("case", (W, D - .030, .480), (0, .015, .0546 + .240), root, g, bevel=.006, seg=3)
for i in range(3): z = .0800 + .150 * i; p = empty(f"paper_drawer_{i+1}", root, (0, -D / 2 + .0146, z)); box(f"paper_drawer_front_{i+1}", (W - .012, .0200, .140), (0, -.0104, .070), root, w, bevel=.005, seg=3, parent=p); box(f"paper_drawer_grip_{i+1}", (.150, .0060, .022), (0, -.0220, .105), root, bk, bevel=.0024, parent=p); text("A4" if i else "A3", .016, f"paper_drawer_size_{i+1}", root, g, (.235, -.0210, .105), depth=.0008, parent=p)
loft("body_low", [[(x, y + .01, z) for x, y in rr(W, D - .02, .020, n=4)] for z in (.5352, .6700)], root, w, smooth=40)
box("gap_back", (W, .300, .1500), (0, .155, .7455), root, w, bevel=.006, seg=3); box("gap_side", (.120, .2590, .1500), (W / 2 - .060, -.1246, .7455), root, w, bevel=.006, seg=3); box("gap_dark", (W - .1210, .004, .1480), (-.060, .0026, .7455), root, bk, bevel=0)
loft("scanner", [[(x, y, z) for x, y in rr(W, D, .020, n=4)] for z in (.8210, .9000)], root, w, smooth=40); lid = empty("lid", root, (0, D / 2 - .030, .9030)); loft("lid_body", [[(x, y - D / 2 + .050, z) for x, y in rr(W * k, (D - .050) * k, .020, n=4)] for k, z in ((1, .0002), (1, .070), (.96, .085))], root, g, smooth=40, parent=lid); box("feeder", (.320, .240, .020), (-.060, -.260, .1040), root, w, bevel=.006, seg=3, parent=lid); box("feeder_paper", (.210, .220, .0080), (-.060, -.262, .1182), root, pp, bevel=0, parent=lid)
e = empty("screen", root, (W / 2 - .120, -D / 2 - .002, .8900)); e.rotation_euler = (math.radians(-35), 0, 0); box("screen_shell", (.200, .018, .110), (0, -.0300, .010), root, bk, bevel=.006, seg=3, parent=e); box("screen_face", (.180, .0010, .090), (0, -.0397, .010), root, glow("screen_blue", "#4f86c6", 1.3), bevel=0, parent=e)
for i in range(6): box(f"screen_button_{i+1}", (.046, .0008, .030), (-.056 + .056 * (i % 3), -.0409, .030 - .040 * (i // 3)), root, glow("screen_light", "#eaf2fb", 1.3), bevel=0, parent=e)
r = random.Random(3)
for i in range(5): o = box(f"printed_{i+1}", (.300, .212, .0006), (0, 0, 0), root, pp, bevel=0); o.location = (-.080 + r.uniform(-.006, .006), -.135 + r.uniform(-.006, .006), .6706 + .0011 * i); o.rotation_euler = (0, 0, math.radians(r.uniform(-2, 2)))
bm = bmesh.new()
for i in range(9): bm_box(bm, (.22 if i % 4 else .12, .0040, .0004), (-.080 - (.05 if i % 4 == 0 else 0), -.055 - .019 * i, .6760))
from_bm("printed_lines", bm, root, bk)
finish(a, {"02_screen": dict(direction=(-.2, -1, .6), box=((-.25, -.35, .65), (.3, -.1, .95)), lens=65)}, hero=(-.5, -1, .5))
