"""The staff and delivery door on the outside of a building: a dark granite section 1.2 m wide and 3.4 m high with a grey steel door, a small canopy and a lamp under it. The stone face is on y = 0.
The leaf hangs on the pivot "door_leaf" and opens outwards, over the landing."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *
W, H, K, J = 1.20, 3.40, .025, .006
OW, OH = .960, 2.120
a = args()
root = start("service-entrance")
s = granite(); steel = mat("metal_satin", "#c4c4c2", .30, metal=1)
paint = mat("paint_steel_grey", "#7f888e", .42, coat=.15); framem = mat("paint_steel_dark", "#4d545a", .42, coat=.15)
glow = mat("lamp_glass", "#fff3dc", .35, emit="#ffe2b0", estr=1.2)
# stone all round the door, in the courses of the plain granite section
slab("backing", (-W / 2, -OW / 2, OW / 2, W / 2), (0, OH, H), K - .002, T, root, dark(), holes=[(1, 0)], bevel=0)
zs = [0, .85, 1.70, 2.55, H]; n = 0
def stone(x0, x1, z0, z1):
    global n; n += 1
    o = box(f"slab_{n}", (x1 - x0 - J, K, z1 - z0 - J), ((x0 + x1) / 2, K / 2, (z0 + z1) / 2), root, s, bevel=.002)
    for l in o.data.uv_layers[0].data: l.uv = (l.uv[0] + .31 * n, l.uv[1] + .57 * n)
for z0, z1 in zip(zs[:2], zs[1:3]): stone(-W / 2, -OW / 2 + J / 2, z0, z1); stone(OW / 2 - J / 2, W / 2, z0, z1)
stone(-W / 2, -OW / 2 + J / 2, 1.70, OH - J / 2); stone(OW / 2 - J / 2, W / 2, 1.70, OH - J / 2); stone(-W / 2, W / 2, OH - J / 2, 2.55); stone(-W / 2, W / 2, 2.55, H)
# frame, set back in the stone
Y, B = .060, .045
for k, side in ((-1, "left"), (1, "right")): box(f"frame_{side}", (B, .110, OH), (k * (OW / 2 - B / 2), Y + .055, OH / 2), root, framem, bevel=.002)
box("frame_head", (OW - 2 * B + .001, .110, B), (0, Y + .055, OH - B / 2), root, framem, bevel=.002)
LW, LH, LT = OW - 2 * B - .006, OH - B - .012, .050
pv = empty("door_leaf", root, (-LW / 2 - .001, Y + .008, 0)); L = lambda x, y, z: (.001 + x, y, .008 + z)       # the hinge is on the outside, so the door opens over the landing
for k, side in ((-1, "left"), (1, "right")): box(f"stop_{side}", (.014, .034, OH - B - .0145), (k * (OW / 2 - B - .0068), Y + .008 + LT + .0035 + .017, (OH - B - .0145) / 2 + .0062), root, framem, bevel=.0015)
box("stop_head", (OW - 2 * B - .001, .034, .014), (0, Y + .008 + LT + .0035 + .017, OH - B - .0068), root, framem, bevel=.0015)
VZ, holes, z = [0], [], .22                            # air slots low in the leaf
for k in range(6): VZ += [z + .034 * k, z + .034 * k + .016]; holes.append((1, len(VZ) - 2))
VZ.append(LH)
slab("leaf", (0, .16, LW - .16, LW), VZ, 0, LT, root, paint, holes=holes, bevel=0, loc=L(0, 0, 0), parent=pv, grain="z")
box("leaf_core", (LW - .31, .006, .24), L(LW / 2, LT / 2, .31), root, dark(), bevel=0, parent=pv)
prism("kick_plate", rounded_rect(LW - .06, .150, .006, 4), -.0018, -.0002, root, steel, bevel=.0005, loc=L(LW / 2, 0, .105), parent=pv)
prism("lock_plate", rounded_rect(.056, .240, .010, 6), -.0080, -.0002, root, steel, bevel=.002, loc=L(LW - .062, 0, 1.02), parent=pv)
tube("pull", [(LW - .061, -.0080, .960), (LW - .061, -.052, .975), (LW - .061, -.056, 1.030), (LW - .061, -.052, 1.085), (LW - .061, -.0080, 1.100)], .0085, root, steel, 14, parent=pv)
rod("lock", .0110, .0040, L(LW - .062, -.0099, 1.121), root, framem, 24, axis="y", parent=pv)
for i, z in enumerate((.25, 1.02, 1.80)): rod(f"hinge_{i+1}", .0090, .110, (-.002, .001, z), root, steel, 18, bev=.001, parent=pv)
prism("sill", [(-.004, 0), (.200, 0), (.200, .006), (.010, .006), (-.004, .002)], -OW / 2 + B, OW / 2 - B, root, steel, plane="yz", loc=(0, Y - .02, 0))
# canopy and lamp
CZ = 2.330
prism("canopy", [(.0006, CZ + .060), (.0006, CZ), (-.700, CZ + .012), (-.700, CZ + .048)], -W / 2 + .02, W / 2 - .02, root, dark(), plane="yz", bevel=.003)
for k, side in ((-1, "left"), (1, "right")): tube(f"canopy_rod_{side}", [(k * .50, .004, 2.900), (k * .50, -.300, 2.6485), (k * .50, -.610, 2.3790)], .0070, root, bronze(), 12); rod(f"canopy_rose_{side}", .024, .010, (k * .50, -.0052, 2.897), root, bronze(), 24, bev=.002, axis="y")
for k, side in ((-1, "left"), (1, "right")): rod(f"canopy_foot_{side}", .020, .008, (k * .50, -.608, CZ + .0535), root, bronze(), 20, bev=.001)
prism("lamp_base", rounded_rect(.300, .090, .020, 6), CZ - .022, CZ + .004, root, framem, plane="xy", loc=(0, -.20, 0))
prism("lamp_glass", rounded_rect(.280, .070, .016, 6), CZ - .044, CZ - .0215, root, glow, plane="xy", bevel=.006, seg=3, loc=(0, -.20, 0))
finish(a, {
    "02_closeup_door": dict(direction=(-.55, -1, .2), box=((-.1, -.1, .75), (.48, .1, 1.35)), lens=65),
    "03_closeup_canopy": dict(direction=(-.7, -1, -.25), box=((-.6, -.7, 2.1), (.6, 0, 2.95)), lens=60),
}, hero=(-.60, -1, .16))
