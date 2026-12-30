"""Curtain of lights for a wall or a window, 1.80 m wide: twelve strings of small lights that end in crescents and stars. Its back is at y = 0, its top at z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from ramadan import *

a = args()
root = start("ramadan-light-curtain")
W = 1.80; br, lit, wr = gold(), warm(), mat("wire_clear", "#cfc6b0", .5)
cyl("rod", .009, W, (-W / 2, -.040, -.020), root, br, 20, axis="x")
for s, n in ((-1, "left"), (1, "right")):
    lathe(f"rod_end_{n}", [(0, -.016), (.012, -.014), (.018, 0), (.012, .014), (0, .020)], root, br, 24, loc=(s * (W / 2 + .010), -.040, -.020), axis="x", smooth=50)
    box(f"bracket_{n}", (.016, .046, .010), (s * (W / 2 - .06), -.0235, -.020), root, br, bevel=.002); cyl(f"bracket_plate_{n}", .022, .006, (s * (W / 2 - .06), -.0063, -.020), root, br, 24, bev=.001, axis="y")
LEN = (.62, .92, .74, 1.12, .84, 1.28, 1.28, .84, 1.12, .74, .92, .62); w_, b_ = bmesh.new(), bmesh.new(); n = 0
for i, l in enumerate(LEN):
    x = -W / 2 + W * (i + .5) / 12; bm_tube(w_, [Vector((x, -.040, -.022)), Vector((x, -.040, -l + .02))], .0013, 6)
    bm_tube(w_, [Vector((x, -.040 + .0105 * math.cos(t), -.020 + .0105 * math.sin(t))) for t in (2 * math.pi * k / 14 for k in range(14))], .0016, 6, closed=True)
    for k in range(int((l - .20) / .075)): bm_lathe(b_, [(0, -.0085), (.0045, -.0070), (.0062, 0), (.0045, .0070), (0, .0085)], 8, (x, -.040, -.075 - .075 * k - (.03 if i % 2 else 0)))
    c = i % 2 == 1; R = .062 if c else .050; out = crescent_pts(R, 25, 36) if c else star_pts(R); inn = crescent_in(R, .0055, 25, 36) if c else star_pts(R * .74); q = max(v for u, v in out if abs(u) < R * .12); bm = bmesh.new()
    bm_plate(bm, out, 0, 0, -.006, .006, 0); bm_plate(bm, inn, 0, 0, -.0078, .0078, 1); from_bm(f"{'crescent' if c else 'star'}_{i+1}", bm, root, [gold_light(), lit], loc=(x, -.040, -l - q + .021), smooth=20)
from_bm("strings", w_, root, wr, smooth=60); from_bm("lights", b_, root, lit, smooth=80)
finish(a, {"02_ends": dict(direction=(-.3, -1, .02), box=((-.30, -.05, -1.42), (.30, -.03, -.95)), lens=70), "03_rod": dict(direction=(-.7, -1, .25), box=((-.94, -.06, -.30), (-.50, 0, .01)), lens=65)}, lift=.6, hero=(-.4, -1, .05), exposure=-.5)
