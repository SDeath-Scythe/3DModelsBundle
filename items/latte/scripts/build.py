"""A sage cup of milk coffee with a leaf drawn in the foam, on a saucer with a small spoon."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from dishes import *

a = args()
root = start("latte")
g = clay("#aab39f"); lathe("saucer", [(0, .0030), (.0270, .0030), (.0285, 0), (.0320, 0), (.0400, .0036), (.0620, .0098), (.0740, .0140), (.0745, .0153), (.0735, .0160), (.0600, .0132), (.0400, .0076), (.0330, .0066), (.0300, .0058), (0, .0058)], root, g, 96, uv=.12); z = .0060
O = smooth_path([(.0262, .0016, 0), (.0360, .0095, 0), (.0440, .0250, 0), (.0470, .0420, 0), (.0478, .0585, 0)], 6); I = smooth_path([(.0444, .0585, 0), (.0437, .0420, 0), (.0405, .0260, 0), (.0330, .0130, 0), (.0240, .0070, 0)], 6)
lathe("cup", [(0, .0018), (.0205, .0018), (.0220, 0), (.0246, 0)] + [p[:2] for p in O] + [(.0474, .0598), (.0461, .0604), (.0449, .0597)] + [p[:2] for p in I] + [(0, .0064)], root, g, 88, (0, 0, z), uv=.12)
bm = bmesh.new(); uv = bm.loops.layers.uv.new("UVMap"); rr_ = .0446; zc = z + .0535; G = [[bm.verts.new((0, 0, zc + .0012))]] + [[bm.verts.new((rr_ * f * math.cos(t), rr_ * f * math.sin(t), zc + .0012 * (1 - f * f) + .0008 * max(0, (f - .9) / .1))) for t in [2 * math.pi * j / 64 for j in range(64)]] for f in (.3, .6, .85, .95, 1)]
for j in range(64): bm.faces.new((G[0][0], G[1][j], G[1][(j + 1) % 64])); [bm.faces.new((p[j], q[j], q[(j + 1) % 64], p[(j + 1) % 64])) for p, q in zip(G[1:], G[2:])]
for f in bm.faces:
    for l in f.loops: l[uv].uv = (l.vert.co.x / rr_ / 2 + .5, l.vert.co.y / rr_ / 2 + .5)
ob = from_bm("coffee", bm, root, mat("latte_leaf", "#ffffff", .62, tex="latte_leaf.jpg"), smooth=180, keep_uv=True); ob.data.transform(Matrix.Rotation(-.45, 4, "Z"))
bm = bmesh.new(); bm_spoon(bm, .104); ob = from_bm("spoon", bm, root, steel(), smooth=50); ob.data.transform(Matrix.Translation((.0520, -.067, .0166)) @ Matrix.Rotation(1.51, 4, "Z") @ Matrix.Rotation(-.030, 4, "Y"))
finish(a, {"02_closeup_leaf": dict(direction=(-.2, -1, 1.5), box=((-.048, -.048, .04), (.048, .048, .07)), lens=70),
           "03_closeup_spoon": dict(direction=(.7, -1, .6), box=((.03, -.07, 0), (.08, .07, .04)), lens=65)}, hero=(-.35, -1, .95))
