"""Cold buffet table: a long table with a draped red cloth, a marble top, a wooden step at the back and a glass guard on brass posts. The front faces -Y."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, D, H = 2.40, .75, .88

a = args()
root = start("cold-buffet-table")
stone = mat("marble_white", "#efece6", .15, tex="marble_cream.jpg", coat=.4)
cloth = mat("cloth_red", "#84222a", .85, normal="linen_n.jpg", nstr=.3, sheen=.25)
frame_ = mat("wood_dark", "#3a2b23", .5)
chrome = mat("metal_steel", "#d5d7d8", .12, metal=1)
black = mat("plastic_black", "#1f1f21", .5)
china = mat("ceramic_white", "#f6f5f1", .1, coat=.5)
box("body", (W - .10, D - .10, H - .0310), (0, 0, (H - .0310) / 2), root, frame_, bevel=.002)
box("top", (W, D, .030), (0, 0, H - .015), root, stone, bevel=.004, seg=3, uv=1.6)
# cloth: closed drape with soft waves that open toward the floor
base = rounded_rect(W - .040, D - .040, .03, 6); P = []
Q = [Vector((x, y, 0)) for x, y in base]; Q.append(Q[0]); LL = [0]
for p, q in zip(Q, Q[1:]): LL.append(LL[-1] + (q - p).length)
N = 560; k = 0
for i in range(N):
    s = LL[-1] * i / N
    while LL[k + 1] < s: k += 1
    p = Q[k].lerp(Q[k + 1], (s - LL[k]) / max(1e-9, LL[k + 1] - LL[k])); t = (Q[k + 1] - Q[k]).normalized(); P.append((p, Vector((t.y, -t.x, 0)), s))
waves = round(LL[-1] / .115)
def o_(s, k): return (.003 + .017 * (1 - k)) * (.5 + .5 * math.sin(2 * math.pi * waves * s / LL[-1] + .8 * math.sin(2 * math.pi * 5 * s / LL[-1]))) + .006 * (1 - k)
Zs = [.010, .12, .26, .42, .58, .72, H - .0320]
sg = 1 if P[5][1].dot(P[5][0]) > 0 else -1
rings = [[Vector((p.x + n.x * sg * o_(s, (z - Zs[0]) / (Zs[-1] - Zs[0])), p.y + n.y * sg * o_(s, (z - Zs[0]) / (Zs[-1] - Zs[0])), z)) for p, n, s in P] for z in Zs]
inner = [[Vector((v.x - n.x * sg * .0015, v.y - n.y * sg * .0015, v.z)) for v, (p, n, s) in zip(r, P)] for r in rings[::-1]]
loft("cloth", rings + inner + [rings[0]], root, cloth, cap=False, uv=.3, smooth=60)
wood = mat("wood_walnut", "#ffffff", .4, tex="wood_walnut.jpg"); brass = mat("metal_brass", "#caa25a", .22, metal=1); glass = mat("glass_guard", "#eef4f3", .03, alpha=.16)
box("step", (1.90, .270, .110), (0, .215, H + .0553), root, wood, bevel=.004, seg=3, grain="x")
for s, n in ((-1, "left"), (1, "right")):
    x = s * 1.120
    lathe(f"post_{n}_foot", [(0, 0), (.030, 0), (.029, .006), (.012, .012), (.012, .016), (0, .016)], root, brass, 32, loc=(x, .060, H + .0003), smooth=35)
    tube(f"post_{n}", smooth_path([(x, .060, H + .012), (x, .060, H + .400), (x, .040, H + .450), (x, -.040, H + .470), (x, -.120, H + .462)], 8), .0095, root, brass, 16)
    for q, (y, z) in enumerate(((.010, .4715), (-.090, .4765))): cyl(f"post_{n}_pad_{q + 1}", .014, .0060 if q else .0105, (x, y, H + z - .0015), root, brass, 20)
rod("guard_rail", .0070, 2.240, (0, .060, H + .400), root, brass, 14, axis="x")
prism("guard_glass", rounded_rect(2.340, .300, .020, 6, (0, -.055)), H + .4805, H + .4885, root, glass, plane="xy", bevel=.0015)
finish(a, {"02_guard": dict(direction=(-.5, -1, .4), box=((-1.2, -.35, .88), (-.4, .35, 1.40)), lens=55)}, hero=(-.5, -1, .4))
