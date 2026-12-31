"""Standing sign with the words Ramadan Kareem in raised gold letters under a horseshoe arch, with a crescent and small lights."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from ramadan import *

a = args()
root = start("ramadan-sign")
br, lit, nv, wd = gold(), warm(), navy(), cedar(); HW, SPR, R, CZ = .330, .56, .335, .110
A = arc(R, CZ, 64); fw = A[0][0]; T = .030
def shape(o): return [(fw + o * .95, .070 - o)] + [((R + o) * p[0] / R, SPR + CZ + (p[1] - CZ) * (R + o) / R) for p in A] + [(-fw - o * .95, .070 - o)]
prism("frame", shape(.030), -T / 2, T / 2, root, wd, bevel=.004, smooth=30, uv=.8, grain="z")
prism("gold_line", shape(.004), -T / 2 - .003, T / 2 + .003, root, br, bevel=.001, smooth=30)
prism("field", shape(-.008), -T / 2 - .005, T / 2 + .005, root, nv, bevel=.001, smooth=30)
box("foot", (2 * fw + .16, .190, .034), (0, 0, .017), root, wd, bevel=.006, uv=.8, grain="x"); box("foot_step", (2 * fw + .09, .110, .020), (0, 0, .0435), root, wd, bevel=.004, uv=.8, grain="x")
F = -T / 2 - .0045
words("word_ramadan", "رمضان", root, gold_light(), width=.47, depth=.016, loc=(.0, F, .625), bevel=.0009)
words("word_kareem", "كريم", root, gold_light(), width=.38, depth=.016, loc=(-.01, F, .330), bevel=.0009)
prism("crescent", crescent_pts(.060, 25, 40), F - .010, F, root, gold_light(), bevel=.0015, loc=(0, 0, .885), smooth=30); prism("star", star_pts(.018), F - .008, F, root, lit, bevel=.0008, loc=(.027, 0, .886), smooth=20)
bm = bmesh.new()
for i in range(29):                                             # lights round the arch, in the wood
    t = -math.asin(CZ / R) + (math.pi + 2 * math.asin(CZ / R)) * i / 28; q = R + .017
    for s in (-1, 1): bm_lathe(bm, [(.0062, 0), (.0056, s * .003), (.0034, s * .0055), (0, s * .0064)], 10, (q * math.cos(t), s * (T / 2 - .0002), SPR + CZ + q * math.sin(t)), axis="y")
from_bm("lights", bm, root, lit, smooth=60)
bm = bmesh.new()
for x, z, r in ((-.20, .80, .013), (.21, .79, .010), (-.245, .70, .008), (.250, .70, .012), (-.14, .455, .009), (.225, .470, .011), (-.235, .46, .012), (.20, .175, .010), (-.235, .185, .012), (.03, .150, .008)): bm_plate(bm, star_pts(r, 4, .38), x, z, F - .003, F)
from_bm("small_stars", bm, root, gold_light(), smooth=20)
finish(a, {"02_words": dict(direction=(-.3, -1, .05), box=((-.27, -.04, .45), (.27, 0, .80)), lens=70), "03_top": dict(direction=(-.4, -1, .15), box=((-.2, -.04, .74), (.2, .02, 1.05)), lens=65)}, exposure=-.45, hero=(-.4, -1, .15))
