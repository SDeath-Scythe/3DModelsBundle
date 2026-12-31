"""Double door for a hall: two walnut leaves with slim brass lines and tall brass pull bars, in a walnut frame. It fits the wide wall section for a double door.
The leaves hang on the pivots "door_leaf_left" and "door_leaf_right" and swing away from the front."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
LW, LH, LT, GAP, JAMB, FD = .805, 2.050, .050, .003, .032, .1214
a = args()
root = start("hall-door")
wood = mat("wood_walnut", "#ffffff", .36, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.3, coat=.2)
framew = mat("wood_walnut_frame", "#cdbfb4", .40, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.3)
seal = mat("rubber_black", "#1d1c1b", .8); brass = mat("brass_brushed", "#c8a45c", .28, metal=1)
OW, OH, LZ = 2 * LW + 3 * GAP, LH + GAP + .006, .006
YB = FD / 2; YL = YB - .012 - LT
for sx, s in ((-1, "left"), (1, "right")):
    box(f"frame_jamb_{s}", (JAMB, FD, OH), (sx * (OW / 2 + JAMB / 2), 0, OH / 2), root, framew, bevel=.0015, grain="z")
    box(f"frame_stop_{s}", (.012, .034, OH - .0125), (sx * (OW / 2 - .0062), YL - .003 - .017, (OH - .0125) / 2), root, framew, bevel=.0015, grain="z")
    for y, n in ((-YB - .0083, "front"), (YB + .0083, "back")): box(f"trim_{n}_{s}", (.080, .016, OH + .006), (sx * (OW / 2 + .006 + .040), y, (OH + .006) / 2), root, framew, bevel=.004, seg=3, grain="z")
box("frame_head", (OW + 2 * JAMB, FD, JAMB), (0, 0, OH + JAMB / 2 + .0002), root, framew, bevel=.0015, grain="x")
box("frame_stop_head", (OW - .001, .034, .012), (0, YL - .003 - .017, OH - .0062), root, framew, bevel=.0015, grain="x")
for y, n in ((-YB - .0083, "front"), (YB + .0083, "back")): box(f"trim_{n}_head", (OW + .012 + .160, .016, .080), (0, y, OH + .0064 + .040), root, framew, bevel=.004, seg=3, grain="x")
HY = YB - .012 + .0065
for sg, s in ((1, "left"), (-1, "right")):               # sg: which way the leaf runs from its hinge
    pv = empty(f"door_leaf_{s}", root, (-sg * (OW / 2 - .001), HY, 0)); X0 = GAP - .001
    L = lambda x, y, z: (sg * (X0 + x), y - LT - .0065, LZ + z)
    # three fields with a 6 mm groove between them; a brass line lies in each groove
    zs = [0, .70, 1.40, LH]
    box("core_" + s, (LW - .002, LT - .012, LH - .002), L(LW / 2, LT / 2, LH / 2), root, framew, bevel=0, grain="z", parent=pv)
    for k, (z0, z1) in enumerate(zip(zs, zs[1:])):
        a0, a1 = z0 + (.003 if k else 0), z1 - (.003 if k < 2 else 0)
        o = box(f"field_{s}_{k+1}", (LW, LT, a1 - a0), L(LW / 2, LT / 2, (a0 + a1) / 2), root, wood, bevel=.0015, grain="z", parent=pv)
        for l in o.data.uv_layers[0].data: l.uv = (l.uv[0] + .23 * k + (.41 if sg < 0 else 0), l.uv[1] + .37 * k)
    for k, z in enumerate(zs[1:-1]): box(f"line_{s}_{k+1}", (LW - .001, LT - .003, .0056), L(LW / 2, LT / 2, z), root, brass, bevel=0, parent=pv)
    box("seal_" + s, (.0015, .010, LH - .004), L(LW + .0007, LT / 2, LH / 2), root, seal, bevel=0, parent=pv)              # rubber, so no light comes through between the leaves
    for i, z in enumerate((.22, 1.02, 1.83)):
        bm = bmesh.new()
        for k in range(5): bm_cyl(bm, .0062, z - .05 + k * .02 + .0004, z - .05 + (k + 1) * .02 - .0004, 18, bev=.0008)
        from_bm(f"hinge_{s}_{i+1}", bm, root, brass, loc=(0, 0, LZ), parent=pv)
    for side, y, d in (("front", 0, -1), ("back", LT, 1)):
        x = LW - .075
        tube(f"pull_{s}_{side}", [(sg * (X0 + x), y - LT - .0065 + d * .052, LZ + z) for z in (.62, 1.05, 1.48)], .0125, root, brass, 24, parent=pv)
        for z, n in ((.74, "low"), (1.36, "high")):
            rod(f"pull_post_{s}_{side}_{n}", .0085, .0418, L(x, y + d * .0211, z), root, brass, 20, axis="y", parent=pv)
            rod(f"pull_rose_{s}_{side}_{n}", .0190, .0050, L(x, y + d * .0027, z), root, brass, 28, bev=.001, axis="y", parent=pv)
prism("threshold", [(-.045, 0), (.045, 0), (.034, .0045), (-.034, .0045)], -OW / 2 + .001, OW / 2 - .001, root, brass, plane="yz", bevel=.0006, loc=(0, YB - .04, 0))
finish(a, {
    "02_closeup_pulls": dict(direction=(-.55, -1, .25), box=((-.30, -.15, .6), (.30, 0, 1.5)), lens=70),
    "03_far_side": dict(direction=(.6, 1, .15), box=((-.93, 0, 0), (.93, .1, 2.16)), lens=60),
}, hero=(-.55, -1, .16))
