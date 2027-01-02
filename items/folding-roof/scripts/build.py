"""The courtyard's fabric roof: cream cloth that hangs in pleats over cross bars between two white tracks, with its last pleats pushed together at the back and a warm line of light under each track."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("folding-roof")
m, k = paint(), steel(); c = mat("canvas_cream", "#efe8d6", .92, normal="linen_n.jpg", nstr=.5, emit="#efe8d6", estr=.30); W, L = 6.20, 4.80; X = W / 2 - .045; lit = glow("#ffd9a0", 3)
for s, n in ((-1, "left"), (1, "right")):
    prism(f"track_{n}", [(s * (X + x), z) for x, z in ((-.045, 0), (.045, 0), (.045, .150), (-.045, .150), (-.045, .095), (-.030, .095), (-.030, .135), (.030, .135), (.030, .015), (-.030, .015), (-.030, .045), (-.045, .045))], -L / 2, L / 2, root, m, smooth=0)
    box(f"light_line_{n}", (.016, L - .10, .008), (s * X, 0, -.0042), root, lit, bevel=.001)
Y = [-L / 2 + .050 + i * .560 for i in range(8)] + [1.700, 1.840, 1.980, 2.120, 2.260]           # bars: eight far apart, then five pushed together
xb = X - .050
for i, y in enumerate(Y): rod(f"bar_{i+1:02d}", .019, 2 * xb - .010, (0, y, .070), root, m, 14, axis="x"); [rod(f"runner_{i+1:02d}_{n}", .012, .060, (s * (xb + .024), y, .070), root, k, 12, axis="x") for s, n in ((-1, "left"), (1, "right"))]
P = []                                                                                    # the cloth, seen from the side
for i, (p, q) in enumerate(zip(Y, Y[1:])):
    P += [(p + y, z) for y, z in ((-.024, .066), (-.015, .088), (0, .0915), (.015, .088), (.024, .066))][2 if i == 0 else 0:]           # over the bar
    d = .070 if q - p > .3 else .280; p, q = p + .024, q - .024; w = q - p
    for j in range(1, 12):
        u = abs(2 * j / 12 - 1)
        z = .066 - d * (1 - u ** 2 if d < .2 else (1 - u ** 6) ** .9)
        P.append((p + w * (j / 12 if d < .2 else .5 + .5 * math.copysign(u ** .6, j - 6)), z))
P += [(Y[-1] + y, z) for y, z in ((-.024, .066), (-.015, .088), (0, .0915), (.015, .088))]; N = []
for i, p in enumerate(P):
    a_, b_ = Vector(P[max(i - 1, 0)]), Vector(P[min(i + 1, len(P) - 1)]); t = (b_ - a_).normalized(); N.append((p[0] - t.y * .0030, p[1] + t.x * .0030))
bm = bmesh.new(); R = [[bm.verts.new(v) for v in ((-xb + .020, *p), (xb - .020, *p), (xb - .020, *q), (-xb + .020, *q))] for p, q in zip(P, N)]
for u, v in zip(R, R[1:]):
    for i in range(4): bm.faces.new((u[i], u[(i + 1) % 4], v[(i + 1) % 4], v[i]))
bm.faces.new(R[0]); bm.faces.new(R[-1]); from_bm("cloth", bm, root, c, smooth=40, uv=.8)
box("front_beam", (2 * xb - .010, .070, .110), (0, -L / 2 - .0002, .070), root, m, bevel=.006)
box("motor_box", (.46, .110, .130), (-1.9, L / 2 - .0560 + .010, .075), root, m, bevel=.010); rod("motor_rod", .014, 2 * (X - .002), (0, L / 2 - .046, .075), root, k, 12, axis="x")
finish(a, {"02_closeup_pleats": dict(direction=(-.5, -.9, -.5), box=((-3.1, -2.4, -.05), (-1.6, -.9, .15)), lens=55),
           "03_folded_end": dict(direction=(.9, .25, -.45), box=((1.6, 1.5, -.25), (3.1, 2.4, .15)), lens=55)}, hero=(-.55, -1, -.55), lift=3.6)
