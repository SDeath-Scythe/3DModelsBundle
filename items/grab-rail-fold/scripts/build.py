"""A white support rail beside a toilet that folds up against the wall, 0.75 m long, with a paper roll holder place left free. The back is on y = 0; it turns on `arm`."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from ramp import *

a = args()
root = start("grab-rail-fold")
w, m = mat("rail_white", "#f4f4f1", .30, coat=.3), steel()
box("wall_plate", (.105, .008, .260), (0, -.004, 0), root, m, .003)
for i, s in enumerate((-1, 1), 1): box(f"cheek_{i}", (.006, .062, .120), (s * .036, -.039, .040), root, m, .002)
p = empty("arm", root, (0, -.045, .065)); bm = bmesh.new(); bm_tube(bm, bend([(0, .010, 0), (0, -.705, 0), (0, -.705, -.130), (0, .020, -.130)], .062), .0160, 16); from_bm("arm_loop", bm, root, w, smooth=60, parent=p)
rod("axle", .0080, .086, (0, 0, 0), root, m, 20, .001, axis="x", parent=p); rod("stop", .0120, .064, (0, .018, -.130), root, m, 20, .001, axis="x", parent=p)
finish(a, {"02_hinge": dict(direction=(-.8, -1, .4), box=((-.06, -.14, -.13), (.06, 0, .13)), lens=70)}, hero=(-1, -.8, .35))
