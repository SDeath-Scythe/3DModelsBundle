"""A brass beer tower with three taps over a steel drip tray. 0.46 m wide, 0.56 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from bar import *
a = args()
root = start("beer-tap")
br, st, bk = brass(), brushed(), black()
box("tray", (.440, .180, .0220), (0, -.055, .0110), root, st, bevel=.004, seg=3); box("tray_well", (.420, .160, .0010), (0, -.055, .0222), root, bk, bevel=0)
bm = bmesh.new()
for i in range(24): bm_box(bm, (.0080, .156, .0030), (-.1978 + .0172 * i, -.055, .0246), .0006, 1)
from_bm("grate", bm, root, steel())
lathe("foot", [(0, .0222), (.052, .0222), (.055, .026), (.053, .032), (.038, .040), (.034, .046), (0, .046)], root, br, 56, loc=(0, .010, .0008)); cyl("column", .0300, .3600, (0, .010, .0460), root, br, 56)
lathe("collar", [(.0300, .340), (.0345, .345), (.0355, .352), (.0345, .359), (.0300, .364), (.0300, .340)], root, br, 48, loc=(0, .010, 0))
rod("beam", .0360, .400, (0, .010, .4300), root, br, 56, bev=.004, axis="x")
for s in (-1, 1): lathe(f"end_{'left' if s < 0 else 'right'}", [(0, 0), (.0300, 0), (.0300, s * .006), (.0160, s * .012), (.0100, s * .020), (.0130, s * .028), (.0100, s * .036), (0, s * .039)], root, br, 36, axis="x", loc=(s * .2002, .010, .4300))
for i, (x, c) in enumerate(((-.13, "#7a1f22"), (0, "#22211f"), (.13, "#2f5d46"))):
    rod(f"shank_{i+1}", .0110, .0420, (x, -.0440, .4300), root, st, 28, axis="y"); cyl(f"nut_{i+1}", .0170, .0120, (x, -.0300, .4300), root, br, 6, bev=.001, axis="y")
    cyl(f"body_{i+1}", .0135, .0480, (x, -.0720, .4060), root, st, 32, bev=.003)
    tube(f"spout_{i+1}", smooth_path([(x, -.0720, .4080), (x, -.0740, .3880), (x, -.0850, .3680), (x, -.0960, .3480), (x, -.0980, .3160)], 6), .0075, root, st, 20)
    pv = empty(f"handle_{i+1}", root, (x, -.0720, .4560)); cyl(f"lever_{i+1}", .0045, .0220, (0, 0, -.0010), root, br, 16, parent=pv)
    loft(f"grip_{i+1}", [[(u, v, z) for u, v in rounded_rect(w, d, min(w, d) * .45, 6)] for w, d, z in ((.0150, .0140, .0206), (.0230, .0180, .0260), (.0300, .0210, .0700), (.0340, .0220, .1000), (.0300, .0200, .1080))], root, mat(f"grip_paint_{i+1}", c, .28, coat=.5), smooth=45, parent=pv)
    cyl(f"badge_{i+1}", .0100, .0016, (0, -.0122, .0860), root, br, 32, bev=.0004, axis="y", parent=pv)
finish(a, {"02_taps": dict(direction=(-.5, -1, .25), box=((-.18, -.12, .32), (.18, .03, .58)), lens=75), "03_tray": dict(direction=(-.4, -1, .9), box=((-.2, -.15, 0), (.2, .03, .06)), lens=75)}, hero=(-.55, -1, .3))
