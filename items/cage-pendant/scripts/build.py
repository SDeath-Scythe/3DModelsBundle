"""A hanging lamp with an open black wire cage in the shape of a cut gem and a round warm bulb inside."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("cage-pendant")
m = black(); Z = -.95; N = 6
lathe("ceiling_cap", [(0, -.030), (.020, -.030), (.050, -.022), (.055, -.010), (.055, 0), (0, 0)], root, m, 32); rod("cord", .0030, .720, (0, 0, -.385), root, m, 10)
lathe("lamp_holder", [(0, -.125), (.018, -.125), (.022, -.118), (.022, -.020), (.014, 0), (0, 0)], root, m, 24, loc=(0, 0, -.740))
ring = lambda r, z, o=0: [Vector((r * math.cos(2 * math.pi * (i + o) / N), r * math.sin(2 * math.pi * (i + o) / N), z)) for i in range(N)]
A, B, C = ring(.065, -.755), ring(.190, -1.035, .5), ring(.114, -1.150)
bm = bmesh.new(); E_ = [(A[i], A[(i + 1) % N]) for i in range(N)] + [(B[i], B[(i + 1) % N]) for i in range(N)] + [(C[i], C[(i + 1) % N]) for i in range(N)]
E_ += [(A[i], B[j % N]) for i in range(N) for j in (i, i - 1)] + [(C[i], B[j % N]) for i in range(N) for j in (i, i - 1)] + [(Vector((0, 0, -.752)), p) for p in A[::2]]
for p, q in E_: bm_tube(bm, [p, q], .0030, 8)
for p in A + B + C: b = bmesh.new(); bmesh.ops.create_uvsphere(b, u_segments=10, v_segments=6, radius=.0052); bm_join(bm, b, Matrix.Translation(p))
from_bm("cage", bm, root, m, smooth=50)
lathe("bulb", [(.040 * math.sin(t), -.0645 - .040 * math.cos(t)) for t in [math.pi * .80 * k / 16 for k in range(17)]] + [(.0192, -.0275), (.0165, -.0215), (.0158, -.015), (.0158, 0), (0, 0)], root, glow("#ffd9a0", 5), 48, loc=(0, 0, -.8655))
finish(a, {"02_closeup_bulb": dict(direction=(-.5, -1, .2), box=((-.2, -.2, -1.16), (.2, .2, -.73)), lens=65),
           "03_from_below": dict(direction=(-.4, -.8, -.35), box=((-.2, -.2, -1.16), (.2, .2, -.73)), lens=65)}, hero=(-.6, -1, .1), lift=2.5)
