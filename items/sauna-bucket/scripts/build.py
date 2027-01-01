"""A wooden sauna bucket with brass hoops and a rope handle, and a ladle that stands in it."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from spa import *
a = args()
root = start("sauna-bucket")
pn, br = pine(), brass(); N, H = 18, .250
bm = bmesh.new()
for i in range(N):                                                     # staves that lean out a little
    t0, t1 = 2 * math.pi * (i + .03) / N, 2 * math.pi * (i + .97) / N; V = []
    for z, r in ((0, .118), (H, .142)):
        for q in (r, r - .013): V += [bm.verts.new((q * math.cos(t), q * math.sin(t), z + (.0015 * (i % 2) if z else 0))) for t in (t0, t1)]
    for f in ((0, 1, 5, 4), (3, 2, 6, 7), (2, 0, 4, 6), (1, 3, 7, 5), (4, 5, 7, 6), (1, 0, 2, 3)): bm.faces.new([V[k] for k in f])
from_bm("staves", bm, root, pn, grain="z", smooth=0)
cyl("bottom", .1070, .0120, (0, 0, .0200), root, pn, 48); cyl("water", .1215, .0020, (0, 0, .1700), root, water(), 48)
for k, z in (("low", .050), ("high", .190)):
    r = .118 + .024 * z / H; lathe(f"hoop_{k}", [(r - .001, z), (r + .0022, z), (r + .0040, z + .018), (r + .0008, z + .018), (r - .001, z)], root, br, 72)
for s in (-1, 1): prism(f"ear_{'left' if s < 0 else 'right'}", rounded_rect(.040, .085, .012, 5), -.0070, .0070, root, pn, plane="yz", bevel=.002, loc=(s * .1480, 0, .2560), grain="z")
rope = mat("rope", "#cdb58a", .9)
tube("handle", smooth_path([(-.171, 0, .276), (-.140, 0, .276), (-.128, 0, .300), (-.095, 0, .368), (0, 0, .405), (.095, 0, .368), (.128, 0, .300), (.140, 0, .276), (.171, 0, .276)], 8), .0062, root, rope, 12)
bm = bmesh.new(); blob(bm, (.022, .022, .022), (-.170, 0, .276), lump=.05); blob(bm, (.022, .022, .022), (.170, 0, .276), lump=.05); from_bm("knots", bm, root, rope)
g = empty("ladle", root, (.020, -.020, .060)); g.rotation_euler = (math.radians(14), math.radians(-17), 0)
lathe("ladle_cup", [(0, 0), (.026, 0), (.036, .008), (.040, .024), (.040, .052), (.0382, .052), (.0382, .025), (.0345, .010), (.025, .0018), (0, .0018)], root, br, 40, parent=g)
box("ladle_handle", (.020, .009, .420), (0, .0440, .2450), root, pn, bevel=.003, grain="z", parent=g); rod("ladle_pin", .0035, .016, (0, .0400, .045), root, br, 12, axis="y", parent=g)
finish(a, {"02_ladle": dict(direction=(-.3, -1, .9), box=((-.14, -.14, .1), (.14, .14, .28)), lens=70)}, hero=(-.5, -1, .6))
