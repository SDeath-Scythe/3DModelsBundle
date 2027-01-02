"""A fold-down seat for a shower, white slats on a steel frame with two legs. It folds up against the wall on `seat`. The back is on y = 0 and the seat is 0.48 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from ramp import *

a = args()
root = start("shower-seat")
w, m, rub = mat("plastic_white", "#f3f3ef", .35, coat=.2), steel(), mat("rubber_dark", "#26282a", .8)
for i, s in enumerate((-1, 1), 1): box(f"wall_plate_{i}", (.050, .008, .180), (s * .150, -.004, .450), root, m, .002); box(f"hinge_{i}", (.030, .040, .034), (s * .150, -.026, .4480), root, m, .003)
p = empty("seat", root, (0, -.040, .450)); g = empty("legs", root, (0, -.360, -.006)); g.parent = p
for i, s in enumerate((-1, 1), 1):
    box(f"frame_{i}", (.022, .380, .022), (s * .150, -.200, .002), root, m, .003, parent=p); handrail_ = bmesh.new(); bm_tube(handrail_, bend([(s * .150, .005, .001), (s * .150, -.012, -.422)], .01), .0115, 14); from_bm(f"leg_{i}", handrail_, root, m, smooth=60, parent=g)
    cyl(f"foot_{i}", .0190, .022, (s * .150, -.0125, -.444), root, rub, 20, .004, parent=g)
for i in range(6): box(f"slat_{i+1}", (.400, .056, .016), (0, -.030 - .0665 * i - .010, .0215), root, w, .006, 3, parent=p)
finish(a, {"02_slats": dict(direction=(-.6, -1, .7), box=((-.2, -.42, .40), (.2, 0, .5)), lens=65), "03_side": dict(direction=(-1, -.3, .15), lens=65)}, hero=(-.7, -1, .5))
