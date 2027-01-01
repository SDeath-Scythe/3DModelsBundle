"""A round soft pit full of colored balls. 1.6 m wide, 0.42 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from play import *
a = args()
root = start("ball-pit")
R_, H, T = .80, .42, .13; fc = [foam(k) for k in ("sage", "cream", "sky", "cream", "mustard", "cream")]; n = 6
for k in range(n):                                                     # the soft wall in six cushions
    a0, a1 = 2 * math.pi * k / n + .004, 2 * math.pi * (k + 1) / n - .004; m_ = 18; bm = bmesh.new(); G = []
    sec = [(R_ - T, 0), (R_ - .012, 0), (R_, .012), (R_ + .003, H * .5), (R_, H - .05), (R_ - .018, H - .016), (R_ - .050, H), (R_ - T + .050, H), (R_ - T + .018, H - .016), (R_ - T, H - .05), (R_ - T - .003, H * .5)]
    for i in range(m_ + 1):
        u = i / m_; t = a0 + (a1 - a0) * u; q = 1 - .06 * (1 - min(1, min(u, 1 - u) / .06)) ** 2; mid = R_ - T / 2
        G.append([bm.verts.new(((mid + (r - mid) * (q if 0 < z < H + 1 else 1)) * math.cos(t), (mid + (r - mid) * q) * math.sin(t), z if z == 0 else H / 2 + (z - H / 2) * (1 - (1 - q) * .5))) for r, z in sec])
    for A_, B_ in zip(G, G[1:]):
        for i in range(len(sec)): bm.faces.new((A_[i], A_[(i + 1) % len(sec)], B_[(i + 1) % len(sec)], B_[i]))
    bm.faces.new(G[0][::-1]); bm.faces.new(G[-1]); from_bm(f"cushion_{k+1}", bm, root, fc[k], smooth=60)
lathe("base", [(0, 0), (R_ - T - .006, 0), (R_ - T - .006, .020), (0, .020)], root, foam("cream"), 72)
lathe("inside", [(0, .0206), (R_ - T - .010, .0206), (R_ - T - .010, .235), (0, .245)], root, foam("sky"), 64); r = random.Random(1); P = []; rb = .036
for lay, z in ((0, .250), (1, .292)):                                  # only the balls that one sees
    for i in range(6000):
        q = (R_ - T - rb - .006) * math.sqrt(r.random()); t = r.uniform(0, 6.283); p = Vector((q * math.cos(t), q * math.sin(t), z + r.uniform(-.012, .012) + .02 * math.cos(q * 3)))
        if all((p - o).length > rb * 1.86 for o in P): P.append(p)
C = [bmesh.new() for _ in range(5)]
for i, p in enumerate(P): blob(C[r.randrange(5)], (rb * 2,) * 3, p, lump=0, sub=2)
for (k, b) in zip(("coral", "mustard", "sage", "sky", "cream"), C): from_bm(f"balls_{k}", b, root, paint(k), smooth=80)
finish(a, {"02_balls": dict(direction=(-.3, -1, 1), box=((-.4, -.5, .2), (.4, .2, .36)), lens=65)}, hero=(-.5, -1, .75))
