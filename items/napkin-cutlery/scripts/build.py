"""A knife and a fork rolled into a linen napkin that is tied with string."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from dishes import *

a = args()
root = start("napkin-cutlery")
A_, B_, TH, TURN = .0270, .0150, .0014, 2.35; n = 100; xt = -.002; R = []; RIM = {}
X = [-.110, -.1085] + [xt - .1045 * (i / 20) ** 1.8 for i in range(20, 0, -1)] + [xt + .0720 * (i / 18) ** 1.6 for i in range(19)] + [.0715]
for x in X:
    w = 1 - .30 * math.exp(-((x - xt) / .016) ** 2); S = []; I = []; G = lambda u: .62 + .38 * u
    for i in range(n + 1):
        u = i / n; t = -2.2 + TURN * 2 * math.pi * u; c_, s_ = math.cos(t), math.sin(t); g = G(u) * w
        e = max(0, min(1, (TURN * u - TURN + .62) / .28)); e = e * e * (3 - 2 * e); g += e * (G(u - 1 / TURN) * w + .0017 * math.hypot(c_ / A_, s_ / B_) - g)          # the end of the cloth lies on the layer below it
        g *= 1 + .022 * math.sin(3 * t + x * 60); p = Vector((c_ * A_ * g, s_ * B_ * g)); f = TH / 2 * (1 if x not in (X[0], X[-1]) else .5); m_ = Vector((c_ / A_, s_ / B_)).normalized() * f; S.append(p + m_); I.append(p - m_)
    R.append([(x, q.x, q.y) for q in S] + [(x, q.x, q.y) for q in I[::-1]]); RIM[x] = S
bm = bmesh.new(); V = [[bm.verts.new(p) for p in r] for r in R]; k = len(V[0]); zm = min(v.co.z for r in V for v in r)
for r in V:
    for v in r: v.co.z -= zm
for p, q in zip(V, V[1:]): [bm.faces.new((p[i], p[(i + 1) % k], q[(i + 1) % k], q[i])) for i in range(k)]
for i in range(n): bm.faces.new((V[0][i + 1], V[0][i], V[0][k - 1 - i], V[0][k - 2 - i])); bm.faces.new((V[-1][i], V[-1][i + 1], V[-1][k - 2 - i], V[-1][k - 1 - i]))
from_bm("napkin", bm, root, mat("linen_cream", "#e9e0cf", .9, normal="linen_n.jpg", nstr=.5, sheen=.2), smooth=60, uv=.10)
Z = -zm; st = steel()
for nm, fn, y, z, x0 in (("fork", bm_fork, -.0020, Z + .0016, -.062), ("knife", bm_knife, .0020, Z - .0020, -.062)):
    bm = bmesh.new(); fn(bm); ob = from_bm(nm, bm, root, st, smooth=40); ob.data.transform(Matrix.Translation((x0, y, z)))
tw = mat("string_jute", "#a98a5e", .9); hull = lambda x: RIM[min(X, key=lambda q: abs(q - x))]; zk = 0
for j, dx in enumerate((-.0026, .0004, .0034)):                                          # the string is tight: it follows the outside of the cloth
    Q = []
    for i in range(72): d = Vector((math.cos(2 * math.pi * i / 72), math.sin(2 * math.pi * i / 72))); q = max(hull(xt + dx), key=lambda p: p.dot(d)) + d * .0011; Q.append((xt + dx, q.x, Z + q.y))
    Q = [q for q, o in zip(Q, Q[-1:] + Q[:-1]) if (Vector(q) - Vector(o)).length > .0002]; tube(f"string_{j+1}", Q, .0011, root, tw, 8, closed=True); zk = max([zk] + [q[2] for q in Q])
zk += .0011; lathe("knot", [(0, -.0026), (.0030, -.0018), (.0040, 0), (.0030, .0020), (0, .0028)], root, tw, 16, (xt, 0, zk))
for nm, s in (("bow_front", -1), ("bow_back", 1)): tube(nm, smooth_path([(xt, 0, zk), (xt - .006, s * .010, zk + .0045), (xt - .004, s * .0210, zk + .0015), (xt + .005, s * .0200, zk - .0005), (xt + .006, s * .009, zk + .0022), (xt, 0, zk + .0004)], 6), .0011, root, tw, 8)
for nm, s in (("end_front", -1), ("end_back", 1)): tube(nm, smooth_path([(xt, 0, zk), (xt + s * .010, s * .006, zk + .0010), (xt + s * .019, s * .0125, zk - .0030)], 6), .0011, root, tw, 8)
finish(a, {"02_closeup_knot": dict(direction=(-.4, -1, .9), box=((-.03, -.028, .01), (.03, .028, .045)), lens=75),
           "03_closeup_ends": dict(direction=(.7, -1, .6), box=((.05, -.028, 0), (.152, .028, .035)), lens=70)}, hero=(-.45, -1, .75))
