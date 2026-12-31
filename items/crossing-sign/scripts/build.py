"""A pedestrian crossing sign, 2.7 m high: a blue square with a white triangle and a walking figure, on a steel post."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *

a = args()
root = start("crossing-sign")
st, blue_, wh, blk = galv(), mat("sign_blue", "#1f5a9c", .35, coat=.3), mat("sign_white", "#f4f4f1", .35), mat("sign_black", "#1c1d1f", .5)
cyl("footing", .14, .04, (0, 0, 0), root, concrete(), 40, bev=.008)
cyl("post", .030, 2.66, (0, 0, .04), root, st, 32)
Z, S = 2.36, .62
loft("plate", [[Vector((x, y, Z + v)) for x, v in rounded_rect(S - d, S - d, .05, 6)] for y, d in ((-.046, 0), (-.0385, 0), (-.036, .006))], root, st, smooth=30)
loft("face", [[Vector((x, y, Z + v)) for x, v in rounded_rect(S - .02, S - .02, .042, 6)] for y in (-.0472, -.044)], root, blue_, smooth=30)
for i, z in enumerate((-.18, .18)): box(f"clip_{i+1}", (.16, .046, .028), (0, -.013, Z + z), root, st, bevel=.003)
def flat(name, polys, y, m):
    bm = bmesh.new()
    for p in polys: bm_prism(bm, [(x, Z + v) for x, v in p], y, -.045)
    from_bm(name, bm, root, m, smooth=0)
flat("triangle", [[(-.255, -.215), (.255, -.215), (0, .235)]], -.0482, wh)
def limb(*q, w=.030):                             # a bent bar with the same width all along
    out = []
    for (x0, y0), (x1, y1) in zip(q, q[1:]): L = math.hypot(x1 - x0, y1 - y0); nx, ny = -(y1 - y0) / L * w / 2, (x1 - x0) / L * w / 2; out.append([(x0 + nx, y0 + ny), (x1 + nx, y1 + ny), (x1 - nx, y1 - ny), (x0 - nx, y0 - ny)])
    return out
head = [[(.004 + .024 * math.cos(t), .098 + .024 * math.sin(t)) for t in (2 * math.pi * i / 16 for i in range(16))]]
flat("walker", head + [[(-.026, .062), (.022, .066), (.018, -.045), (-.020, -.045)]] + limb((-.004, -.040), (.040, -.105), (.052, -.180), w=.026) + limb((-.004, -.040), (-.034, -.110), (-.082, -.170), w=.026) + limb((.012, .055), (.058, .010), (.070, -.030), w=.018) + limb((-.016, .055), (-.056, .005), (-.052, -.035), w=.018)
     + [[(-.150 + .075 * i, -.206), (-.105 + .075 * i, -.206), (-.105 + .075 * i, -.190), (-.150 + .075 * i, -.190)] for i in range(5)], -.0492, blk)

finish(a, {
    "02_closeup_face": dict(direction=(-.4, -1, .1), box=((-.31, -.06, 2.05), (.31, .03, 2.67)), lens=65),
    "03_behind": dict(direction=(-.6, 1, .1), box=((-.31, -.06, 2.05), (.31, .03, 2.67)), lens=65),
}, hero=(-.5, -1, .1))
