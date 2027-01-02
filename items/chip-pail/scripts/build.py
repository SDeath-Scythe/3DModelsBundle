"""A small steel pail with a rolled rim, two pressed rings and a wire handle, lined with paper."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from dishes import *

a = args()
root = start("chip-pail")
H, r0, r1 = .088, .037, .047; R = lambda z: r0 + (r1 - r0) * z / H; st = steel()
P = [(0, .0030), (r0 - .004, .0030), (r0 - .003, 0), (r0 - .001, 0), (r0, .0015)]
for z in (.022, .062): P += [(R(z - .004), z - .004), (R(z) + .0016, z - .0018), (R(z) + .0016, z + .0018), (R(z + .004), z + .004)]
P += [(R(H - .004), H - .004)] + [(R(H) + .0004 + .0020 * math.cos(t), H - .0012 + .0020 * math.sin(t)) for t in [-.9 + 3.6 * i / 7 for i in range(8)]] + [(R(H - .006) - .0012, H - .006), (r0 - .0012, .0050), (r0 - .004, .0040), (0, .0040)]
lathe("pail", P, root, st, 72)
for s, n in ((-1, "left"), (1, "right")):
    M = Matrix.Translation((s * (R(.074) + .0005), 0, .0740)) @ Matrix.Rotation(s * math.radians(6.5), 4, "Y"); ob = box(f"ear_{n}", (.0030, .0150, .0200), (0, 0, 0), root, st, bevel=.0006); ob.data.transform(M)
    ob = lathe(f"rivet_{n}", [(0, -.0004), (.0025, -.0004), (.0025, .0003), (.0018, .0012), (0, .0015)], root, st, 20); aim(ob, M @ Vector((s * .0015, 0, -.0055)), M.to_3x3() @ Vector((s, 0, 0)))
X = R(.078) + .0030; E = empty("handle_turn", root, (0, 0, .0780))
tube("handle", smooth_path([(-X + .0030, 0, 0), (-X - .0045, 0, 0), (-X - .0060, 0, .0060)] + [(X * 1.09 * math.cos(t), 0, .010 + .052 * math.sin(t)) for t in [math.pi - math.pi * i / 12 for i in range(1, 12)]] + [(X + .0060, 0, .0060), (X + .0045, 0, 0), (X - .0030, 0, 0)], 5), .0013, root, st, 10, parent=E)
tube("grip", [(x, 0, .0102 + .052 * math.sqrt(max(0, 1 - (x / (X * 1.09)) ** 2))) for x in [-.019 + .038 * i / 10 for i in range(11)]], .0036, root, oak("#f0e4ca"), 14, parent=E, uv=.10)
n_ = 96; rnd = random.Random(4); G = []
for z, k in ((.0070, .0), (.040, .0006), (.080, .0010), (.094, .0014), (.1060, .0020)):
    G.append([(lambda t, q: (q * math.cos(t), q * math.sin(t), z + (.0095 * (abs(math.sin(2 * t + .4)) - .5) * (z > .09)) + .0018 * math.sin(9 * t) * (z > .09)))(2 * math.pi * j / n_, (R(min(z, H)) - .0026 + (z > .09) * (z - .088) * .10) - k * (1 + math.sin(11 * 2 * math.pi * j / n_ + z * 30))) for j in range(n_)])
bm = bmesh.new(); A = [[bm.verts.new(p) for p in g] for g in G]; B = [[bm.verts.new(Vector(p) - Vector((p[0], p[1], 0)).normalized() * .0005 + Vector((0, 0, .0006 * (g is G[0])))) for p in g] for g in G]
for i in range(n_):
    j = (i + 1) % n_
    for u, v in zip(A, A[1:]): bm.faces.new((u[i], u[j], v[j], v[i]))
    for u, v in zip(B, B[1:]): bm.faces.new((u[j], u[i], v[i], v[j]))
    bm.faces.new((A[-1][i], A[-1][j], B[-1][j], B[-1][i]))
bm.faces.new(A[0][::-1]); bm.faces.new(B[0]); from_bm("paper", bm, root, mat("paper_cream", "#efe3cb", .85), smooth=60)
finish(a, {"02_closeup_rim": dict(direction=(-.4, -1, .7), box=((-.05, -.05, .07), (.05, .05, .115)), lens=70),
           "03_closeup_ear": dict(direction=(1, -.8, .3), box=((.02, -.03, .05), (.056, .02, .10)), lens=75),
           "03_handle_down": dict(direction=(-.5, -1, .5), lens=60, pose=(0,))}, hero=(-.5, -1, .45))
