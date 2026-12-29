"""Breakfast buffet counter: a long table with a draped red cloth, a marble top, three chafing dishes with roll lids, and a plate stack."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, D, H = 2.40, .75, .88

a = args()
root = start("buffet-counter")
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
# chafing dishes
def rr(w, d, r, z, cx, cy): return [Vector((x + cx, y + cy, z)) for x, y in rounded_rect(w, d, r, 8)]
for i, x in enumerate((-.72, -.12, .48)):
    n = f"chafer_{i+1}"; z = H + .0003; cy = .02
    for q, (dx, dy) in enumerate(((-.20, -.13), (.20, -.13), (.20, .13), (-.20, .13))): cyl(f"{n}_leg_{q+1}", .0085, .105, (x + dx, cy + dy, z), root, chrome, 16, bev=.001)
    loft(f"{n}_pan", [rr(.46, .30, .03, z + .1055, x, cy), rr(.49, .33, .035, z + .112, x, cy), rr(.50, .34, .035, z + .165, x, cy), rr(.53, .37, .035, z + .1665, x, cy), rr(.53, .37, .035, z + .170, x, cy), rr(.485, .325, .033, z + .170, x, cy), rr(.475, .315, .033, z + .166, x, cy), rr(.465, .305, .030, z + .125, x, cy)], root, chrome, smooth=40)
    p = empty(f"{n}_lid", root, (x, cy + .175, z + .1710))
    R = .170; secs = []
    for j in range(25):                                  # quarter-round roll lid
        t = math.pi * j / 24; secs.append((math.cos(t), math.sin(t)))
    bm = bmesh.new(); L_, HW = [], .255
    for u in (-HW, HW): L_.append([[bm.verts.new((u, -.175 - c * (R - th), sn * (R - th) * .95)) for c, sn in secs] for th in (0, .0025)])
    for j in range(24):
        a0, a1 = L_
        bm.faces.new((a0[0][j], a0[0][j + 1], a1[0][j + 1], a1[0][j])); bm.faces.new((a0[1][j], a1[1][j], a1[1][j + 1], a0[1][j + 1]))
        bm.faces.new((a0[0][j], a0[1][j], a0[1][j + 1], a0[0][j + 1])); bm.faces.new((a1[0][j], a1[0][j + 1], a1[1][j + 1], a1[1][j]))
    for j in (0, 24): bm.faces.new((L_[0][0][j], L_[1][0][j], L_[1][1][j], L_[0][1][j]))
    from_bm(f"{n}_lid_shell", bm, root, chrome, smooth=40, parent=p)
    for s, u in (("left", -HW + .0050), ("right", HW - .0050)):
        prism(f"{n}_lid_end_{s}", [(-.175 - c * (R - .0032), sn * (R - .0032) * .95 + .0004) for c, sn in secs], -.0015, .0015, root, chrome, plane="yz", bevel=0, loc=(u, 0, 0), parent=p)
    tube(f"{n}_lid_handle", smooth_path([(-.070, -.3335, .0540), (-.066, -.3740, .0600), (.066, -.3740, .0600), (.070, -.3335, .0540)], 6), .0060, root, black, 14, parent=p)
    cyl(f"{n}_burner", .045, .045, (x, cy, z), root, black, 28, bev=.002)
for i in range(10):
    lathe(f"plate_{i+1}", [(0, 0), (.070, 0), (.085, .0030), (.132, .0150), (.133, .0165), (.084, .0050), (0, .0032)], root, china, 56, loc=(.98, -.02, H + .0003 + .0058 * i))

finish(a, {
    "02_closeup_chafer": dict(direction=(-.6, -1, .5), box=((-1.0, -.2, .88), (-.4, .2, 1.22)), lens=60),
    "03_plates": dict(direction=(.4, -1, .5), box=((.75, -.2, .86), (1.2, .2, 1.0)), lens=65),
}, hero=(-.5, -1, .4))
