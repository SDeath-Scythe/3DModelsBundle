"""A wide paper lantern, 62 cm across, that hangs from the ceiling. Twelve thin brown ribs run over the white paper, which bulges a little between them."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("paper-lantern")
N, R, H, L = 12, .31, .42, -1.05; c = L + H / 2; paper = mat("paper_lit", "#fbf4e6", .85, emit="#ffe2b4", estr=.85); rib = mat("wood_rib", "#7c4a36", .6)
def rad(t): return .085 + (R - .085) * math.sin(math.pi * t) ** .62                         # from the foot (0) to the top (1)
Z = lambda t: c - H / 2 * math.cos(math.pi * t) ** 1 if t <= .5 else c + H / 2 * abs(math.cos(math.pi * t))
n, k = N * 8, 22; bm = bmesh.new(); rows = []
for i in range(k + 1):
    t = .035 + .93 * i / k; row = []
    for j in range(n):
        u = 2 * math.pi * j / n; f = abs(math.sin(N * u / 2)); row.append(bm.verts.new((rad(t) * (1 + .020 * f * math.sin(math.pi * t)) * math.cos(u), rad(t) * (1 + .020 * f * math.sin(math.pi * t)) * math.sin(u), Z(t))))
    rows.append(row)
for p, q in zip(rows, rows[1:]):
    for j in range(n): bm.faces.new((p[j], p[(j + 1) % n], q[(j + 1) % n], q[j]))
from_bm("paper", bm, root, paper, smooth=80); both_sides("paper")
bm = bmesh.new()
for j in range(N):
    u = 2 * math.pi * j / N; bm_tube(bm, [Vector(((rad(t) + .0008) * math.cos(u), (rad(t) + .0008) * math.sin(u), Z(t))) for t in [.035 + .93 * i / k for i in range(k + 1)]], .0022, 6)
from_bm("ribs", bm, root, rib, smooth=60)
for t, nm in ((.035, "foot"), (.965, "top")): lathe(f"ring_{nm}", [(rad(t) - .004, Z(t) - .005), (rad(t) + .005, Z(t) - .005), (rad(t) + .005, Z(t) + .005), (rad(t) - .004, Z(t) + .005), (rad(t) - .004, Z(t) - .005)], root, rib, 48)
zt = Z(.965); k_ = black()
for i in range(2): box(f"cross_wire_{i+1}", ((.0030, 2 * rad(.965))[i], (2 * rad(.965), .0030)[i], .0030), (0, 0, zt + (.0005, -.0027)[i]), root, k_, bevel=0)
lathe("bulb", [(0, c - .075)] + [(.034 * math.sin(q), c - .041 - .034 * math.cos(q)) for q in [math.pi * .74 * i / 14 for i in range(1, 15)]] + [(.018, c + .004), (.015, c + .030), (0, c + .030)], root, mat("globe_lit", "#fff3df", .25, emit="#ffdcae", estr=3), 24)
rod("bulb_holder", .016, zt - c - .028, (0, 0, (zt + c + .028) / 2), root, k_, 20, .002)
rod("cord", .0026, -zt - .020, (0, 0, (zt - .020) / 2), root, k_, 10)
lathe("ceiling_cup", [(0, -.026), (.030, -.026), (.046, -.020), (.050, -.010), (.050, 0), (0, 0)], root, k_, 40)
finish(a, {"02_closeup_ribs": dict(direction=(-.5, -1, .25), box=((-.32, -.32, -.95), (.1, 0, -.62)), lens=65),
           "03_from_below": dict(direction=(-.4, -1, -1.0), box=((-.32, -.32, -1.06), (.32, .32, -.62)), lens=60)}, hero=(-.5, -1, -.08), lift=2.5)
