"""Restaurant chair: upholstered seat and a channelled back that curves round, on slim dark legs."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, D, SEAT, H = .54, .58, .47, .82
CH = 13                                 # upright channels in the back

a = args()
root = start("dining-chair")
fab = mat("fabric_velvet_dark", "#2f4a3d", .8, normal="velvet_n.jpg", nstr=.4, sheen=.5)
black = mat("metal_black", "#1e1c1b", .4, metal=.6)
RX, RY, Y0, TH = W / 2 - .026, D / 2 - .035, -.010, .024
def rr(g, z, r=.10):
    P = []
    Q = rounded_rect(W - .04 - 2 * g, D - .06 - 2 * g, max(.012, r - g), 10)
    x0, y0 = Q[10]; Q[11:11] = [(x0 * (1 - j / 8), y0) for j in range(1, 16)]      # points along the straight rear side
    for x, y in Q:
        k = min(1, (1.02 - g / RX) / max(1e-9, math.hypot(x / RX, y / RY))) if y > 0 else 1      # the rear corners follow the round back
        P.append(Vector((x * k, y * k + Y0, z)))
    return P
loft("seat", [rr(.030, SEAT - .092), rr(.010, SEAT - .088), rr(.002, SEAT - .072), rr(0, SEAT - .045), rr(.003, SEAT - .022), rr(.016, SEAT - .006), rr(.045, SEAT + .003), rr(.10, SEAT + .008), rr(.17, SEAT + .010)], root, fab, uv=.25, smooth=70)
# back shell: a band round the rear half; the inside is channelled
A0, A1 = math.radians(-6), math.radians(186)
NU, NZ = CH * 10, 16
def at(u): t = A0 + (A1 - A0) * u; return t, Vector((RX * math.cos(t), Y0 + RY * math.sin(t), 0)), Vector((math.cos(t) / RX, math.sin(t) / RY, 0)).normalized()
def sec(u):
    t, c, n = at(u)
    e = math.sin(math.pi * u); top = SEAT + .13 + (H - SEAT - .13) * (min(1, e / .92) ** 2 * (3 - 2 * min(1, e / .92))); z0 = SEAT - .055
    ch = abs(math.sin(math.pi * CH * u)) ** .5; lean = .055 * e
    out = []
    for i in range(NZ + 1):                             # outside up
        k = i / NZ; o = c + n * (TH * (1 - .25 * k ** 6) + lean * k); o.z = z0 + (top - z0) * k; out.append(o)
    for i in range(1, 6):
        b = math.pi * i / 6; o = c + n * (TH * .75 * math.cos(b) + lean + (0 if i < 3 else -.004 * ch)); o.z = top + .016 * math.sin(b); out.append(o)
    for i in range(NZ + 1):                             # inside down, padded
        k = 1 - i / NZ; f = min(1, (1 - k) * 8, k * 8 + .25); o = c + n * (-TH * .75 - (.010 * ch) * f + lean * k); o.z = z0 + (top - z0) * k; out.append(o)
    return out
loft("back", [sec(i / NU) for i in range(NU + 1)], root, fab, soft_end=.010, uv=.25, smooth=60)
for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
    p, q = Vector((sx * (.165 if sy < 0 else .150), sy * (.165 if sy < 0 else .150) - .01, SEAT - .0925)), Vector((sx * .225, sy * (.225 if sy < 0 else .25) - .01, .005))
    m = p.lerp(q, .5)
    loft(f"leg_{i+1}", [[Vector((c.x + r * math.cos(2 * math.pi * k / 16), c.y + r * math.sin(2 * math.pi * k / 16), c.z)) for k in range(16)] for c, r in ((p, .0145), (m, .0120), (q, .0085))], root, black, uv=.2)
    cyl(f"glide_{i+1}", .0100, .0048, (q.x, q.y, 0), root, black, 16)

finish(a, {
    "02_closeup_channels": dict(direction=(.5, -1, .5), box=((-.27, 0, .45), (.1, .3, .84)), lens=65),
    "03_seat": dict(direction=(-.4, -1, .8), box=((-.27, -.29, .3), (.27, .1, .6)), lens=60),
}, hero=(-.6, -1, .42))
