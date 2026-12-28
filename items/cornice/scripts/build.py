"""Plaster cornice, 1.2 m length: moulded profile with a row of small blocks and a bead line. Back on y = 0, top on z = 0, hangs down."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

L, H, P = 1.20, .140, .120              # length, height, how far it comes out along the ceiling

a = args()
root = start("cornice")
plaster = mat("paint_white", "#f2f0ea", .62, normal="paint_n.jpg", nstr=.10)

def arc(cx, cz, r, a0, a1, n=8): return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cz + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
# section in (y, z), from the wall foot up to the ceiling
sec = [(0, -H), (-.010, -H)] + arc(-.010, -H + .007, .007, -90, -180, 5)[1:] + [(-.017, -H + .016), (-.022, -H + .016), (-.022, -H + .040), (-.034, -H + .040)]
sec += [(-.034, -.072)] + arc(-.084, -.072, .050, 0, 90, 10)[1:]
sec += [(-.084, -.018), (-.092, -.018)] + arc(-.092, -.009, .009, 270, 180, 5)[1:] + [(-.101, -.008), (-P, -.008), (-P, 0), (0, 0)]
prism("cornice_body", sec, -L / 2, L / 2, root, plaster, plane="yz", bevel=0, uv=.4, smooth=30)
bm = bmesh.new()
n = 30
for i in range(n):
    bm_box(bm, (L / n * .56, .0125, .019), (-L / 2 + L / n * (i + .5), -.0275, -H + .0285), bevel=.0014, seg=2)
from_bm("dentil_row", bm, root, plaster, uv=.4)
bm = bmesh.new()
n = 80
for i in range(n):
    bmesh.ops.create_uvsphere(bm, u_segments=10, v_segments=7, radius=.0052, matrix=Matrix.Translation((-L / 2 + L / n * (i + .5), -.0350, -.0800)))
from_bm("bead_row", bm, root, plaster, uv=.4, smooth=180)

finish(a, {
    "02_closeup_profile": dict(direction=(-.9, -1, -.25), box=((-.6, -.12, -.14), (-.38, 0, 0)), lens=70),
    "03_ornament": dict(direction=(-.15, -1, -.35), box=((-.16, -.12, -.14), (.16, 0, 0)), lens=70),
}, hero=(-.5, -1, -.35), lift=1.4)
