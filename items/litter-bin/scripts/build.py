"""A street litter bin, 1.1 m high: a round drum with upright bronze bars, a dark liner and a small roof on two posts. The drum tips forward to be emptied."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *

a = args()
root = start("litter-bin")
R, Z0, Z1 = .235, .140, .800
paint_ = charcoal()
box("base", (.62, .36, .030), (0, 0, .015), root, paint_, bevel=.006)
for i, s in enumerate((-1, 1)):
    box(f"post_{i+1}", (.045, .060, 1.030), (s * .275, 0, .545), root, paint_, bevel=.006)
    cyl(f"pivot_{i+1}", .016, .050, (s * .275 - .025, 0, .520), root, galv(), 20, bev=.002, axis="x")
H = empty("drum", root, (0, 0, .520))
def at(z): return z - .520
bm = bmesh.new(); bm_lathe(bm, [(0, at(Z0)), (R - .024, at(Z0)), (R - .020, at(Z0) + .004), (R - .020, at(Z1) - .004), (R - .024, at(Z1)), (R - .030, at(Z1)), (R - .030, at(Z0) + .02), (0, at(Z0) + .02)], 40); from_bm("liner", bm, root, mat("plastic_black", "#222426", .6), parent=H, smooth=30)
N = 28; bm = bmesh.new()
for i in range(N):
    n0 = len(bm.verts); bm_box(bm, (.022, .012, Z1 - Z0 - .012), (0, -R + .008, 0), .003, 1); bm.verts.ensure_lookup_table(); M = Matrix.Rotation(2 * math.pi * i / N, 4, "Z")
    for v in bm.verts[n0:]: v.co = M @ (v.co + Vector((0, 0, at((Z0 + Z1) / 2))))
from_bm("bars", bm, root, bronze(), parent=H, smooth=0)
for n, z in (("ring_low", Z0 + .030), ("ring_top", Z1 - .040)): lathe(n, [(R - .021, at(z)), (R + .010, at(z)), (R + .010, at(z) + .030), (R - .021, at(z) + .030)], root, paint_, 48, parent=H)
for i, s in enumerate((-1, 1)): box(f"bracket_{i+1}", (.022, .05, .05), (s * (R + .012), 0, 0), root, paint_, bevel=.003, parent=H)
loft("roof", [[Vector((x, y, z)) for x, y in rounded_rect(.62 + d, .54 + d, .06, 6)] for d, z in ((-.012, 1.045), (0, 1.050), (0, 1.066), (-.05, 1.082), (-.30, 1.100))], root, paint_, smooth=30)

finish(a, {
    "02_closeup_top": dict(direction=(-.6, -1, .15), box=((-.3, -.27, .72), (.3, .27, 1.1)), lens=65),
    "03_bars": dict(direction=(-.5, -1, .3), box=((-.24, -.24, .3), (.05, 0, .62)), lens=70),
}, hero=(-.6, -1, .3))
