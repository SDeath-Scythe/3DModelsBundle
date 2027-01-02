"""A limewashed wall section, 2.4 m wide, with a double glass door in a white arch. Both leaves open, with fixed glass beside and above them."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("arched-door-wall")
A, B, S = .97, 1.05, 1.70
lime_wall(2.40, root, arches=[arch_pts(B, -.02, S)])
arch_band("surround", A, B + .002, 0, S, -.014, .134, root, plaster())
f = mat("frame_white", "#f4f2ec", .40, coat=.15); y0, y1 = .045, .095; b = .045; a2 = A - b; c = (y0 + y1) / 2; X, H = .725, 2.16       # X = middle of the door posts
arch_band("frame", a2, A + .001, .0004, S, y0, y1, root, f)
top_ = S + math.sqrt(a2 ** 2 - (H + b / 2 - S) ** 2); r = math.sqrt(a2 ** 2 - (H - S) ** 2)
box("bar_cross", (2 * r + .016, y1 - y0 - .0016, b), (0, c, H), root, f, bevel=.002)
for s, n in ((-1, "left"), (1, "right")):
    box(f"post_{n}", (b, y1 - y0 - .0024, H - b / 2 - .0006), (s * X, c, (H - b / 2 + .0006) / 2), root, f, bevel=.002)
    box(f"side_foot_{n}", (a2 - X - b / 2 + .002, y1 - y0 - .0032, .06), (s * (a2 + X + b / 2) / 2, c, .0306), root, f, bevel=.002)
    o = [(s * (X + b / 2 - .005), .056), (s * (a2 + .005), .056), (s * (a2 + .005), S)]; t1 = math.asin((H - b / 2 + .004 - S) / (a2 + .005))
    o += [(s * (a2 + .005) * math.cos(t1 * i / 8), S + (a2 + .005) * math.sin(t1 * i / 8)) for i in range(1, 9)] + [(s * (X + b / 2 - .005), H - b / 2 + .004)]
    prism(f"side_glass_{n}", o, .066, .074, root, clear(), plane="xz", uv=1.2)
t0 = math.asin((H + b / 2 - .004 - S) / (a2 + .005)); prism("top_glass", [((a2 + .005) * math.cos(t), S + (a2 + .005) * math.sin(t)) for t in [t0 + (math.pi - 2 * t0) * i / 20 for i in range(21)]], .066, .074, root, clear(), plane="xz", uv=1.2)
L, Z0, Z1, q = X - b / 2 - .006, .008, H - b / 2 - .004, .085                              # width, foot, top and bar width of one leaf
m = steel()
for s, n in ((-1, "left"), (1, "right")):
    P = empty(f"door_{n}", root, (s * (X - b / 2 - .0030), .0445, 0)); cx, cy = -s * (L / 2 + .0005), .0255; x0, x1 = cx - L / 2 + .001, cx + L / 2 - .001
    slab(f"leaf_{n}", [x0, x0 + q, x1 - q, x1], [Z0, Z0 + .13, Z1 - q, Z1], cy - .019, cy + .019, root, f, [(1, 1)], bevel=.003, uv=1.2, parent=P)
    box(f"leaf_glass_{n}", (L - 2 * q + .010, .008, Z1 - Z0 - q - .13 + .010), (cx, cy, (Z0 + .13 + Z1 - q) / 2), root, clear(), bevel=0, parent=P)
    hx = -s * (L - .045)
    for e, k in ((-1, "front"), (1, "back")):
        rod(f"rose_{n}_{k}", .024, .007, (hx, cy + e * .0227, 1.02), root, m, 24, .001, "y", parent=P)
        tube(f"handle_{n}_{k}", smooth_path([(hx, cy + e * .026, 1.02), (hx, cy + e * .050, 1.02), (hx + s * .016, cy + e * .060, 1.02), (hx + s * .060, cy + e * .061, 1.02), (hx + s * .115, cy + e * .060, 1.02)], 5), .008, root, m, 12, parent=P)
    for k, z in enumerate((.25, 1.10, 1.90)): rod(f"hinge_{n}_{k+1}", .0075, .09, (s * (X - b / 2 - .0030), .0445, z), root, m, 16, .001)
finish(a, {"02_closeup_handles": dict(direction=(-.6, -1, .15), box=((-.35, 0, .75), (.35, .1, 1.30)), lens=65),
           "03_closeup_arch": dict(direction=(-.5, -1, -.05), box=((-1.1, 0, 1.75), (.1, .1, 2.80)), lens=65)}, hero=(-.5, -1, .08))
