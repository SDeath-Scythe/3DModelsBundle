"""Lobby tub chair: leather shell with a diamond quilted outside, a light seat cushion and thin dark legs."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, D, H, ARM = .74, .72, .76, .62
SEAT = .43

a = args()
root = start("lounge-chair")
leather = mat("leather_tan", "#9b6d47", .48, sheen=.1)
seatm = mat("fabric_seat", "#d9d2c5", .85, normal="linen_n.jpg", nstr=.25)
black = mat("metal_black", "#1e1c1b", .4, metal=.6)

# shell: section swept round a U, higher at the back; the outside carries the quilting
N, TH = 200, .085
def cen(u):                                             # u 0..1 from the left arm front round the back to the right arm front
    rx, ry, yb = W / 2 - TH / 2, .30, D / 2 - TH / 2
    st = D - TH - ry                                    # straight arm length
    arc = math.pi * (rx + ry) / 2; tot = 2 * st + arc; s = u * tot
    if s < st: return Vector((-rx, yb - ry - st + s, 0)), Vector((-1, 0, 0)), s, tot
    if s > st + arc: return Vector((rx, yb - ry - (s - st - arc), 0)), Vector((1, 0, 0)), s, tot
    t = math.pi - math.pi * (s - st) / arc
    p = Vector((rx * math.cos(t), yb - ry + ry * math.sin(t), 0)); return p, Vector((math.cos(t) / rx, math.sin(t) / ry, 0)).normalized(), s, tot
Z0, NZ = .19, 54
def sect(u):
    c, n, s, tot = cen(u)
    b = math.sin(math.pi * u) ** 1.6; top = ARM + (H - ARM) * b; out = []
    lean = .035 * b
    for i in range(NZ + 1):                             # outside, going up
        k = i / NZ; z = Z0 + (top - TH * .42 - Z0) * k
        P = .115; p_, q_ = (s + (z - Z0)) / P, (s - (z - Z0)) / P
        puff = (abs(math.sin(math.pi * p_)) * abs(math.sin(math.pi * q_))) ** .55
        fade = min(1, k * 9, (1 - k) * 9) * min(1, (u * tot) / .05, ((1 - u) * tot) / .05)
        o = c + n * (TH / 2 - .012 + .016 * puff * fade - .012 * (1 - k) ** 2 + lean * k ** 2); o.z = z; out.append(o)
    for i in range(1, 12):                              # rolled top
        t = math.pi * i / 12; o = c + n * ((TH / 2 - .008) * math.cos(t) + lean); o.z = top - TH * .42 + TH * .42 * math.sin(t); out.append(o)
    for i in range(13):                                 # inside, going down
        k = 1 - i / 12; z = Z0 + (top - TH * .42 - Z0) * k
        o = c + n * (-TH / 2 + .008 + lean * k ** 2); o.z = z; out.append(o)
    return out
loft("shell", [sect(i / N) for i in range(N + 1)], root, leather, soft_end=.020, uv=.5, smooth=60)
# seat: platform and cushion that follow the inside of the shell
def inside(g, z, yf):
    P = []
    for i in range(41):
        c, n, s, tot = cen(.0 + i / 40); q = c + n * (-TH / 2 + .008 - g); P.append(q)
    P = [p for p in P if p.y > yf + .012]
    P = [Vector((P[0].x + .012, yf, 0)), Vector((P[0].x, yf + .012, 0))] + P + [Vector((P[-1].x, yf + .012, 0)), Vector((P[-1].x - .012, yf, 0))]
    return [Vector((p.x, p.y, z)) for p in P]
yf = -D / 2 + .030
def ring(g, z, yf, n=96):                               # even points round the outline
    P = inside(g, z, yf); P.append(P[0]); L = [0]
    for p, q in zip(P, P[1:]): L.append(L[-1] + (q - p).length)
    out, k = [], 0
    for i in range(n):
        s = L[-1] * i / n
        while L[k + 1] < s: k += 1
        out.append(P[k].lerp(P[k + 1], (s - L[k]) / max(1e-9, L[k + 1] - L[k])))
    return out
loft("platform", [ring(.004, .200, yf + .012), ring(.0015, .204, yf + .008), ring(.0015, SEAT - .122, yf + .008), ring(.005, SEAT - .118, yf + .012)], root, leather, uv=.5)
def crown(R_, dz): return [Vector((p.x, p.y, p.z + dz)) for p in R_]
rings = [ring(.030, SEAT - .1165, yf + .030), ring(.008, SEAT - .110, yf + .006), ring(.003, SEAT - .085, yf - .004), ring(.003, SEAT - .040, yf - .006), ring(.008, SEAT - .014, yf + .002), ring(.024, SEAT - .002, yf + .020), ring(.060, SEAT + .008, yf + .060), ring(.130, SEAT + .015, yf + .140), ring(.20, SEAT + .018, yf + .22)]
loft("seat_cushion", rings, root, seatm, uv=.12, smooth=70)
tube("seat_piping", ring(.0050, SEAT - .0125, yf - .001), .0035, root, seatm, 8, closed=True, uv=.1)
for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
    x, y = sx * (W / 2 - (.075 if sy < 0 else .13)), (-D / 2 + .075 if sy < 0 else D / 2 - .13)
    P = [Vector((x, y, .215)), Vector((x + sx * .010, y + sy * .010, .10)), Vector((x + sx * .020, y + sy * .020, .004))]
    tube(f"leg_{i+1}", P, .0095, root, black, 14)
    cyl(f"glide_{i+1}", .0125, .006, (x + sx * .020, y + sy * .020, 0), root, black, 16, bev=.001)

finish(a, {
    "02_closeup_quilting": dict(direction=(-1, -.35, .3), box=((-.38, -.3, .25), (-.3, .2, .65)), lens=65),
    "03_seat": dict(direction=(-.4, -1, .8), box=((-.3, -.36, .3), (.3, .1, .6)), lens=60),
}, hero=(-.6, -1, .42))
