"""A white satellite dish on a post with its arm and receiver. 0.95 m wide, 1.3 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from plant import *
a = args()
root = start("satellite-dish")
w, z = steel("light"), zinc(); R_ = .45; DP = .085
box("foot", (.36, .36, .012), (0, .10, .0062), root, z, bevel=.002); bolts("foot_bolts", [(sx * .14, .10 + sy * .14, .0124) for sx in (-1, 1) for sy in (-1, 1)], .012, .012, root, z); cyl("post", .030, .760, (0, .10, .0126), root, z, 32); lathe("post_cap", [(0, 0), (.034, 0), (.034, .010), (0, .016)], root, rubber(), 28, loc=(0, .10, .7730))
for i in range(3): t = math.pi * 2 / 3 * i + .5; tube(f"stay_{i+1}", [(.130 * math.cos(t), .10 + .130 * math.sin(t), .0135), (.022 * math.cos(t), .10 + .022 * math.sin(t), .26)], .009, root, z, 12)
h = empty("dish", root, (0, .10, .690)); tl = empty("tilt", root, (0, -.070, .06)); tl.parent = h; tl.rotation_euler = (math.radians(-38), 0, 0)
lathe("clamp", [(.0306, -.060), (.044, -.060), (.044, .060), (.0306, .060), (.0306, -.060)], root, z, 32, parent=h); box("clamp_arm", (.070, .070, .070), (0, -.0700, .010), root, z, bevel=.004, parent=h)
pr = [(R_ * u, -DP * u * u + 0.0) for u in (i / 14 for i in range(15))]
lathe("bowl", [(0, 0)] + pr[1:] + [(R_ + .010, -DP - .002), (R_ + .010, -DP + .006)] + [(r, y + .0060) for r, y in pr[::-1]][:-1] + [(0, .0060)], root, w, 80, axis="y", loc=(0, -.045, .0), smooth=60, parent=tl)
box("bracket", (.140, .030, .180), (0, -.0230, 0), root, z, bevel=.004, parent=tl)
F = (0, -.50, -.13); tube("arm", smooth_path([(0, -.030, -.100), (0, -.060, -R_ - .060), (0, -.20, -R_ - .030), (0, -.36, -.30), (F[0], F[1] + .030, F[2] - .040)], 8), .014, root, z, 14, parent=tl)
for s in (-1, 1): tube(f"side_stay_{1 if s < 0 else 2}", [(s * .318, -.045 - DP - .001, -.318), (s * .026, F[1] + .060, F[2] - .032)], .006, root, z, 10, parent=tl)
q = empty("receiver", root, F); q.parent = tl; q.rotation_euler = (math.radians(12), 0, 0); rod("receiver_horn", .030, .060, (0, .050, 0), root, rubber(), 32, bev=.003, axis="y", parent=q); rod("receiver_neck", .019, .060, (0, -.0104, 0), root, steel("light"), 24, axis="y", parent=q); box("receiver_body", (.060, .060, .100), (0, -.0710, -.020), root, steel("light"), bevel=.010, seg=4, parent=q)
M_ = tl.matrix_basis; P = lambda x, y, z_: tuple(Vector((0, .10, .690)) + M_ @ Vector((x, y, z_)))
tube("cable", smooth_path([P(0, -.545, -.205), P(0, -.34, -.335), P(0, -.20, -R_ - .050), (0.0, .040, .420), (.030, .067, .30), (.030, .067, .030)], 8), .0045, root, rubber(), 8)
finish(a, {"02_receiver": dict(direction=(-.8, -1, .2), box=((-.2, -.5, .55), (.2, -.2, .95)), lens=70), "03_back": dict(direction=(.6, 1, .2), box=((-.3, 0, .4), (.3, .2, 1)), lens=60)}, hero=(-.6, -1, .3))
