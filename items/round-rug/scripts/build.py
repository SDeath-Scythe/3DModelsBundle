"""A round cream rug, 2 m across, wound from thick woollen rope with one sand-colored ring near its edge."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("round-rug")
m, r2 = mat("wool_loop", "#f0e9db", .95, normal="rope_n.jpg", nstr=1.0, sheen=.3), mat("wool_ring", "#cdb08a", .95, normal="rope_n.jpg", nstr=1.0, sheen=.3); w = .025; h = .013; n = 96
def coil(name, i0, i1, mt):
    """Ropes i0 to i1, counted from the middle. Each rope is one round bump, and its picture of slanting strands repeats every 7 cm."""
    bm = bmesh.new(); lay = bm.loops.layers.uv.new("UVMap"); J = 5; bot = []
    for i in range(i0, i1):
        R = []
        for j in range(J + 1):
            t = math.pi * j / J; r = max(w * (i + .5) - w / 2 * math.cos(t) * .998, 0); z = .0030 + (h - .0030) * math.sin(t) ** .75
            R.append([bm.verts.new((r * math.cos(6.2832 * k_ / n), r * math.sin(6.2832 * k_ / n), z)) for k_ in range(n)] if r > 1e-5 else [bm.verts.new((0, 0, z))] * n)
        rep = max(1, round(6.2832 * w * (i + .5) / .07))
        for j in range(J):
            for k_ in range(n):
                q = (k_ + 1) % n; c = [(R[j][k_], k_, j), (R[j + 1][k_], k_, j + 1), (R[j + 1][q], k_ + 1, j + 1), (R[j][q], k_ + 1, j)]; c = [x for y, x in enumerate(c) if x[0] not in [z[0] for z in c[:y]]]; f = bm.faces.new([x[0] for x in c])
                for l, x in zip(f.loops, c): l[lay].uv = (x[1] / n * rep, x[2] / J)
        bot.append(R)
    b0, b1 = bot[0][0], bot[-1][-1]; A = [bm.verts.new((v.co.x, v.co.y, 0)) for v in b1]
    for k_ in range(n): q = (k_ + 1) % n; bm.faces.new((b1[k_], A[k_], A[q], b1[q]))
    bm.faces.new(A[::-1]); return from_bm(name, bm, root, mt, smooth=75, keep_uv=True)
coil("rope_middle", 0, 34, m); coil("rope_ring", 34, 37, r2); coil("rope_edge", 37, 40, m)
finish(a, {"02_closeup_edge": dict(direction=(-.5, -1, .5), box=((-.5, -1.0, 0), (.1, -.7, .02)), lens=60),
           "03_closeup_rope": dict(direction=(-.3, -1, .9), box=((-.25, -1.0, 0), (.05, -.8, .02)), lens=75)}, hero=(-.5, -1, .75))
