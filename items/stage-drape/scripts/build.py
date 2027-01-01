"""A white cloth wall for behind the stage: three swags of cloth on a gold frame with small lights between them. 3.0 m wide, 2.2 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from party import *
a = args()
root = start("stage-drape")
g = gold(); iv = ivory(); sh = mat("fabric_sheer", "#fbf6ec", .8, alpha=.80, double=True); lt = mat("light_warm", "#fff0cf", .5, emit="#ffd58a", estr=7); W, H = 3.0, 2.2
for s in (-1, 1):
    k = "left" if s < 0 else "right"; box(f"foot_{k}", (.30, .44, .012), (s * (W / 2 - .15), 0, .0062), root, g, bevel=.002); cyl(f"pole_{k}", .0200, H - .0330, (s * (W / 2 - .03), 0, .0124), root, g, 28); lathe(f"ball_{k}", [(0, 0), (.020, 0), (.026, .010), (.030, .026), (.022, .046), (0, .054)], root, g, 28, loc=(s * (W / 2 - .03), 0, H - .0200))
rod("bar", .0170, W - .10, (0, 0, H - .060), root, g, 28, axis="x")
drape("cloth_back", -W / 2 + .07, W / 2 - .07, .012, H - .0785, root, iv, folds=30, depth=.030, y=.050, seed=2)
for i in range(3):
    c = (-1 + i) * .955; drape(f"swag_{i+1}", c - .45, c + .45, .012, H - .0785, root, sh, folds=10, depth=.030, y=-.040, seed=4 + i, gather=.62, nz=26)
    z = .012 + (H - .0905) * .45; lathe(f"tie_{i+1}", [(.100, -.030), (.172, -.030), (.178, -.020), (.178, .020), (.172, .030), (.100, .030), (.100, -.030)], root, mat("satin_gold", "#c9a86a", .45, sheen=.4), 40, loc=(c, -.040, z)).data.transform(Matrix.Diagonal((1, .30, 1, 1)))
bm = bmesh.new(); w = bmesh.new()
for i in range(13):
    x = -1.32 + .22 * i; bm_tube(w, [(x, .004, H - .078), (x, .004, .30)], .0009, 6)
    for j in range(13): blob(bm, (.011, .011, .015), (x, .003, H - .18 - .135 * j - .06 * (i % 2)), lump=0, sub=1)
from_bm("light_wires", w, root, mat("wire_gold", "#b39a62", .5)); from_bm("lights", bm, root, lt, smooth=60)
finish(a, {"02_cloth": dict(direction=(-.4, -1, .1), box=((-1.2, -.1, 1.2), (.1, .1, 2.5)), lens=60)}, hero=(-.45, -1, .12))
