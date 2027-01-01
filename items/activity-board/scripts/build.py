"""A wall board for small hands: a clock, gears that turn and a bead track. 1.0 m wide, 0.6 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from play import *
a = args()
root = start("activity-board")
wd, cr = wood(), paint("cream"); W, H = 1.00, .60
holed("board", rr(W, H, .050, (0, H / 2), 8), [], -.018, -.0004, root, cr, bevel=.005); holed("frame", rr(W + .030, H + .030, .062, (0, H / 2), 8), [rr(W - .030, H - .030, .038, (0, H / 2), 8)], -.030, -.0184, root, wd, bevel=.004); y = -.0186
c = (-.300, .340); lathe("clock", [(0, 0), (.140, 0), (.145, -.004), (.145, -.010), (.140, -.014), (0, -.014)], root, paint("sky"), 72, axis="y", loc=(c[0], y, c[1])); lathe("clock_face", [(0, 0), (.122, 0), (.122, -.0016), (0, -.0016)], root, cr, 64, axis="y", loc=(c[0], y - .0142, c[1]))
for i in range(12): t = math.pi / 6 * i; text(str(12 if i == 0 else i), .034, f"hour_{i+1}", root, dark(), (c[0] + .098 * math.sin(t), y - .0166, c[1] + .098 * math.cos(t)), depth=.0012)
for nm, L, w, d, t in (("hand_hour", .055, .014, .0180, -60), ("hand_minute", .082, .010, .0225, 60)): p = empty(nm, root, (c[0], y - d, c[1])); p.rotation_euler = (0, math.radians(t), 0); holed(nm + "_bar", [(-w / 2, -.016), (w / 2, -.016), (w / 2, L - .012), (0, L), (-w / 2, L - .012)], [], -.003, 0, root, paint("coral"), bevel=.0008, parent=p)
lathe("clock_pin", [(0, 0), (.011, 0), (.010, -.005), (0, -.007)], root, paint("mustard"), 24, axis="y", loc=(c[0], y - .0257, c[1]))
def gear(nm, x, z, n, k, turn):
    p = empty(nm, root, (x, y, z)); r0 = n * .0098; P = []
    for i in range(n):
        for u, q in ((-.30, -.010), (-.16, .010), (.16, .010), (.30, -.010)): t = 2 * math.pi * (i + u) / n + math.radians(turn); P.append(((r0 + q) * math.cos(t), (r0 + q) * math.sin(t)))
    holed(nm + "_wheel", P, [round_(r0 * .24, (r0 * .52 * math.cos(t), r0 * .52 * math.sin(t)), 20) for t in (2 * math.pi * i / 4 + .4 for i in range(4))] if n > 9 else [], -.020, -.0006, root, paint(k), bevel=.0015, parent=p); lathe(nm + "_pin", [(0, -.0202), (.013, -.0202), (.012, -.028), (0, -.030)], root, wd, 24, axis="y", parent=p); rod(nm + "_grip", .008, .020, (r0 * .78 if n <= 9 else r0 * .84, -.0302, 0), root, wd, 18, bev=.002, axis="y", parent=p)
gear("gear_big", .060, .400, 12, "coral", 0); gear("gear_mid", .060 + .2075 * math.cos(-.55), .400 + .2075 * math.sin(-.55), 9, "mustard", 6.47); gear("gear_small", .060 + .2075 * math.cos(-.55) + .1590 * math.cos(.9), .400 + .2075 * math.sin(-.55) + .1590 * math.sin(.9), 7, "sage", 6.69)
Q = smooth_path([(-.43, .105, 0), (-.34, .150, 0), (-.24, .070, 0), (-.12, .140, 0), (0, .070, 0), (.12, .140, 0), (.24, .070, 0), (.34, .130, 0), (.43, .105, 0)], 8); tube("track", [(-.43, y, .105)] + [(p[0], y - .034, p[1]) for p in Q] + [(.43, y, .105)], .0045, root, paint("sky"), 12)
for i, (j, k) in enumerate(((6, "coral"), (9, "mustard"), (12, "sage"), (30, "rose"), (33, "coral"), (50, "mustard"), (53, "sky"))): p = Q[j]; bm = bmesh.new(); blob(bm, (.034,) * 3, (p[0], y - .034, p[1]), lump=0, sub=2); from_bm(f"bead_{i+1}", bm, root, paint(k), smooth=80)
finish(a, {"02_clock": dict(direction=(-.3, -1, .1), box=((-.46, -.05, .18), (-.14, 0, .5)), lens=75), "03_gears": dict(direction=(.3, -1, .1), box=((-.06, -.05, .2), (.4, 0, .54)), lens=75)}, hero=(-.45, -1, .2))
