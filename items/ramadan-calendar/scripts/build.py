"""Wooden Ramadan calendar: a small mosque front with thirty numbered drawers for sweets, one for every day. Drawer 1 is the top right one."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from ramadan import *

a = args()
root = start("ramadan-calendar")
br, lit, nv, wd = gold(), warm(), navy(), cedar(); W, D, CW, CH = .600, .140, .094, .082; cols, rows = 6, 5; Z0 = .050; T = .012
G = CW * cols + .006 * (cols - 1); H = CH * rows + .006 * (rows - 1); W = G + .006 * 2 + 2 * T; ZT = Z0 + H + .012
box("plinth", (W + .040, D + .030, .030), (0, 0, .015), root, wd, bevel=.005, uv=.8, grain="x"); box("bottom", (W, D, .0205), (0, 0, .0395), root, wd, bevel=.002, uv=.8, grain="x")
for s, n in ((-1, "left"), (1, "right")): box(f"side_{n}", (T, D, ZT - .049), (s * (W - T) / 2, 0, (ZT + .049) / 2), root, wd, bevel=.002, uv=.8, grain="z")
box("back", (W - 2 * T, .008, ZT - .049), (0, D / 2 - .0045, (ZT + .049) / 2), root, wd, bevel=0, uv=.8, grain="z")
box("top", (W + .024, D + .014, .016), (0, 0, ZT + .008), root, wd, bevel=.004, uv=.8, grain="x")
for i in range(1, cols): box(f"upright_{i}", (.0042, D - .016, ZT - .050), (-G / 2 - .003 + (CW + .006) * i, -.001, (ZT + .050) / 2), root, wd, bevel=.0008, uv=.8, grain="z")
for i in range(1, rows): box(f"shelf_{i}", (W - 2 * T, D - .018, .0042), (0, -.0005, Z0 + .003 + (CH + .006) * i), root, wd, bevel=.0008, uv=.8, grain="x")
F = -D / 2
for k in range(30):                                             # rows read from right to left, as the numbers do
    c, r = k % cols, k // cols; x = G / 2 - CW / 2 - (CW + .006) * c; z = Z0 + .006 + (CH + .006) * (rows - 1 - r) + CH / 2; pv = empty(f"drawer_{k+1}", root, (x, F, z)); w, h, d = CW - .003, CH - .003, D - .022; m = nv if (c + r) % 2 else mat("paint_cream", "#ece2c8", .6)
    box(f"front_{k+1}", (w, .010, h), (0, .003, 0), root, m, bevel=.002, parent=pv)
    bm = bmesh.new(); iw = w - .006; ih = h * .62; zb = -h / 2 + .003                                # an open box behind the front
    for q, c_ in (((iw, d - .010, .003), (0, d / 2 + .002, zb)), ((.003, d - .010, ih), (-iw / 2, d / 2 + .002, zb + ih / 2)), ((.003, d - .010, ih), (iw / 2, d / 2 + .002, zb + ih / 2)), ((iw, .003, ih), (0, d - .004, zb + ih / 2))): bm_box(bm, q, c_)
    from_bm(f"box_{k+1}", bm, root, wd, uv=.8, parent=pv, smooth=0)
    words(f"number_{k+1}", "".join("٠١٢٣٤٥٦٧٨٩"[int(q)] for q in str(k + 1)), root, gold_light() if m is nv else nv, height=.030, depth=.0022, loc=(0, -.0018, .010), bevel=.0004, parent=pv)
    lathe(f"knob_{k+1}", [(0, 0), (.0035, 0), (.0030, -.005), (.0062, -.009), (.0058, -.013), (0, -.0148)], root, br, 16, loc=(0, -.0018, -.024), axis="y", smooth=50, parent=pv)
    if k == 0:
        for j in range(3): cyl(f"sweet_{j+1}", .013, .014, (-.028 + .028 * j, .040 + .012 * (j % 2), zb + .0016), root, [pane("red"), br, pane("green")][j], 20, bev=.003, parent=pv)
# ---- the roof: a wall with three arches, a dome and two minarets
ZR = ZT + .016; hh = .075
for i in range(3):
    x = (i - 1) * .150; n = 28; a_ = arc(.036, .014, n); hw = .0749; top = hh; low = 0
    ringp = [(a_[0][0], 0)] + a_ + [(-a_[0][0], 0)]; outp = [(hw, 0)] + around(a_, .014, hw, top - .016) + [(-hw, 0)]
    loft(f"arch_{i+1}", [[(x + p[0], y, ZR + z_ + (0 if j in (0, n + 2) else .016)) for p, y, z_ in ((outp[j], -.018, outp[j][1]), (ringp[j], -.018, ringp[j][1]), (ringp[j], .018, ringp[j][1]), (outp[j], .018, outp[j][1]))] for j in range(n + 3)], root, wd, smooth=30, uv=.8, grain="x")
    bm = bmesh.new(); bm_mini_lantern(bm, (0, 0, 0), .040); from_bm(f"arch_lantern_{i+1}", bm, root, [br, pane(("red", "amber", "blue")[i])], loc=(x, 0, ZR + .0605), smooth=30)
box("arch_cap", (.462, .046, .010), (0, 0, ZR + hh + .0045), root, wd, bevel=.002, uv=.8, grain="x"); ZD = ZR + hh + .009
lathe("drum", [(0, 0), (.066, 0), (.066, .016), (.070, .018), (.070, .023), (0, .023)], root, wd, 48, loc=(0, 0, ZD), smooth=35, uv=.4)
lathe("dome", [(0, .022), (.064, .022), (.074, .042), (.072, .066), (.056, .092), (.032, .110), (.012, .124), (.005, .140), (0, .142)], root, nv, 48, loc=(0, 0, ZD), smooth=60)
prism("dome_crescent", crescent_pts(.017, 60, 24), -.002, .002, root, br, bevel=.0006, loc=(0, 0, ZD + .1550), uv=.3)
for s, n in ((-1, "left"), (1, "right")):
    lathe(f"minaret_{n}", [(0, 0), (.026, 0), (.026, .012), (.020, .018), (.020, .120), (.030, .130), (.030, .138), (.016, .140), (.016, .172), (.022, .178), (.022, .184), (0, .184)], root, wd, 8, loc=(s * .258, 0, ZR - .0005), smooth=30, uv=.4)
    lathe(f"minaret_top_{n}", [(0, 0), (.018, 0), (.019, .008), (.013, .026), (.004, .042), (0, .052)], root, nv, 28, loc=(s * .258, 0, ZR + .183), smooth=50)
    prism(f"minaret_crescent_{n}", crescent_pts(.010, 60, 20), -.0015, .0015, root, br, bevel=.0004, loc=(s * .258, 0, ZR + .2410), uv=.3)
finish(a, {"02_numbers": dict(direction=(-.3, -1, .1), box=((-.02, -.09, .29), (.30, -.06, .50)), lens=70), "03_roof": dict(direction=(-.4, -1, .2), box=((-.29, -.04, ZR - .01), (.29, .04, ZD + .18)), lens=65)}, hero=(-.4, -1, .2))
