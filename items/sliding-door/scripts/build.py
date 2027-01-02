"""A wide wooden door that slides along the wall on a steel track, with a long upright handle on both sides. For an opening of 0.98 m. The wall is on y = 0, the middle of the opening on x = 0; `leaf` slides to x +."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from ramp import *

a = args()
root = start("sliding-door")
m = steel(); wood = mat("wood_honey", "#ffffff", .45, tex="wood_honey.jpg", coat=.15); LW, LH = 1.06, 2.115
box("track", (2.16, .012, .045), (.53, -.0180, 2.185), root, m, .002)
for i in range(4): rod(f"track_stand_{i+1}", .0110, .012, (-.48 + .67 * i, -.006, 2.185), root, m, 20, axis="y")
for i, x in enumerate((-.535, 1.595), 1): box(f"stop_{i}", (.022, .030, .055), (x, -.030, 2.185), root, m, .003)
p = empty("leaf", root, (0, -.0440, 0)); box("door_leaf", (LW, .036, LH), (0, 0, .008 + LH / 2), root, wood, .003, 2, grain="z", parent=p)
for i, x in enumerate((-.38, .38), 1):
    box(f"hanger_{i}", (.036, .005, .170), (x, -.0205, 2.130), root, m, .0015, parent=p); rod(f"roller_{i}", .0310, .022, (x, .0260, 2.2385), root, m, 32, .003, axis="y", parent=p); rod(f"roller_axle_{i}", .0100, .050, (x, .001, 2.2000), root, m, 20, .002, axis="y", parent=p) if False else rod(f"hanger_bolt_{i}", .0090, .050, (x, .002, 2.2000), root, m, 20, .002, axis="y", parent=p)
for s, n in ((-1, "front"),): bm = bmesh.new(); bm_tube(bm, bend([(-.44, s * .018, .78), (-.44, s * .072, .78), (-.44, s * .072, 1.28), (-.44, s * .018, 1.28)], .025), .0130, 14); from_bm(f"handle_{n}", bm, root, m, smooth=60, parent=p)
box("handle_back", (.034, .004, .220), (-.44, .0195, 1.02), root, m, .001, parent=p); box("floor_guide", (.060, .060, .007), (.56, -.0440, .0035), root, m, .001)
finish(a, {"02_track": dict(direction=(-.6, -1, -.1), box=((-.6, -.08, 1.95), (.2, 0, 2.28)), lens=65), "03_handle": dict(direction=(-.8, -1, .2), box=((-.52, -.13, .72), (-.3, 0, 1.34)), lens=65)}, hero=(-.6, -1, .2))
