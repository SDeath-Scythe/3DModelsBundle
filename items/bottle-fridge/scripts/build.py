"""A low fridge with a glass door and rows of small bottles, lit inside. 0.60 x 0.52 m, 0.84 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from bar import *
a = args()
root = start("bottle-fridge")
bd = mat("fridge_black", "#26262a", .38, metal=.4, coat=.2); inn = mat("fridge_inside", "#e9ebec", .45); gl = mat("glass_door", "#d5e2e4", .04, alpha=.06, double=True, coat=.6); lt = mat("light_cool", "#eaf6ff", .5, emit="#dcefff", estr=4); st = steel()
W, D, H = .60, .52, .84; T = .035
box("back", (W, T, H - .09), (0, -T / 2, .09 + (H - .09) / 2), root, bd, bevel=.002)
for s in (-1, 1): box(f"side_{'left' if s < 0 else 'right'}", (T, D - T - .0406, H - .09 - 2 * T), (s * (W - T) / 2, -T - .0002 - (D - T - .0406) / 2, .09 + H / 2 - .045), root, bd, bevel=.001)
box("roof", (W, D - T - .0406, T - .0004), (0, -T - .0002 - (D - T - .0406) / 2, H - T / 2), root, bd, bevel=.001); box("floor", (W, D - T - .0406, T - .0004), (0, -T - .0002 - (D - T - .0406) / 2, .09 + T / 2), root, bd, bevel=.001)
box("foot", (W - .04, D - .08, .0898), (0, -(D - .08) / 2 - .01, .0449), root, black(), bevel=0)
w, h = W - 2 * T, H - .09 - 2 * T; zc = .09 + T + h / 2
box("lining_back", (w - .001, .004, h - .001), (0, -T - .0022, zc), root, inn, bevel=0)
for s in (-1, 1): box(f"lining_{'left' if s < 0 else 'right'}", (.004, D - T - .0560, h - .001), (s * (w / 2 - .0022), -T - .0044 - (D - T - .0560) / 2, zc), root, inn, bevel=0)
box("lamp", (w - .06, .030, .0080), (0, -D + .100, H - T - .0046), root, lt, bevel=.002)
levels = (.1254, .3550, .5750)
for k, z in enumerate(levels):
    if k: 
        bm = bmesh.new()
        for i in range(25): bm_cyl(bm, .0018, -D + .075, -T - .012, 6, (-.246 + .0205 * i, 0, z - .0024), axis="y")
        for y in (-D + .078, -T - .020): bm_cyl(bm, .0026, -w / 2 + .006, w / 2 - .006, 8, (0, y, z - .0068), axis="x")
        from_bm(f"shelf_{k}", bm, root, st, smooth=50)
kinds = ((("glass_brown", "#5b2c12", .9), "#d9b24a", "#efe6d2"), (("glass_green_small", "#2f5f3a", .88), "#c6c8c9", "#f3f3ee"), (("glass_water", "#8fc3d2", 1), "#2f6f92", "#e6f1f5"))
P = [(0, .004), (.018, .003), (.0265, 0), (.0290, .002), (.0295, .006), (.0295, .105), (.0270, .125), (.0190, .145), (.0130, .158), (.0120, .172), (.0128, .186), (0, .186)]
for k, z in enumerate(levels):
    (n_, c, al), cap, lab = kinds[k]; b1, b2, b3 = bmesh.new(), bmesh.new(), bmesh.new()
    for i in range(7):
        for j in range(4):
            x, y = -.222 + .074 * i, -D + .112 + .078 * j; q = .96 if k else 1; M = [(r, v * q) for r, v in P]
            bm_lathe(b1, M, 20, (x, y, z)); bm_cyl(b2, .0150, .184 * q, .191 * q, 16, (x, y, z), .0012)
            if j == 0: bm_lathe(b3, [(.0296, .040), (.0301, .040), (.0301, .090), (.0296, .090), (.0296, .040)], 20, (x, y, z))
    from_bm(f"bottles_{k+1}", b1, root, mat(n_, c, .06, coat=.6), smooth=50); from_bm(f"caps_{k+1}", b2, root, mat(f"cap_{k+1}", cap, .35, metal=.6), smooth=40); from_bm(f"labels_{k+1}", b3, root, mat(f"label_{k+1}", lab, .7), smooth=50)
pv = empty("door", root, (-W / 2 + .002, -D + .0400, 0)); dz0, dz1 = .0930, H - .0030; dh = dz1 - dz0; dw = W - .004; f = .042
box("door_glass", (dw - 2 * f + .012, .010, dh - 2 * f + .012), (dw / 2, -.0200, (dz0 + dz1) / 2), root, gl, bevel=0, parent=pv)
for s in (-1, 1): box(f"door_stile_{1 if s < 0 else 2}", (f, .036, dh), (dw / 2 + s * (dw - f) / 2, -.0200, (dz0 + dz1) / 2), root, bd, bevel=.003, parent=pv); box(f"door_rail_{1 if s < 0 else 2}", (dw - 2 * f - .0004, .036, f), (dw / 2, -.0200, (dz0 + dz1) / 2 + s * (dh - f) / 2), root, bd, bevel=.003, parent=pv)
rod("door_handle", .0070, .34, (dw - .021, -.0640, .56), root, st, 20, bev=.002, parent=pv)
for q in (-1, 1): rod(f"door_handle_foot_{1 if q < 0 else 2}", .0050, .0270, (dw - .021, -.0505, .56 + q * .13), root, st, 14, axis="y", parent=pv)
finish(a, {"02_bottles": dict(direction=(-.3, -1, .15), box=((-.25, -.5, .3), (.25, -.3, .8)), lens=65)}, hero=(-.5, -1, .35))
