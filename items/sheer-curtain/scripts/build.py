"""A light cream curtain, 2.4 m wide and 3.3 m high, that hangs in even folds from a slim white rail on two wall brackets. Some light shines through it."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("sheer-curtain")
W, Z = 2.40, 3.34
cloth = mat("cloth_sheer", "#f2ebdd", .9, alpha=.62, normal="linen_n.jpg", nstr=.25, double=True)
rnd = random.Random(4); F = 26; n = F * 12; wd = [rnd.uniform(.75, 1.3) for _ in range(F)]; dp = [rnd.uniform(.7, 1.25) for _ in range(F)]; hem = [rnd.uniform(0, .014) for _ in range(F + 1)]; lean = [rnd.uniform(-.022, .022) for _ in range(F + 1)]
bm = bmesh.new(); rows = []; at = [sum(wd[:i]) / sum(wd) for i in range(F + 1)]; X = W - .022
for q in range(11):                                                                     # folds of uneven width that open and sway a little towards the floor
    u = q / 10; z = Z - .030 - (Z - .045) * u; row = []
    for i in range(n + 1):
        j = min(i // 12, F - 1); f = i / 12 - j; x = at[j] + (at[j + 1] - at[j]) * f; d = (dp[j] + (dp[min(j + 1, F - 1)] - dp[j]) * f) * (.55 + .45 * min(1, u * 4) + .10 * math.sin(3 * u + j))
        sway = (lean[j] * (1 - f) + lean[j + 1] * f) * math.sin(math.pi * u * .55) * (0 < i < n)
        row.append(bm.verts.new((-X / 2 + X * x + sway + .004 * math.sin(2 * math.pi * f) * u * (0 < i < n), .012 - .030 * d * (1 - math.cos(2 * math.pi * f)), z + u ** 4 * (hem[j] * (1 - f) + hem[j + 1] * f))))
    rows.append(row)
for p, q in zip(rows, rows[1:]):
    for i in range(n): bm.faces.new((p[i], q[i], q[i + 1], p[i + 1]))
from_bm("curtain", bm, root, cloth, smooth=80, uv=.2)
box("rail", (W, .030, .016), (0, -.010, Z - .008), root, paint(), bevel=.002)
bm = bmesh.new()
for i in range(27): bm_box(bm, (.007, .010, .024), (min(X / 2 - .004, max(-X / 2 + .004, -X / 2 + X * at[i])), .0068, Z - .0282))             # each holds the cloth where a fold turns back
for i, x in enumerate((-.85, .85)): box(f"bracket_{i+1}", (.020, .096, .005), (x, .0400, Z + .0026), root, paint(), bevel=.001); box(f"wall_plate_{i+1}", (.030, .005, .070), (x, .0872, Z - .010), root, paint(), bevel=.001)
from_bm("runners", bm, root, paint())
finish(a, {"02_closeup_rail": dict(direction=(-.6, -1, .15), box=((-1.2, -.08, 2.85), (-.5, .05, 3.35)), lens=65),
           "03_closeup_hem": dict(direction=(-.6, -1, .4), box=((-1.2, -.08, 0), (-.5, .05, .5)), lens=65)}, hero=(-.5, -1, .08))
