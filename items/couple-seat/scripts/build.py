"""The couple's seat: a wide ivory sofa with a tall buttoned back in a gold frame. 1.75 x 0.8 m, 1.45 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from party import *
a = args()
root = start("couple-seat")
g, iv = gold(), ivory(); W, D = 1.75, .80; but = mat("button_gold", "#c9a251", .3, metal=1)
for i, (x, y) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
    X, Y = x * (W / 2 - .10), y * (D / 2 - .09); lathe(f"leg_{i+1}", [(0, 0), (.016, 0), (.018, .004), (.014, .020), (.020, .070), (.032, .130), (.026, .150), (.034, .158), (.034, .1700), (0, .1700)], root, g, 28, loc=(X, Y, 0))
box("frame", (W - .06, D - .06, .075), (0, 0, .2078), root, g, bevel=.012, seg=3); cushion_ = [(x, y) for x, y in rounded_rect(W - .20, D - .10, .06, 8)]
loft("seat", [[(x * k, y * k - .02, z) for x, y in cushion_] for k, z in ((.97, .2460), (1, .262), (1, .370), (.985, .398), (.94, .416), (.80, .425))], root, iv, smooth=60)
def back(k=0, n=40):                                                   # the back: straight sides and a high curved top
    w, h0, h1 = W / 2 - .04 - k, 1.06 - k, 1.42 - k; P = [(w, .25 + k), (w, h0 - .10)]
    for i in range(n + 1): u = i / n; x = w * math.cos(math.pi * u); P.append((x, h0 + (h1 - h0) * math.sin(math.pi * u) ** 1.6 + .03 * math.sin(3 * math.pi * u) ** 2 * (1 - math.sin(math.pi * u))))
    return P + [(-w, h0 - .10), (-w, .25 + k)]
prism("back_frame", back(0), D / 2 - .050, D / 2 - .0100, root, g, bevel=.008, seg=3); prism("back_cloth", back(.055), D / 2 - .0098, D / 2 - .0040, root, iv, bevel=.002)
# the padded front of the back, deep buttoned
nx, nz = 96, 72; bm = bmesh.new(); px, pz = .190, .150; G = {}; F = back(.050); T0 = D / 2 - .0504
def top(x):
    b = 9
    for (x0, a_), (x1, b_) in zip(F[1:-1], F[2:]):
        if min(x0, x1) - 1e-9 <= x <= max(x0, x1) + 1e-9 and abs(x0 - x1) > 1e-9: b = min(b, a_ + (b_ - a_) * (x - x0) / (x1 - x0))
    return b
ws = F[0][0]; bt = []
for j in range(-2, 12):
    for i in range(-6, 7):
        x = px * (i + .5 * (j % 2)); z = .50 + pz * j / 1.0
        if abs(x) < ws - .06 and .40 < z < top(x) - .06: bt.append((x, z))
for i in range(nx + 1):
    x = -ws + 2 * ws * i / nx; zt = top(max(-ws + 1e-6, min(ws - 1e-6, x)))
    for j in range(nz + 1):
        z = .30 + (zt - .30) * j / nz; e = min(ws - abs(x), zt - z, z - .30 + .05); p = .060 * (1 - math.exp(-e / .025))
        d = min(((x - a_) ** 2 + (z - b_) ** 2 for a_, b_ in bt), default=1); u, v = (x / px + z / (2 * pz) - .5 / 2 - .50 / (2 * pz) + .25), (x / px - z / (2 * pz) + .50 / (2 * pz))
        cr = min(abs(u - round(u)), abs(v - round(v))); p -= (.022 * math.exp(-d / .0011) + .012 * math.exp(-(cr / .07) ** 2)) * min(1, e / .05)
        G[0, i, j] = bm.verts.new((x, T0 - max(p, .002), z)); G[1, i, j] = bm.verts.new((x, T0, z)) if i in (0, nx) or j in (0, nz) else None
for i in range(nx):
    for j in range(nz): bm.faces.new((G[0, i, j], G[0, i + 1, j], G[0, i + 1, j + 1], G[0, i, j + 1]))
rim = [(i, 0) for i in range(nx)] + [(nx, j) for j in range(nz)] + [(i, nz) for i in range(nx, 0, -1)] + [(0, j) for j in range(nz, 0, -1)]
for p, q in zip(rim, rim[1:] + rim[:1]): bm.faces.new((G[0, q[0], q[1]], G[0, p[0], p[1]], G[1, p[0], p[1]], G[1, q[0], q[1]]))
bm.faces.new([G[1, i, j] for i, j in rim]); from_bm("back_padding", bm, root, iv, smooth=60)
bm = bmesh.new()
for x, z in bt: blob(bm, (.024, .014, .024), (x, T0 - .034, z), lump=0, sub=1)
from_bm("buttons", bm, root, but, smooth=60)
for s in (-1, 1):                                                      # arms that roll out
    k = "left" if s < 0 else "right"; x = s * (W / 2 - .085)
    box(f"arm_{k}", (.085, D - .16, .300), (x, -.022, .3960), root, iv, bevel=.030, seg=4)
    rod(f"arm_roll_{k}", .062, D - .17, (x + s * .012, -.024, .5900), root, iv, 40, bev=.018, axis="y")
    lathe(f"arm_rosette_{k}", [(0, 0), (.054, 0), (.054, -.006), (.044, -.012), (.026, -.012), (.020, -.020), (0, -.022)], root, g, 40, axis="y", loc=(x + s * .012, -.024 - (D - .17) / 2 - .0002, .5900))
    box(f"arm_post_{k}", (.050, .030, .280), (x, -D / 2 + .046, .3860), root, g, bevel=.008, seg=3)
lathe("crest", [(0, 0), (.055, 0), (.055, -.008), (.040, -.016), (.018, -.016), (.014, -.026), (0, -.028)], root, g, 44, axis="y", loc=(0, D / 2 - .0502, 1.375))
for s in (-1, 1): cushion(f"pillow_{1 if s < 0 else 2}", .36, .36, .11, root, mat("velvet_blush", "#d9a79c", .8, normal="velvet_n.jpg", nstr=.4, sheen=.5), loc=(s * .52, .16, .600), rot=(math.radians(72), 0, math.radians(-s * 10)))
finish(a, {"02_back": dict(direction=(-.3, -1, .2), box=((-.5, .1, .7), (.5, .4, 1.42)), lens=65), "03_arm": dict(direction=(-.8, -1, .5), box=((-.9, -.4, .2), (-.5, 0, .7)), lens=70)}, hero=(-.45, -1, .3))
