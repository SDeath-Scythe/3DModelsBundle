"""A small neighbourhood mosque: a white hall 16 m wide and 16 m deep with arched windows, a porch of three arches, a green glazed dome and a 27 m minaret. The front is on y = 0. Background only: there is nothing inside."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *

a = args()
root = start("mosque")
W, D, H = 16.0, 16.0, 7.4
B = House(W, D, root); w1, trim, gold, wood = white(), plaster(), mat("metal_brass", "#b48a44", .3, metal=1), mat("wood_door", "#7a4c2e", .55); tile = mat("glaze_green", "#4d8a80", .22, coat=.5); tint = mat("glass_shop", "#4f6f7c", .06, metal=.6)
B.shell(H, w1, .5)
def arched(x0, x1, z0, z1, m=None, b=.16, y=0):
    p, q = arch(x0, x1, z0, z1, 9), arch(x0 - b, x1 + b, z0 - (b if z0 else 0), z1 + b, 9); B.poly(trim, q, y - .07, y + .02); B.poly(m or tint, p, y - .09, y - .05)
    if not m: B.box(trim, (.06, .06, z1 - z0 - .1), ((x0 + x1) / 2, y - .10, (z0 + z1) / 2 - .05)); [B.box(trim, (x1 - x0, .06, .05), ((x0 + x1) / 2, y - .10, z0 + (z1 - z0) * t)) for t in (.3, .6)]
for s in ("front", "right", "back", "left"):
    B.side(s); L = B.len
    for x in ((-6.3,) if s == "front" else [-6.0 + 3.0 * i for i in range(5)]): arched(x - .65, x + .65, 1.3, 5.2)
    B.box(trim, (L + (.16 if s in ("front", "back") else 0), .12, .22), (0, -.02, H - .35)); B.box(trim, (L + (.1 if s in ("front", "back") else 0), .10, .7), (0, -.0, .35))
    k = 14
    for i in range(k):                                                                                    # the stepped edge of the roof
        x = -L / 2 + L * (i + .5) / k
        if s in ("front", "back") or 0 < i < k - 1: B.box(w1, (.72, .2, .34), (x, .1, H + .66)); B.box(w1, (.34, .2, .26), (x, .1, H + .95))
B.side("front")                                                                                           # the porch
PW, PD, PH = 9.0, 3.0, 5.4
o = wall("porch_front", PW, PH, root, w1, (), y0=-PD, y1=-PD + .4); cut(o, [arch(x - 1.05, x + 1.05, 0, 4.1, 10) for x in (-2.8, 0, 2.8)], -PD - .2, -PD + .6)
for i in (-1, 1): B.box(w1, (.4, PD - .4, PH), (i * (PW / 2 - .2), -(PD - .4) / 2, PH / 2))
B.box(w1, (PW - .8, PD - .4, .25), (0, -(PD - .4) / 2, PH - .2)); B.box(trim, (PW + .3, PD + .15, .25), (0, -PD / 2 - .07, PH + .12))
for x in (-2.8, 0, 2.8): p, q = arch(x - 1.05, x + 1.05, 0, 4.1, 10), arch(x - 1.20, x + 1.20, 0, 4.25, 10); [B.poly(trim, [p[j], q[j], q[(j + 1) % len(p)], p[(j + 1) % len(p)]], -PD - .06, -PD + .01) for j in range(1, len(p))]
arched(-1.0, 1.0, 0, 3.6, wood, .22)
for i in (-1, 1): B.box(gold, (.05, .06, .5), (i * .12, -.12, 1.4)); arched(i * 2.8 - .6, i * 2.8 + .6, 1.2, 3.4)
B.box(trim, (PW + .8, 1.0, .15), (0, -PD - .4, .075)); B.box(trim, (PW - .8, PD, .15), (0, -PD / 2, .075))
B.done()
C = (0, 8.8)                                                                                              # the dome
bm = bmesh.new(); bm_cyl(bm, 4.5, H - .1, H + 2.4, 24, c=(*C, 0)); from_bm("drum", bm, root, w1, smooth=20)
bm = bmesh.new()
for i in range(12):
    t = 2 * math.pi * (i + .5) / 12; n0 = len(bm.verts); bm_prism(bm, arch(-.42, .42, H + .6, H + 2.0, 6), -4.56, -4.40); bmesh.ops.rotate(bm, verts=list(bm.verts)[n0:], matrix=Matrix.Rotation(t, 3, "Z"))
from_bm("drum_windows", bm, root, tint, loc=(*C, 0), smooth=0)
lathe("drum_ring", [(4.4, H + 2.2), (4.75, H + 2.25), (4.75, H + 2.5), (4.4, H + 2.55)], root, trim, 32, loc=(*C, 0))
R = [(4.35 * math.cos(t) ** .82 if t < 1.57 else 0, H + 2.5 + 5.0 * math.sin(t)) for t in (math.pi / 2 * i / 12 for i in range(13))]
lathe("dome", R, root, tile, 32, loc=(*C, 0), smooth=60)
def finial(n, x, y, z, s):
    lathe(f"finial_{n}", [(0, 0), (.10, 0), (.05, .12), (.16, .26), (.20, .36), (.12, .50), (.05, .58), (.11, .70), (.05, .82), (.035, 1.15), (0, 1.16)], root, gold, 14, loc=(x, y, z)).data.transform(Matrix.Scale(s, 4))
    pts = [(.24 * math.cos(math.radians(t)), .24 * math.sin(math.radians(t))) for t in range(130, 411, 20)] + [(.17 * math.cos(math.radians(t)), .06 + .19 * math.sin(math.radians(t))) for t in range(402, 137, -20)]
    prism(f"crescent_{n}", [(u * s, v * s) for u, v in pts], -.03 * s, .03 * s, root, gold, loc=(x, y, z + 1.36 * s))
finial("dome", *C, H + 7.45, 1.3)
X, Y = 6.0, -1.5                                                                                          # the minaret
box("minaret_base", (3.0, 3.0, 9.0), (X, Y, 4.5), root, w1, bevel=0); box("minaret_base_top", (3.3, 3.3, .3), (X, Y, 9.1), root, trim, bevel=.02)
bm = bmesh.new(); bm_cyl(bm, 1.32, 9.2, 18.2, 8, c=(X, Y, 0)); from_bm("minaret_shaft", bm, root, w1, smooth=0)
bm = bmesh.new()
for z in (10.6, 14.4):
    for i in range(8): n0 = len(bm.verts); bm_prism(bm, arch(-.24, .24, z, z + 2.2, 6), -1.27, -1.19); bmesh.ops.rotate(bm, verts=list(bm.verts)[n0:], matrix=Matrix.Rotation(math.pi / 4 * i + math.pi / 8, 3, "Z"))
from_bm("minaret_windows", bm, root, tint, loc=(X, Y, 0), smooth=0)
lathe("minaret_balcony", [(1.2, 17.6), (1.45, 17.9), (1.85, 18.3), (2.0, 18.5), (2.0, 19.35), (1.88, 19.35), (1.88, 18.6), (.8, 18.6)], root, trim, 16, loc=(X, Y, 0), smooth=20)
bm = bmesh.new(); bm_cyl(bm, .92, 18.5, 22.6, 16, c=(X, Y, 0)); from_bm("minaret_top", bm, root, w1)
lathe("minaret_ring", [(.9, 22.3), (1.2, 22.5), (1.2, 22.75), (.9, 22.8)], root, trim, 16, loc=(X, Y, 0)); lathe("minaret_dome", [(1.0 * math.cos(t) ** .8 if t < 1.57 else 0, 22.75 + 1.9 * math.sin(t)) for t in (math.pi / 2 * i / 8 for i in range(9))], root, tile, 20, loc=(X, Y, 0), smooth=60)
finial("minaret", X, Y, 24.6, .9)

finish(a, {
    "02_closeup_porch": dict(direction=(-.5, -1, .1), box=((-5, -3.5, 0), (5, 0, 6)), lens=50),
    "03_dome": dict(direction=(-.6, -1, .35), box=((-5, 4, 7), (5, 13, 17)), lens=50),
}, hero=(-.65, -1, .15))
