"""A folding wheelchair with a dark blue seat, push rims, turning front wheels and foot rests. It faces the front."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from ramp import *

a = args()
root = start("wheelchair")
SX, RW = .225, .300                                                # half the width of the frame, radius of a big wheel
m, blk = steel(), mat("plastic_black", "#1b1d20", .5); cloth = mat("seat_blue", "#2b4260", .85, normal="weave_n.jpg", nstr=.5, sheen=.2); tyre = mat("rubber_dark", "#26282a", .75); grey = mat("plastic_grey", "#6e747a", .5)
for s, n in ((-1, "left"), (1, "right")):
    x = s * SX
    handrail(f"frame_{n}", [(x, .215, .915), (x, .150, .900), (x, .150, .120), (x, -.250, .120)], root, m, .0125); handrail(f"frame_seat_{n}", [(x, .150, .480), (x, -.235, .490), (x, -.300, .130)], root, m, .0125)
    handrail(f"arm_frame_{n}", [(x + s * .004, .150, .700), (x + s * .004, -.150, .700), (x + s * .004, -.200, .490)], root, m, .0110); box(f"arm_pad_{n}", (.046, .290, .030), (x + s * .004, -.010, .724), root, blk, .010, 3)
    box(f"side_panel_{n}", (.004, .270, .170), (x + s * .0055, .000, .600), root, cloth, .001); rod(f"grip_{n}", .0170, .110, (x, .240, .917), root, blk, 20, .004, axis="y")
    # big wheel with a push rim and spokes
    w = empty(f"wheel_{n}", root, (x + s * .055, .110, RW))
    bm = bmesh.new(); bm_tube(bm, [(0, (RW - .013) * math.cos(t), (RW - .013) * math.sin(t)) for t in (2 * math.pi * k / 56 for k in range(56))], .0130, 10, closed=True); from_bm(f"tyre_{n}", bm, root, tyre, parent=w, smooth=60)
    bm = bmesh.new(); bm_tube(bm, [(0, (RW - .030) * math.cos(t), (RW - .030) * math.sin(t)) for t in (2 * math.pi * k / 56 for k in range(56))], .0075, 8, closed=True)
    for k in range(24):
        t = 2 * math.pi * k / 24; e = s * (.018 if k % 2 else -.018); bm_tube(bm, [Vector((e, .022 * math.cos(t + .9 * (-1) ** (k // 2)), .022 * math.sin(t + .9 * (-1) ** (k // 2)))), Vector((0, (RW - .034) * math.cos(t), (RW - .034) * math.sin(t)))], .0011, 4)
    from_bm(f"rim_{n}", bm, root, m, parent=w, smooth=60)
    bm = bmesh.new(); bm_tube(bm, [(s * .030, .252 * math.cos(t), .252 * math.sin(t)) for t in (2 * math.pi * k / 56 for k in range(56))], .0085, 10, closed=True)
    for k in range(6): t = 2 * math.pi * k / 6; bm_tube(bm, [(s * .030, .252 * math.cos(t), .252 * math.sin(t)), (0, .268 * math.cos(t), .268 * math.sin(t))], .004, 6)
    from_bm(f"push_rim_{n}", bm, root, m, parent=w, smooth=60); rod(f"hub_{n}", .0240, .060, (0, 0, 0), root, m, 24, .004, axis="x", parent=w)
    # front wheel in its fork
    rod(f"caster_{n}", .0750, .026, (x, -.235, .0750), root, tyre, 32, .006, axis="x"); rod(f"caster_hub_{n}", .0500, .030, (x, -.235, .0750), root, grey, 28, .004, axis="x")
    for k, e in ((1, -.0185), (2, .0185)): box(f"fork_{n}_{k}", (.005, .030, .105), (x + e, -.232, .112), root, m, .0015)
    box(f"fork_top_{n}", (.042, .034, .008), (x, -.232, .1655), root, m, .002); rod(f"fork_stem_{n}", .0120, .060, (x, -.232, .195), root, m, 16)
    # foot rest
    handrail(f"foot_tube_{n}", [(x, -.300, .470), (x, -.380, .440), (x, -.450, .130)], root, m, .0110); box(f"foot_plate_{n}", (.165, .125, .012), (x - s * .085, -.478, .120), root, blk, .004)
    rod(f"brake_{n}", .0060, .130, (x + s * .020, -.100, .545), root, blk, 12)
bm = bmesh.new()
for s in (-1, 1): bm_tube(bm, [(-SX, s * .012 - .05, .135 if s > 0 else .470), (SX, s * .012 - .05, .470 if s > 0 else .135)], .0105, 12)
from_bm("cross_bars", bm, root, m, smooth=60)
N = 14; sag = lambda u: -.022 * (1 - u * u)
loft("seat", [[Vector((u * (SX + .006), y, .498 + .012 * (y < -.1) + sag(u) + e)) for y, e in ((-.235, -.0005), (-.120, -.0012), (0, -.0008), (.140, 0), (.140, .012), (0, .0128), (-.120, .0130), (-.235, .0116))] for u in (2 * k / N - 1 for k in range(N + 1))], root, cloth, uv=.3, smooth=50)
loft("back", [[Vector((u * (SX + .006), .150 + .030 * (1 - u * u) + e, z)) for z, e in ((.560, 0), (.700, 0), (.870, 0), (.870, .012), (.700, .012), (.560, .012))] for u in (2 * k / N - 1 for k in range(N + 1))], root, cloth, uv=.3, smooth=50)
finish(a, {"02_wheel": dict(direction=(-1, -.5, .3), box=((-.3, -.2, 0), (-.2, .42, .62)), lens=65), "03_seat": dict(direction=(-.4, -1, .9), box=((-.25, -.25, .45), (.25, .2, .95)), lens=65)}, hero=(-.8, -1, .45))
