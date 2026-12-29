"""Bar stool: dark upholstered seat with a low curved back, four slim legs and a foot rail."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

SEAT, W = .76, .42
BACK = .98

a = args()
root = start("bar-stool")
leather = mat("leather_dark", "#2f2a28", .5, sheen=.1)
wood = mat("wood_dark", "#5b4336", .38, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.25)
steel = mat("metal_silver", "#cfcfce", .25, metal=1)
def rr(g, z, r=.075): return [Vector((x, y, z)) for x, y in rounded_rect(W - 2 * g, W - .02 - 2 * g, max(.01, r - g), 8)]
loft("seat_frame", [rr(.022, SEAT - .100), rr(.018, SEAT - .096), rr(.018, SEAT - .062), rr(.022, SEAT - .058)], root, wood, uv=.6)
loft("seat_cushion", [rr(.020, SEAT - .0575), rr(.004, SEAT - .050), rr(0, SEAT - .034), rr(.003, SEAT - .016), rr(.014, SEAT - .004), rr(.040, SEAT + .003), rr(.09, SEAT + .007), rr(.15, SEAT + .008)], root, leather, uv=.4, smooth=70)
# low back: a padded band bent round the rear of the seat
R = .235
def sec(u):
    t = math.radians(18 + 144 * u); n = Vector((math.cos(t), math.sin(t), 0)); c = Vector((0, -.035, 0)) + Vector((n.x * R, n.y * R, 0))
    e = math.sin(math.pi * u) ** .5; top = BACK - .09 * (1 - e); z0 = SEAT + .030 + .03 * (1 - e); th = .019
    out = []
    for k in range(20):
        b = 2 * math.pi * k / 20; cx, cy = math.cos(b), math.sin(b)
        o = c + n * (math.copysign(abs(cx) ** .6, cx) * th); o.z = (top + z0) / 2 + math.copysign(abs(cy) ** .35, cy) * (top - z0) / 2; out.append(o)
    return out
loft("back", [sec(i / 40) for i in range(41)], root, leather, dome=.010, uv=.4, smooth=60)
for k, t in enumerate((50, 130)):
    t = math.radians(t); n = Vector((math.cos(t), math.sin(t), 0))
    p0, p1 = Vector((n.x * .160, n.y * .160 - .004, SEAT - .075)), Vector((n.x * R, n.y * R - .035, SEAT + .110))
    tube(f"back_post_{k+1}", smooth_path([p0, Vector((n.x * .236, .210, SEAT - .070)), Vector((n.x * .236, .210, SEAT + .020)), p1], 8), .0075, root, steel, 12)
F = {}
for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
    a0, a1 = Vector((sx * .150, sy * .140, SEAT - .1003)), Vector((sx * .205, sy * .200, .006))
    d = (a1 - a0)
    F[sx, sy] = a0 + d * ((SEAT - .1003 - .27) / (SEAT - .1063))
    loft(f"leg_{i+1}", [[Vector((p.x + x, p.y + y, p.z)) for x, y in rounded_rect(w, w, w * .25, 4)] for p, w in ((a0, .034), (a0 + d * .5, .030), (a1, .023))], root, wood, uv=.5, smooth=40)
    cyl(f"glide_{i+1}", .010, .0058, (a1.x, a1.y, 0), root, steel, 16)
for n_, p, q in (("front", (-1, -1), (1, -1)), ("right", (1, -1), (1, 1)), ("back", (1, 1), (-1, 1)), ("left", (-1, 1), (-1, -1))):
    A, B = F[p].copy(), F[q].copy(); z = .0 if n_ in ("front", "back") else .030; A.z += z; B.z += z
    e = (B - A).normalized() * .0135; tube(f"foot_rail_{n_}", [A + e, B - e], .0085 if n_ == "front" else .0070, root, steel, 14)

finish(a, {
    "02_closeup_seat": dict(direction=(-.6, -1, .55), box=((-.24, -.22, .64), (.24, .22, .99)), lens=65),
    "03_foot_rail": dict(direction=(-.7, -1, .3), box=((-.22, -.22, .1), (.1, .1, .4)), lens=65),
}, hero=(-.55, -1, .35))
