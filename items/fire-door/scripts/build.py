"""Fire door for the stairs: a grey steel leaf in a steel frame, with a tall narrow window, a push bar on one side, a lever on the other and a closer on top.
The side you push faces the front. It fits the opening of the wall section with a door. The leaf hangs on the pivot "door_leaf" and swings away from the front."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
LW, LH, LT = .900, 2.050, .054
GAP, JAMB, FD = .003, .032, .1214
a = args()
root = start("fire-door")
paint = mat("paint_steel_grey", "#8e969c", .42, coat=.15)
framem = mat("paint_steel_dark", "#5b6268", .42, coat=.15)
steel = mat("metal_satin", "#c4c4c2", .30, metal=1)
bar = mat("paint_red", "#b3262a", .38, coat=.2)
glass = mat("glass_wired", "#c8d6d6", .06, trans=.85, alpha=.35)
seal = mat("rubber_seal", "#3a332c", .8)
OW, OH, LZ = LW + 2 * GAP, LH + GAP + .006, .006
YB = FD / 2; YL = YB - .012 - LT
for sx, s in ((-1, "left"), (1, "right")):
    box(f"frame_jamb_{s}", (JAMB, FD, OH), (sx * (OW / 2 + JAMB / 2), 0, OH / 2), root, framem, bevel=.002)
    box(f"frame_stop_{s}", (.012, .030, OH - .0125), (sx * (OW / 2 - .0062), YL - .003 - .015, (OH - .0125) / 2), root, framem, bevel=.0015)
    box(f"frame_seal_{s}", (.007, .003, OH - .02), (sx * (OW / 2 - .0070), YL - .0012, (OH - .02) / 2), root, seal, bevel=0)
    for y, n in ((-YB - .0063, "front"), (YB + .0063, "back")): box(f"trim_{n}_{s}", (.058, .012, OH + .006), (sx * (OW / 2 + .006 + .029), y, (OH + .006) / 2), root, framem, bevel=.003, seg=3)
box("frame_head", (OW + 2 * JAMB, FD, JAMB), (0, 0, OH + JAMB / 2 + .0002), root, framem, bevel=.002)
box("frame_seal_head", (OW - .022, .003, .007), (0, YL - .0012, OH - .0070), root, seal, bevel=0)
box("frame_stop_head", (OW - .001, .030, .012), (0, YL - .003 - .015, OH - .0062), root, framem, bevel=.0015)
for y, n in ((-YB - .0063, "front"), (YB + .0063, "back")): box(f"trim_{n}_head", (OW + .012 + .116, .012, .058), (0, y, OH + .0064 + .029), root, framem, bevel=.003, seg=3)
HX, HY = -OW / 2 + .001, YB - .012 + .0065
pv = empty("door_leaf", root, (HX, HY, 0)); X0 = GAP - .001
L = lambda x, y, z: (X0 + x, y - LT - .0065, LZ + z)
GX, GZ0, GZ1, GW = .665, 1.12, 1.86, .150            # the window
slab("leaf", (0, GX - GW / 2, GX + GW / 2, LW), (0, GZ0, GZ1, LH), 0, LT, root, paint, holes=[(1, 1)], bevel=.0025, seg=3, loc=L(0, 0, 0), parent=pv)
for y0, y1, n in ((-.007, .0005, "front"), (LT - .0005, LT + .007, "back")):
    slab(f"window_frame_{n}", (GX - GW / 2 - .022, GX - GW / 2 + .004, GX + GW / 2 - .004, GX + GW / 2 + .022), (GZ0 - .022, GZ0 + .004, GZ1 - .004, GZ1 + .022), y0, y1, root, framem, holes=[(1, 1)], bevel=.002, loc=L(0, 0, 0), parent=pv)
box("window_glass", (GW - .0004, .008, GZ1 - GZ0 - .0004), L(GX, LT / 2, (GZ0 + GZ1) / 2), root, glass, bevel=0, parent=pv)
# push bar on the front, lever on the far side
for x in (.110, LW - .110):
    prism(f"bar_block_{'left' if x < .4 else 'right'}", rounded_rect(.060, .130, .010, 5), -.0520, -.0002, root, framem, bevel=.004, seg=3, loc=L(x, 0, 1.0), parent=pv)
prism("push_bar", rounded_rect(.030, .046, .012, 6), .1405, LW - .1405, root, bar, plane="yz", bevel=.001, loc=L(0, -.036, 1.0), parent=pv)
prism("lock_plate", rounded_rect(.056, .200, .010, 6), .0002, .0100, root, steel, bevel=.002, loc=L(LW - .062, LT, 1.02), smooth=40, parent=pv)
cyl("lever_neck", .0100, .036, L(LW - .062, LT + .0100, 1.02), root, steel, 24, axis="y", parent=pv)
bm = bmesh.new(); pts = smooth_path([(0, -.010, 0), (-.004, .002, 0), (-.022, .010, 0), (-.060, .011, 0), (-.124, .009, 0)], 6); bm_tube(bm, pts, .0092, 16); from_bm("lever", bm, root, steel, loc=L(LW - .062, LT + .046, 1.02), smooth=60, parent=pv)
for i, z in enumerate((.22, 1.02, 1.83)):
    bm = bmesh.new()
    for k in range(5): bm_cyl(bm, .0062, z - .05 + k * .02 + .0004, z - .05 + (k + 1) * .02 - .0004, 18, bev=.0008)
    from_bm(f"hinge_{i+1}", bm, root, steel, loc=(0, 0, LZ), parent=pv)
prism("kick_plate", rounded_rect(LW - .06, .200, .006, 4), -.0016, -.0002, root, steel, bevel=.0005, loc=L(LW / 2, 0, .135), parent=pv)
# door closer: the box is on the leaf, the arm folds up to the frame
prism("closer_box", rounded_rect(.230, .056, .008, 5), .0002, .0440, root, steel, bevel=.003, seg=3, loc=L(.190, LT, LH - .060), parent=pv)
cyl("closer_spindle", .0110, .034, L(.250, LT + .022, LH - .0325), root, steel, 24, bev=.0015, parent=pv)
prism("closer_arm", [(.241, LT + .013), (.549, LT + .027), (.549, LT + .045), (.241, LT + .031)], LH - .012, LH - .006, root, steel, plane="xy", bevel=.0015, loc=L(0, 0, 0), parent=pv)
cyl("closer_pin", .0060, .019, L(.540, LT + .036, LH - .007), root, steel, 20, parent=pv)
box("closer_rail", (.420, .022, .024), (HX + X0 + .420, YB + .0230, OH + .0230), root, steel, bevel=.003)
prism("threshold", [(-.045, 0), (.045, 0), (.034, .0045), (-.034, .0045)], -OW / 2 + .001, OW / 2 - .001, root, steel, plane="yz", bevel=.0006, loc=(0, YB - .04, 0))
finish(a, {
    "02_closeup_bar": dict(direction=(-.55, -1, .3), box=((.05, -.10, .80), (.50, 0, 1.35)), lens=75),
    "03_far_side": dict(direction=(.6, 1, .15), box=((-.53, 0, 0), (.53, .1, 2.14)), lens=60),
}, hero=(-.55, -1, .16))
