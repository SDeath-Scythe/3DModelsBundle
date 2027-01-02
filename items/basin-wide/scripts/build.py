"""A wide, shallow basin that hangs on the wall with free space for knees under it, with a long lever tap. 0.70 m wide, its top 0.80 m above the floor. The back is on y = 0 and the floor is z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from ramp import *

a = args()
root = start("basin-wide")
W_, D_, TOP = .70, .53, .80
china = mat("ceramic_white", "#f3f3f0", .10, coat=.5); m = mat("metal_chrome", "#dfe1e3", .07, metal=1)
d = lambda w, dd, z, back=0, e=3.2, eb=10: dshape(w, dd, z, back, e, eb)
bw, bd, bk = W_ - .13, D_ - .165, -.115
loft("basin", [d(.30, .28, TOP - .150, 0), d(.42, .36, TOP - .146, 0), d(.58, .46, TOP - .105, 0), d(W_ - .03, D_ - .02, TOP - .060), d(W_, D_, TOP - .030), d(W_, D_, TOP - .008), d(W_ - .010, D_ - .006, TOP, -.002), d(W_ - .05, D_ - .03, TOP + .0004, -.012),
    d(bw + .012, bd + .012, TOP - .0005, bk + .006, 3, 4), d(bw, bd, TOP - .006, bk, 3, 4), d(bw - .02, bd - .016, TOP - .030, bk - .008, 2.8, 3.6), d(bw - .10, bd - .07, TOP - .078, bk - .034, 2.5, 3), d(bw - .30, bd - .19, TOP - .096, bk - .085, 2.2, 2.3), d(.050, .050, TOP - .100, bk - .155, 2, 2)], root, china, uv=.5, smooth=60)
yb = bk - .180; lathe("drain", [(0, .0015), (.016, .0015), (.0205, .0020), (.0225, .0005), (.0225, -.003), (0, -.003)], root, m, 32, loc=(0, yb, TOP - .0985))
handrail("trap", [(0, yb, TOP - .140), (0, yb, TOP - .215), (0, -.008, TOP - .215)], root, m, .0160); o = lathe("trap_plate", [(0, 0), (.034, 0), (.034, .003), (.018, .006)], root, m, 32, axis="y"); o.rotation_euler = (0, 0, math.pi); o.location.z = TOP - .215
lathe("tap_body", [(0, 0), (.0260, 0), (.0260, .004), (.0225, .008), (.0215, .100), (.0190, .108), (0, .110)], root, m, 40, loc=(0, -.062, TOP + .0006))
handrail("tap_spout", [(0, -.070, TOP + .070), (0, -.190, TOP + .092), (0, -.196, TOP + .060)], root, m, .0115)
lv = empty("tap_lever", root, (0, -.062, TOP + .112)); lathe("lever_cap", [(0, 0), (.0200, 0), (.0205, .014), (.0180, .019), (0, .020)], root, m, 36, parent=lv); handrail_ = bmesh.new(); bm_tube(handrail_, bend([(0, 0, .010), (0, -.060, .030), (0, -.165, .052)], .02), .0068, 12); from_bm("lever_arm", handrail_, root, m, smooth=60, parent=lv); bm = bmesh.new(); bm_tube(bm, [(.014 * math.cos(t), -.178 + .014 * math.sin(t), .0545 - .004 * math.sin(t)) for t in (2 * math.pi * k / 24 for k in range(24))], .0052, 8, closed=True); from_bm("lever_ring", bm, root, m, smooth=60, parent=lv)
finish(a, {"02_tap": dict(direction=(-.6, -1, .65), box=((-.2, -.3, .74), (.2, 0, .98)), lens=70), "03_under": dict(direction=(-.5, -1, -.25), box=((-.35, -.53, .55), (.35, 0, .82)), lens=60)}, hero=(-.55, -1, .45))
