"""A steel tray with five small boxes: lemon, lime, cherries, olives and mint, under a clear lid that opens. 0.5 x 0.16 m."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from bar import *
a = args()
root = start("garnish-tray")
st = brushed(); cl = mat("lid_clear", "#eef4f4", .05, alpha=.06, double=True, coat=.5); W, D, H = .50, .160, .085; n = 5; w = (W - .012) / n
box("tray_floor", (W, D, .0040), (0, 0, .0020), root, st, bevel=.001)
for s in (-1, 1): box(f"tray_{'front' if s < 0 else 'back'}", (W, .0030, H - .0044), (0, s * (D / 2 - .0015), .0042 + (H - .0044) / 2), root, st, bevel=.0008); box(f"tray_{'left' if s < 0 else 'right'}", (.0030, D - .0064, H - .0044), (s * (W / 2 - .0015), 0, .0042 + (H - .0044) / 2), root, st, bevel=.0008)
cs = [(-W / 2 + .006 + w * (i + .5)) for i in range(n)]; wh = mat("box_white", "#f3f2ee", .35, coat=.3)
bm = bmesh.new()
for x in cs:
    a_, b_ = w - .004, D - .012; bm_box(bm, (a_, b_, .003), (x, 0, .0120))
    for s in (-1, 1): bm_box(bm, (.0024, b_, .066), (x + s * (a_ / 2 - .0012), 0, .0467)); bm_box(bm, (a_ - .0050, .0024, .066), (x, s * (b_ / 2 - .0012), .0467))
from_bm("boxes", bm, root, wh)
import random; r = random.Random(7); ym, hi = D / 2 - .030, .060
def spots(x, k, rx, gap, z):
    P = []
    for _ in range(900):
        p = (x + r.uniform(-rx, rx), r.uniform(-ym, ym), z + r.uniform(0, .008))
        if all(math.dist(p[:2], q[:2]) > gap for q in P): P.append(p)
        if len(P) == k: break
    return P
for nm, x, sk, fl in (("lemon", cs[0], "#f0c52c", "#f7e27a"), ("lime", cs[1], "#5c8f2c", "#cfe08a")):
    b1, b2 = bmesh.new(), bmesh.new()
    for i in range(16):
        y = -.058 + .0078 * i; M = Matrix.Translation((x + r.uniform(-.006, .006), y, .044 + r.uniform(-.002, .004))) @ Matrix.Rotation(math.radians(62 + r.uniform(-6, 6)), 4, "X") @ Matrix.Rotation(r.uniform(0, 6), 4, "Z")
        for b, R_, t_ in ((b1, .0290 if nm == "lemon" else .0260, .0034), (b2, .0262 if nm == "lemon" else .0235, .0042)):
            f0 = set(b.verts); bm_cyl(b, R_, -t_ / 2, t_ / 2, 32, (0, 0, 0), .0004)
            for v in set(b.verts) - f0: v.co = M @ v.co
    from_bm(nm + "_skin", b1, root, mat(nm + "_skin", sk, .5), smooth=40); from_bm(nm + "_flesh", b2, root, mat(nm + "_flesh", fl, .4, coat=.4), smooth=40)
for nm, x, c, s in (("cherries", cs[2], "#a3141c", .0195), ("olives", cs[3], "#7c8a2e", .0180)):
    bm = bmesh.new(); b2 = bmesh.new()
    for lay in range(3):
        for p in spots(x, 26, w / 2 - .016, s * .92, .024 + .0135 * lay): blob(bm, (s, s * 1.08, s * .95), p, lump=.04, seed=int(p[0] * 9999)); nm == "olives" and lay == 2 and blob(b2, (.0055, .0055, .0040), (p[0], p[1], p[2] + s * .46), lump=0)
    from_bm(nm, bm, root, mat(nm, c, .16, coat=.7), smooth=60)
    if nm == "olives": from_bm("olive_filling", b2, root, mat("pepper_red", "#c1341f", .4), smooth=60)
bm = bmesh.new()
for i in range(60): leaf(bm, r.uniform(.026, .036), r.uniform(.015, .020), (cs[4] + r.uniform(-.026, .026), r.uniform(-.052, .052), .040 + r.uniform(0, .034)), (r.uniform(-.5, .5), r.uniform(-.7, .3), r.uniform(0, 6.28)), i, 0, .12, .3)
from_bm("mint", bm, root, mat("mint_green", "#3f8a3a", .55, double=True), smooth=60)
pv = empty("lid", root, (0, D / 2 - .001, H + .0006)); ring_ = [(0, 0), (0, .002), (-.012, .026), (-.040, .036), (-.120, .036), (-.150, .024), (-.158, .002), (-.158, 0), (-.156, 0), (-.1485, .0228), (-.1195, .0342), (-.0405, .0342), (-.0135, .0246), (-.002, 0)]
prism("lid_shell", ring_, -W / 2 + .001, W / 2 - .001, root, cl, plane="yz", parent=pv); pv.rotation_euler = (0, 0, 0)
box("lid_grip", (.120, .010, .006), (0, -.1630, .0050), root, st, bevel=.002, parent=pv)
finish(a, {"02_fruit": dict(direction=(-.2, -1, 1.4), box=((-.25, -.08, .03), (.25, .08, .09)), lens=75)}, hero=(-.4, -1, .9))
