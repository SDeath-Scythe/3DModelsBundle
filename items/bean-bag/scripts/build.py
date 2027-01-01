"""A small soft bean bag to sit on. 0.65 m wide, 0.5 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from play import *
a = args()
root = start("bean-bag")
m = foam("mustard"); bm = bmesh.new(); n, k_ = 60, 30; r = random.Random(2); G = []
P = smooth_path([(0, .004, 0), (.20, .003, 0), (.285, .020, 0), (.322, .090, 0), (.318, .180, 0), (.280, .280, 0), (.205, .375, 0), (.120, .445, 0), (.055, .485, 0), (.022, .492, 0)], 5)
for p in P[1:]:
    G.append([])
    for i in range(n):
        t = 2 * math.pi * i / n; u = p[1] / .49; pan = math.cos(6 * t); R_ = p[0] * (1 + .045 * pan * min(1, u * 3) - .020 * math.exp(-(((t / (math.pi / 3)) % 1 - .5) / .06) ** 2) * u) + .006 * math.sin(3 * t + 9 * u) * (1 - u); s = 1 - .10 * math.sin(t - .4) * u if u > .35 else 1
        G[-1].append(bm.verts.new((R_ * math.cos(t), R_ * math.sin(t) + .035 * u ** 2, p[1] * (1 - .16 * max(0, -math.sin(t)) * (u > .2) * u))))
for A_, B_ in zip(G, G[1:]):
    for i in range(n): bm.faces.new((A_[i], A_[(i + 1) % n], B_[(i + 1) % n], B_[i]))
seams = [[G[j][int(n / 6 * (k + .5))].co * 1.0 for j in range(1, len(G))] for k in range(6)]; bm.faces.new(G[0][::-1]); bm.faces.new(G[-1]); from_bm("bag", bm, root, m, smooth=80)
for k, P_ in enumerate(seams): tube(f"seam_{k+1}", [p + Vector((p.x, p.y, 0)).normalized() * .0012 for p in P_], .0042, root, foam("coral"), 8)
tube("loop", smooth_path([(-.016, .034, .484), (-.030, .034, .512), (0, .034, .530), (.030, .034, .512), (.016, .034, .484)], 6), .0060, root, foam("coral"), 12); lathe("cap", [(0, 0), (.030, 0), (.030, .004), (.022, .009), (0, .010)], root, foam("coral"), 32, loc=(0, .034, .4870))
finish(a, {"02_seams": dict(direction=(-.3, -1, .8), box=((-.2, -.3, .2), (.2, .2, .5)), lens=70)}, hero=(-.5, -1, .5))
