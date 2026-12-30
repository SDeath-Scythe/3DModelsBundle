"""String of lights with crescents and stars, 1.80 m long. Both ends are at z = 0, so the next one hangs on from there."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from ramadan import *

a = args()
root = start("ramadan-garland")
L, DROP = 1.80, .20
br, lit, wr = gold(), warm(), wire_mat(); P = sag(-L / 2, L / 2, DROP, 72)
def at(x): i = (x + L / 2) / L * 72; k = min(71, int(i)); return P[k].lerp(P[k + 1], i - k)
bm = bmesh.new(); bm_tube(bm, [p + Vector((0, .0020 * math.sin(i * 1.3), .0020 * math.cos(i * 1.3))) for i, p in enumerate(P)], .0022, 6); bm_tube(bm, [p - Vector((0, .0020 * math.sin(i * 1.3), .0020 * math.cos(i * 1.3))) for i, p in enumerate(P)], .0022, 6)
from_bm("wire", bm, root, wr, smooth=60)
for i in range(9):                                              # a golden frame with a lit face on both sides
    x = -L / 2 + L * (i + .5) / 9; p = at(x); c = i % 2 == 0; R = .058 if c else .050; drop = .045 + (.035 if i % 4 == 1 else 0); z = p.z - drop - R; n = "crescent" if c else "star"
    out = crescent_pts(R, 25, 32) if c else star_pts(R); inn = crescent_in(R, .0055, 25, 32) if c else star_pts(R * .74)
    top = max(q for u, q in out if abs(u) < R * .12); t = math.radians((-14, 9, 5, -11, 0, 12, -6, 10, -9)[i]); bm = bmesh.new()
    bm_plate(bm, out, 0, 0, -.006, .006, 0, t); bm_plate(bm, inn, 0, 0, -.0078, .0078, 1, t); from_bm(f"{n}_{i+1}", bm, root, [gold_light(), lit], loc=(x, 0, z), smooth=20)
    tube(f"thread_{i+1}", [p, Vector((x, 0, z + top - .002))], .0012, root, br, 6)
bm = bmesh.new()
for i in range(10):
    x = -L / 2 + L * i / 9 + (.012 if i == 0 else -.012 if i == 9 else 0); bm_bulb(bm, at(x) - Vector((0, 0, .004)), .010, 0, 1)
from_bm("bulbs", bm, root, [lit, wr], smooth=80)
finish(a, {"02_crescent": dict(direction=(-.35, -1, .05), box=((-.18, -.02, -.36), (.22, .02, -.16)), lens=70), "03_end": dict(direction=(-.6, -1, .1), box=((-.92, -.02, -.22), (-.55, .02, .02)), lens=65)}, lift=1, hero=(-.35, -1, .02), exposure=-.5)
