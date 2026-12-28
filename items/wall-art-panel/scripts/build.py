"""Corridor wall art: a framed floral panel. The picture is our own pattern. Back on y = 0, origin at the middle of the lower edge."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, H, FD = .60, .90, .030

a = args()
root = start("wall-art-panel")
framem = mat("wood_dark", "#5b4336", .38, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.25)
mount = mat("paper_mount", "#efeade", .9)
ink = [mat(f"ink_{n}", c, .85) for n, c in (("green", "#7d8b64"), ("rose", "#b5716a"), ("gold", "#c79e55"), ("blue", "#6f8a96"))]
glass = mat("glass_clear", "#e8efee", .03, alpha=.07)
F = .028
h, w = H / 2, W / 2
for n, pts in (("bottom", [(-w, 0), (w, 0), (w - F, F), (-w + F, F)]), ("top", [(-w + F, H - F), (w - F, H - F), (w, H), (-w, H)]),
               ("left", [(-w, .0003), (-w + F, F + .0003), (-w + F, H - F - .0003), (-w, H - .0003)]), ("right", [(w, .0003), (w, H - .0003), (w - F, H - F - .0003), (w - F, F + .0003)])):
    prism(f"frame_{n}", pts, -FD, -.0005, root, framem, bevel=.0020, uv=.5)
box("mount", (W - 2 * F + .010, .010, H - 2 * F + .010), (0, -.0125, h), root, mount, bevel=0)
box("glass", (W - 2 * F + .006, .0020, H - 2 * F + .006), (0, -.0245, h), root, glass, bevel=0)
# three stems with leaves and open flowers, laid on the paper as flat shapes
Yb, Yl, Yf = -.0179, -.0187, -.0190
P = [bmesh.new() for _ in ink]
def flat(bm, pts, y):
    vs = [bm.verts.new((x, y, z)) for x, z in pts]; vb = [bm.verts.new((x, y + .0004, z)) for x, z in pts]
    bm.faces.new(vs); bm.faces.new(vb[::-1])
    for i in range(len(vs)): j = (i + 1) % len(vs); bm.faces.new((vs[i], vb[i], vb[j], vs[j]))
def petal(bm, x, z, t, L, wd, y, tip=1.0):
    pts = []
    for i in range(9): k = i / 8; pts.append((k, math.sin(math.pi * k ** tip) * wd / 2))
    pts += [(1 - i / 8, -math.sin(math.pi * (1 - i / 8) ** tip) * wd / 2) for i in range(1, 8)]
    flat(bm, [(x + math.cos(t) * u * L - math.sin(t) * v, z + math.sin(t) * u * L + math.cos(t) * v) for u, v in pts], y)
def flower(c, x, z, r, n, rot):
    for i in range(n): petal(P[c], x, z, rot + 2 * math.pi * i / n, r, r * 2.5 / n * 1.5, Yl - .0009 - .00045 * (2 if i == n - 1 and n % 2 else i % 2), .8)
    flat(P[2], [(x + r * .20 * math.cos(b), z + r * .20 * math.sin(b)) for b in [2 * math.pi * k / 20 for k in range(20)]], Yl - .0024)
stems = (((-.02, .07), (-.10, .28), (-.06, .50), (-.12, .69), 1, .085), ((.02, .07), (.05, .25), (.02, .42), (.10, .56), 3, .075), ((.05, .07), (.12, .17), (.15, .26), (.165, .36), 1, .055))
for si, (p0, p1, p2, p3, c, r) in enumerate(stems):
    line = [Vector((x, 0, z)) for x, z in (p0, p1, p2, p3)]; S = smooth_path(line, 10); wd = .0022; lft, rgt = [], []
    for i, p in enumerate(S):
        t = (S[min(i + 1, len(S) - 1)] - S[max(i - 1, 0)]).normalized(); lft.append((p.x - t.z * wd, p.z + t.x * wd)); rgt.append((p.x + t.z * wd, p.z - t.x * wd))
    bm = P[0]; y = Yb - .00015 * si
    V = [[bm.verts.new((x, yy, z)) for (x, z), yy in ((a_, y), (b_, y), (b_, y + .0002), (a_, y + .0002))] for a_, b_ in zip(lft, rgt)]
    for q, q2 in zip(V, V[1:]):
        for k in range(4): bm.faces.new((q[k], q[(k + 1) % 4], q2[(k + 1) % 4], q2[k]))
    bm.faces.new(V[0]); bm.faces.new(V[-1][::-1])
    for k in range(1, 7):
        i = 3 + k * 4
        if i < len(S) - 3:
            t = math.atan2(S[i + 1].z - S[i - 1].z, S[i + 1].x - S[i - 1].x); sd = 1 if k % 2 else -1
            petal(P[0], S[i].x, S[i].z, t + sd * .75, .085 - .004 * k, .030, Yb - .0005 - .00012 * k - .00004 * si, 1.15)
    flower(c, S[-1].x, S[-1].z, r, 9 if r > .06 else 7, .3 * si)
for (x, z, r, c) in ((-.17, .40, .032, 3), (.17, .72, .038, 1), (-.02, .78, .028, 2)): flower(c, x, z, r, 6, x * 9)
for bm, m in zip(P, ink): from_bm(m.name.replace("ink", "print"), bm, root, m, smooth=0)

finish(a, {
    "02_closeup_print": dict(direction=(-.4, -1, .15), box=((-.22, -.03, .5), (.1, 0, .85)), lens=70),
    "03_frame_corner": dict(direction=(-.7, -1, .4), box=((-.3, -.03, .7), (-.12, 0, .9)), lens=75),
}, hero=(-.45, -1, .15), lift=1.0)
