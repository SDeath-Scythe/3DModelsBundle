"""The handrail of a ramp, in satin steel: two rails, one at 0.90 m and one at 0.65 m, that climb 0.40 m over 4.80 m and run on 0.30 m past both ends. It stands on the kerb, low end at y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from ramp import *

a = args()
root = start("ramp-rail")
m = steel(); z = lambda y: RISE * y / L + .078
for i in range(5): y = .12 + (L - .24) * i / 4; post(f"post_{i+1}", 0, y, z(y), .822, root, m)
o, q = -.055, L + .30; hi, lo = lambda y: .90 + RISE * y / L, lambda y: .65 + RISE * y / L          # the low rail stands out from the posts
P = [Vector(v) for v in ((o, L / 2, lo(L / 2)), (o, 0, lo(0)), (o, -.30, .65), (0, -.30, .90), (0, 0, hi(0)), (0, L, hi(L)), (0, q, hi(L)), (o, q, lo(L)), (o, L, lo(L)), (o, L / 2, lo(L / 2)))]
bm = bmesh.new(); bm_tube(bm, bend(P, .05), .0200, 16); from_bm("rail", bm, root, m, smooth=60)   # one tube: along the top, round the ends and back below
for i in range(5): y = .12 + (L - .24) * i / 4; rod(f"bracket_{i+1}", .0070, .050, (-.030, y, lo(y)), root, m, 12, axis="x")
finish(a, {"02_end": dict(direction=(-.8, -1, .3), box=((-.1, -.4, .55), (.1, .5, 1.0)), lens=65), "03_side": dict(direction=(-1, -.1, .1), lens=60)}, hero=(-1, -.8, .35))
