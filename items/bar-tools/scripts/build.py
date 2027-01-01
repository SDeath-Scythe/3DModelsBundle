"""A rubber bar mat with a measuring cup, a strainer, a long spoon, a muddler and a small knife. 0.45 x 0.3 m."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from bar import *
a = args()
root = start("bar-tools")
bk, st, wd = black(), steel(), walnut(); W, D = .45, .30
prism("mat", rounded_rect(W, D, .014, 6), 0, .0080, root, bk, plane="xy", bevel=.002)
bm = bmesh.new()
for i in range(19):
    for j in range(12): bm_cyl(bm, .0042, .0078, .0120, 8, (-.198 + .022 * i, -.121 + .022 * j, 0), .0008)
from_bm("studs", bm, root, bk, smooth=40); Z = .0121
lathe("measure", [(0, .0400), (.0060, .0400), (.0210, .0004), (.0224, 0), (.0230, .0008), (.0080, .0420), (.0078, .0450), (.0196, .0790), (.0190, .0800), (.0178, .0795), (.0050, .0470), (0, .0470)], root, st, 48, loc=(-.150, .060, Z), smooth=40)
lathe("strainer_plate", [(0, 0), (.0400, 0), (.0410, .0008), (.0400, .0018), (0, .0018)], root, st, 56, loc=(-.030, .055, Z + .0060))
bm = bmesh.new(); P = [( .0385 * math.cos(t), .0385 * math.sin(t)) for t in (2 * math.pi * i / 260 * 1 for i in range(260))]
bm_tube(bm, [(x + .0030 * math.cos(2 * math.pi * 40 * i / 260) * x / .0385, y + .0030 * math.cos(2 * math.pi * 40 * i / 260) * y / .0385, .0030 * math.sin(2 * math.pi * 40 * i / 260)) for i, (x, y) in enumerate(P)], .0007, 6, closed=True); from_bm("strainer_spring", bm, root, st, loc=(-.030, .055, Z + .0040), smooth=50)
box("strainer_handle", (.100, .016, .0020), (.058, .055, Z + .0071), root, st, bevel=.0006)
bm = bmesh.new()
for i in range(12): t = 2 * math.pi * i / 12; bm_cyl(bm, .0035, .0079, .0083, 12, (-.030 + .022 * math.cos(t), .055 + .022 * math.sin(t), Z))
from_bm("strainer_holes", bm, root, bk)
n = 60; bm = bmesh.new()
for q in (0, 1): bm_tube(bm, [(-.150 + .250 * i / n, -.040 + .0016 * math.cos(2 * math.pi * 9 * i / n + q * math.pi), Z + .0042 + .0016 * math.sin(2 * math.pi * 9 * i / n + q * math.pi)) for i in range(n + 1)], .0017, 8)
from_bm("spoon_stem", bm, root, st, smooth=50); lathe("spoon_bowl", [(0, 0), (.0100, .0012), (.0140, .0045), (.0132, .0050), (.0095, .0024), (0, .0014)], root, st, 32, loc=(.112, -.040, Z + .0005)); cyl("spoon_end", .0060, .0030, (-.156, -.040, Z + .0030), root, st, 24, bev=.0006)
P = [(0, 0), (.0150, 0), (.0168, .002), (.0170, .024), (.0140, .034), (.0105, .060), (.0100, .140), (.0120, .165), (.0125, .190), (.0100, .200), (0, .202)]
lathe("muddler", [(r, z) for r, z in P], root, wd, 40, axis="x", loc=(-.095, -.090, Z + .0172), smooth=45)
prism("knife_blade", [(0, 0), (.100, 0), (.118, .012), (.100, .0180), (0, .0180)], -.0007, .0007, root, st, plane="xy", loc=(.060, -.005, Z + .0060)); box("knife_grip", (.090, .019, .0130), (.0140, .0040, Z + .0066), root, wd, bevel=.004, seg=3)
finish(a, {"02_tools": dict(direction=(-.3, -1, 1.1), box=((-.19, -.1, 0), (.1, .1, .09)), lens=75)}, hero=(-.45, -1, .9))
