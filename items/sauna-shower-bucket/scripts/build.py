"""A cold water bucket for after the sauna: it hangs on two arms from the wall and tips when you pull the chain. The back is on y = 0 and the foot of the chain is at z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from spa import *
a = args()
root = start("sauna-shower-bucket")
pn, st, br = pine(), steel(), brass(); Z = .860; Y = -.300
prism("board", rounded_rect(.52, .30, .020, 6, (0, Z)), -.0260, 0, root, pn, bevel=.004, grain="x")
for s in (-1, 1):
    k = "left" if s < 0 else "right"; prism(f"plate_{k}", rounded_rect(.050, .170, .010, 5, (s * .215, Z)), -.0310, -.0262, root, st, bevel=.001)
    prism(f"arm_{k}", [(-.0305, Z - .060), (-.0305, Z - .020), (Y, Z + .020), (Y - .020, Z + .010), (Y - .020, Z - .010), (Y, Z - .020)], s * .215 - .0040, s * .215 + .0040, root, st, plane="yz", bevel=.001)
pv = empty("bucket", root, (0, Y, Z)); N, H, B0 = 18, .260, -.170
bm = bmesh.new()
for i in range(N):
    t0, t1 = 2 * math.pi * (i + .03) / N, 2 * math.pi * (i + .97) / N; V = []
    for z, r in ((B0, .158), (B0 + H, .182)):
        for q in (r, r - .015): V += [bm.verts.new((q * math.cos(t), q * math.sin(t), z)) for t in (t0, t1)]
    for f in ((0, 1, 5, 4), (3, 2, 6, 7), (2, 0, 4, 6), (1, 3, 7, 5), (4, 5, 7, 6), (1, 0, 2, 3)): bm.faces.new([V[k] for k in f])
from_bm("staves", bm, root, pn, grain="z", smooth=0, parent=pv); cyl("bottom", .1455, .014, (0, 0, B0 + .020), root, pn, 48, parent=pv)
for k, z in (("low", .045), ("high", .200)):
    r = .158 + .024 * z / H; lathe(f"hoop_{k}", [(r - .001, z), (r + .0025, z), (r + .0042, z + .020), (r + .0008, z + .020), (r - .001, z)], root, br, 72, loc=(0, 0, B0), parent=pv)
for s in (-1, 1): rod(f"pin_{'left' if s < 0 else 'right'}", .0080, .056, (s * .196, 0, 0), root, st, 18, axis="x", parent=pv)
box("pull_bar", (.016, .016, .060), (0, -.186, B0 + H - .020), root, st, bevel=.003, parent=pv)
bm = bmesh.new(); z = B0 + H - .060; top = Z + z; i = 0                # the chain, link after link
while top - i * .0200 > .120:
    o = Vector((0, -.1905, z - i * .0200)); t = i % 2
    pts = [(p[0], 0, p[1]) if t else (0, p[0], p[1]) for p in rounded_rect(.0120, .0260, .0058, 3)]; bm_tube(bm, [Vector(p) + o for p in pts], .0015, 6, closed=True); i += 1
from_bm("chain", bm, root, st, parent=pv); zc = z - i * .0200
lathe("chain_handle", [(0, 0), (.010, 0), (.016, .010), (.016, .050), (.011, .085), (.007, .100), (0, .100)], root, pn, 24, loc=(0, -.1905, -Z), parent=pv); rod("chain_end", .0020, max(.01, Z + zc - .086), (0, -.1905, (zc + .012 - Z + .098) / 2), root, st, 8, parent=pv)
tube("pipe", smooth_path([(.12, 0, Z + .220), (.12, -.10, Z + .220), (.10, -.20, Z + .215), (.060, -.270, Z + .190), (.055, -.285, Z + .150)], 8), .0095, root, br, 16); rod("pipe_plate", .026, .008, (.12, -.0042, Z + .220), root, br, 32, bev=.002, axis="y")
finish(a, {"02_bucket": dict(direction=(-.5, -1, .25), box=((-.25, -.5, .65), (.25, 0, 1.1)), lens=65)}, hero=(-.6, -1, .25), lift=.3)
