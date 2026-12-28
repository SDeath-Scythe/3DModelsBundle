"""Bathroom door: orange-brown wood leaf in a wood frame, lever handle with a privacy turn, hinges.
The bedroom side faces the front. The leaf hangs on the pivot "door_leaf" on the hinge line, so it swings in, away from the front."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

LW, LH, LT = .750, 2.050, .044        # leaf
GAP = .003
JAMB = .032                           # frame board thickness
FD = .1214                            # frame depth: trims close onto both faces of a 120 mm wall
ARCH_W, ARCH_T = .070, .014           # flat trim around the frame
HANDLE_Z = 1.02

a = args()
root = start("bathroom-door")
wood = mat("wood_orange", "#ffffff", .38, tex="wood_orange.jpg", normal="wood_orange_n.jpg", nstr=.3)
framew = mat("wood_orange_frame", "#d8c4b4", .40, tex="wood_orange.jpg", normal="wood_orange_n.jpg", nstr=.3)
steel = mat("metal_satin", "#c4c4c2", .30, metal=1)
dark = mat("plastic_black", "#1c1b1b", .35)
seal = mat("rubber_seal", "#3a332c", .8)

OW, OH = LW + 2 * GAP, LH + GAP + .006            # clear opening between the frame boards
LZ = .006                                         # gap under the leaf
YB = FD / 2                                       # far face of the frame: the leaf sits there and opens away from the front
YL = YB - .012 - LT                               # front face of the leaf

# --- frame boards, stops and trim
for sx, s in ((-1, "left"), (1, "right")):
    box(f"frame_jamb_{s}", (JAMB, FD, OH), (sx * (OW / 2 + JAMB / 2), 0, OH / 2), root, framew, bevel=.0015, grain="z")
    box(f"frame_stop_{s}", (.012, .034, OH - .0125), (sx * (OW / 2 - .0062), YL - .003 - .017, (OH - .0125) / 2), root, framew, bevel=.0015, grain="z")
    box(f"frame_seal_{s}", (.007, .003, OH - .02), (sx * (OW / 2 - .0070), YL - .0012, (OH - .02) / 2), root, seal, bevel=0)
    for y, n in ((-YB - ARCH_T / 2 - .0003, "front"), (YB + ARCH_T / 2 + .0003, "back")):
        box(f"trim_{n}_{s}", (ARCH_W, ARCH_T, OH + .006), (sx * (OW / 2 + .006 + ARCH_W / 2), y, (OH + .006) / 2), root, framew, bevel=.003, seg=3, grain="z")
box("frame_head", (OW + 2 * JAMB, FD, JAMB), (0, 0, OH + JAMB / 2 + .0002), root, framew, bevel=.0015, grain="x")
box("frame_stop_head", (OW - .001, .034, .012), (0, YL - .003 - .017, OH - .0062), root, framew, bevel=.0015, grain="x")
for y, n in ((-YB - ARCH_T / 2 - .0003, "front"), (YB + ARCH_T / 2 + .0003, "back")):
    box(f"trim_{n}_head", (OW + .012 + 2 * ARCH_W, ARCH_T, ARCH_W), (0, y, OH + .0064 + ARCH_W / 2), root, framew, bevel=.003, seg=3, grain="x")

# --- leaf: hinge line on the left, at the far face
HX, HY = -OW / 2 + .001, YB - .012 + .0065
pv = empty("door_leaf", root, (HX, HY, 0))
X0 = GAP - .001                                   # leaf edge from the pivot
def L(x, y, z): return (X0 + x, y - LT - .0065, LZ + z)
# flush leaf with a solid lipping all round
box("leaf_panel", (LW - .024, LT, LH - .024), L(LW / 2, LT / 2, LH / 2), root, wood, bevel=.0006, grain="z", parent=pv)
for x, s in ((.006, "hinge"), (LW - .006, "lock")):
    box(f"leaf_edge_{s}", (.0116, LT, LH), L(x, LT / 2, LH / 2), root, framew, bevel=.0015, grain="z", parent=pv)
for z, s in ((.006, "bottom"), (LH - .006, "top")):
    box(f"leaf_edge_{s}", (LW - .0244, LT, .0116), L(LW / 2, LT / 2, z), root, framew, bevel=.0015, grain="x", parent=pv)
# hinges: a leaf plate and a knuckle on the hinge line
for i, z in enumerate((.22, 1.02, 1.83)):
    bm = bmesh.new()
    for k in range(5):
        bm_cyl(bm, .0062, z - .05 + k * .02 + .0004, z - .05 + (k + 1) * .02 - .0004, 18, bev=.0008)
    for zz in (z - .0545, z + .0505):
        bm_cyl(bm, .0048, zz, zz + .004, 14, bev=.001)
    from_bm(f"hinge_{i+1}", bm, root, steel, loc=(0, 0, LZ), parent=pv)

# lever sets on both faces, bedroom and bathroom side
hx = LW - .062
for side, y, sg in (("bedroom", 0, -1), ("bathroom", LT, 1)):
    for part, z in (("lever", HANDLE_Z), ("lock", HANDLE_Z - .075)):
        lathe(f"{part}_rose_{side}", [(0, sg * .0003), (.0255, sg * .0003), (.0260, sg * .0015), (.0255, sg * .0070), (.0235, sg * .0085), (0, sg * .0085)], root, steel, 40, axis="y", loc=L(hx, y, z), parent=pv)
    face = y + sg * .0087
    cyl(f"lever_neck_{side}", .0095, sg * .036, L(hx, face, HANDLE_Z), root, steel, 24, axis="y", parent=pv)
    bm = bmesh.new()
    pts = smooth_path([(0, sg * -.012, 0), (-.004, sg * .002, 0), (-.022, sg * .010, 0), (-.060, sg * .011, 0), (-.120, sg * .009, -.001)], 6)
    bm_tube(bm, pts, [.0095] * 16 + [.0088] * (len(pts) - 17) + [.0080], 16)
    from_bm(f"lever_{side}", bm, root, steel, loc=L(hx, face + sg * .036, HANDLE_Z), smooth=60, parent=pv)
lathe("lock_release", [(0, -.0087), (.0070, -.0087), (.0070, -.0110), (.0060, -.0120), (0, -.0120)], root, steel, 24, axis="y", loc=L(hx, 0, HANDLE_Z - .075), parent=pv)
box("lock_release_slot", (.0085, .0006, .0016), L(hx, -.0124, HANDLE_Z - .075), root, dark, bevel=0, parent=pv)
prism("thumb_turn", rounded_rect(.011, .034, .005, 5), .0087, .0235, root, steel, bevel=.0015, loc=L(hx, LT, HANDLE_Z - .075), smooth=40, parent=pv)
# latch plate in the edge of the leaf
box("latch_plate", (.0016, .024, .160), L(LW + .0010, LT / 2, HANDLE_Z - .03), root, steel, bevel=.0005, parent=pv)
# threshold strip on the floor
prism("threshold", [(-.045, 0), (.045, 0), (.034, .0045), (-.034, .0045)], -OW / 2 + .001, OW / 2 - .001, root, steel, plane="yz", bevel=.0006, loc=(0, YB - .04, 0))

finish(a, {
    "02_closeup_lock": dict(direction=(-.55, -1, .25), box=((.17, -.06, .86), (.39, 0, 1.12)), lens=80),
    "03_hinge_corner": dict(direction=(-.45, 1, -.12), box=((-.49, 0, 1.72), (-.05, .08, 2.16)), lens=75),
}, hero=(-.55, -1, .16))
