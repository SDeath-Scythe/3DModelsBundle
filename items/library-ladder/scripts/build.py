"""Library ladder: walnut, on two wheels, with brass hooks that slide along the rail of the bookcase."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("library-ladder")
wood = mat("wood_walnut", "#ffffff", .42, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.35)
brass = mat("metal_brass", "#c39a55", .26, metal=1)
rubber = mat("rubber_black", "#1d1d1e", .8)
RZ, FY, FZ = 1.868, -.500, .060                         # height of the rail, and the foot of the ladder. The rail is at y = 0
TY, TZ = -.040, 1.960
A = math.atan2(TY - FY, TZ - FZ); L = math.hypot(TY - FY, TZ - FZ); W = .440
P = empty("ladder", root, (0, FY, FZ)); P.rotation_euler.x = -A
for s, n in ((-1, "left"), (1, "right")):
    x = s * (W / 2 - .014)
    box(f"stile_{n}", (.028, .070, L - .050), (x, 0, (L - .050) / 2 + .050), root, wood, bevel=.004, seg=3, grain="z", parent=P)
    # wheel in a brass fork
    Q = empty(f"wheel_{n}", root, (x, FY - .004, .045))
    cyl(f"wheel_{n}_tyre", .0445, .018, (0, -.009, 0), root, rubber, 40, bev=.004, axis="y", parent=Q)
    cyl(f"wheel_{n}_hub", .0230, .0200, (0, -.0100, 0), root, brass, 28, bev=.0015, axis="y", parent=Q)
    cyl(f"wheel_{n}_axle", .0050, .0400, (0, -.0200, 0), root, brass, 14, bev=.001, axis="y", parent=Q)
    for e, m in ((-1, "front"), (1, "back")): box(f"wheel_{n}_fork_{m}", (.032, .0030, .075), (x, FY - .004 + e * .0156, .062), root, brass, bevel=.001)
    box(f"wheel_{n}_block", (.0262, .0325, .026), (x, FY - .004, .1085), root, brass, bevel=.001)
    # hook over the rail
    r = .0150
    pts = [Vector((x, -.030, RZ + r)), Vector((x, -.015, RZ + r))] + [Vector((x, r * math.sin(t), RZ + r * math.cos(t))) for t in (math.radians(q) for q in [*range(0, 170, 15), 170])]
    ring = []
    for i, p in enumerate(pts):
        d = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized(); q = Vector((0, d.z, -d.y)) * .0022; ring.append([p + Vector((e * .010, 0, 0)) + f * q for e, f in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    loft(f"hook_{n}", ring, root, brass, smooth=40)
    box(f"hook_{n}_plate", (.020, .004, .090), (x, .0372, L - .100), root, brass, bevel=.0010, parent=P)
N = 6
for i in range(N):
    z = L * (i + 1) / (N + .75)
    T = empty(f"tread_{i+1}", root, (0, 0, z), parent=P); T.rotation_euler.x = A
    box(f"tread_{i+1}_board", (W - .0565, .098, .022), (0, -.004, 0), root, wood, bevel=.004, seg=3, grain="x", parent=T)
    cyl(f"tread_{i+1}_rod", .0050, W + .006, (-W / 2 - .003, 0, -.020), root, brass, 14, bev=.001, axis="x", parent=T)
finish(a, {
    "02_closeup_hook": dict(direction=(-.8, 1, .35), box=((-.24, -.08, 1.80), (-.10, .04, 1.95)), lens=70),
    "03_closeup_wheel": dict(direction=(-.8, -1, .35), box=((-.25, -.56, 0), (-.05, -.40, .20)), lens=70),
}, hero=(-.65, -1, .22))
