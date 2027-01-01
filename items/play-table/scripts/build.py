"""A low round table for children with a shallow tray of crayons and paper. 0.9 m wide, 0.5 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from play import *
a = args()
root = start("play-table")
wd, cr = wood(), paint("cream"); R_, H = .45, .50
lathe("top", [(0, H - .026), (R_ - .008, H - .026), (R_, H - .018), (R_, H - .008), (R_ - .008, H), (0, H)], root, cr, 96, smooth=50); lathe("edge", [(R_ + .0002, H - .022), (R_ + .0060, H - .019), (R_ + .0060, H - .007), (R_ + .0002, H - .004), (R_ + .0002, H - .022)], root, wd, 96)
for i in range(4): t = math.pi / 4 + math.pi / 2 * i; c, s = math.cos(t), math.sin(t); tube(f"leg_{i+1}", [(.400 * c, .400 * s, .0120), (.300 * c, .300 * s, H - .0300)], .021, root, wd, 20); lathe(f"foot_{i+1}", [(0, 0), (.024, 0), (.026, .004), (.024, .014), (0, .014)], root, paint("coral"), 24, loc=(.402 * c, .402 * s, 0))
lathe("rail", [(.300, 0), (.320, 0), (.320, .034), (.300, .034), (.300, 0)], root, wd, 72, loc=(0, 0, H - .0604))
pp = mat("paper_white", "#fbfaf5", .85); r = random.Random(4); ks = ("coral", "mustard", "sage", "sky", "rose")
for i, (x, y, q) in enumerate(((-.17, -.16, 12), (.15, -.20, -15), (.02, .20, 190))):
    o = box(f"paper_{i+1}", (.210, .148, .0006), (0, 0, 0), root, pp, bevel=0); o.location = (x, y, H + .0005); o.rotation_euler = (0, 0, math.radians(q)); M = Matrix.Translation((x, y, H + .0010)) @ Matrix.Rotation(math.radians(q), 4, "Z")
    for j in range(3):                                                 # a child's drawing in wax lines
        if i == 0: P = [[(-.05 + .035 * math.cos(t), .02 + .035 * math.sin(t)) for t in (.35 * k for k in range(20))], [(.02, -.045), (.02, .01), (.055, .04), (.09, .01), (.09, -.045), (.02, -.045)], [(-.095, -.055), (0, -.050), (.095, -.056)]][j]
        elif i == 1: P = [[(-.09 + .012 * k, .03 * math.sin(k * 1.1) + .025) for k in range(15)], [(-.09 + .012 * k, .03 * math.sin(k * 1.1)) for k in range(15)], [(-.09 + .012 * k, .03 * math.sin(k * 1.1) - .025) for k in range(15)]][j]
        else: P = [[(.045 * math.sin(t) ** 3, .038 * math.cos(t) - .014 * math.cos(2 * t) - .006 * math.cos(3 * t)) for t in (.33 * k for k in range(20))], [(-.08, -.05), (-.07, .0)], [(.07, -.05), (.08, .01)]][j]
        tube(f"drawing_{i+1}_{j+1}", [tuple(M @ Vector((p[0], p[1], 0))) for p in smooth_path([(u, v, 0) for u, v in P], 3)], .0024, root, paint(ks[(i * 2 + j) % 5]), 6)
lathe("cup", [(0, 0), (.032, 0), (.036, .004), (.038, .080), (.0355, .0815), (.0335, .079), (.0320, .006), (0, .006)], root, paint("sky"), 44, loc=(.02, .01, H + .0004))
for i in range(8): t = 2 * math.pi * i / 8; k = ks[i % 5]; p0 = Vector((.02 + .012 * math.cos(t + 2.6), .01 + .012 * math.sin(t + 2.6), H + .0120)); d = Vector((.19 * math.cos(t), .19 * math.sin(t), 1)).normalized(); h = .105 + .012 * (i % 3); tube(f"crayon_{i+1}", [p0, p0 + d * h], .0052, root, paint(k), 10); q = p0 + d * h; bm = bmesh.new(); bm_cone_ = bmesh.ops.create_cone(bm, cap_ends=True, segments=10, radius1=.0046, radius2=.0014, depth=.011, matrix=Matrix.Translation(q + d * .0056) @ d.to_track_quat("Z", "Y").to_matrix().to_4x4()); from_bm(f"crayon_tip_{i+1}", bm, root, paint(k), smooth=50)
for i, (x, y, q) in enumerate(((-.05, -.05, 40), (.27, -.04, 100), (-.26, .06, -30))): w = .045; c, s = math.cos(math.radians(q)), math.sin(math.radians(q)); tube(f"loose_crayon_{i+1}", [(x - w * c, y - w * s, H + .0057), (x + w * c, y + w * s, H + .0057)], .0052, root, paint(ks[i]), 10)
finish(a, {"02_top": dict(direction=(-.3, -1, 1.2), box=((-.35, -.35, .5), (.35, .35, .6)), lens=60)}, hero=(-.5, -1, .6))
