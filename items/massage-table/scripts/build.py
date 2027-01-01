"""A massage table with a walnut base, a soft top with a face cradle at the far end, a folded blanket and a bolster. 0.74 x 2.15 m."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from spa import *
a = args()
root = start("massage-table")
wd, top, tw, st = walnut(), mat("leather_cream", "#e9e0d0", .55, normal="velvet_n.jpg", nstr=.15, coat=.1), mat("towel_sand", "#d9c6a8", .95, normal="linen_n.jpg", nstr=.5), steel()
W, L, H = .74, 1.84, .70; cy = -.12
box("plinth", (W - .22, L - .50, .0600), (0, cy, .0300), root, dark(), bevel=.003)
box("cabinet", (W - .12, L - .40, .4600), (0, cy, .2904), root, wd, bevel=.006, grain="y")
for s in (-1, 1):
    k = "left" if s < 0 else "right"
    for i in range(3):
        y = cy + (i - 1) * .470; box(f"front_{k}_{i+1}", (.014, .455, .430), (s * ((W - .12) / 2 + .0062), y, .2900), root, wd, bevel=.003, grain="y"); rod(f"pull_{k}_{i+1}", .0050, .16, (s * ((W - .12) / 2 + .0240), y, .430), root, brass(), 14, axis="y")
box("deck", (W - .04, L - .04, .0300), (0, cy, .5358), root, wd, bevel=.004, grain="y")
prism("mattress", rounded_rect(W, L, .070, 8, (0, cy)), .5510, .6500, root, top, plane="xy", bevel=.030, seg=4)
for s in (-1, 1): rod(f"cradle_rod_{'left' if s < 0 else 'right'}", .0080, .200, (s * .100, L / 2 + cy + .070, .590), root, st, 16, axis="y")
U = []; n = 40
for i in range(n + 1):
    t = math.radians(-58 + 296 * i / n); U.append((.115 * math.cos(t), L / 2 + cy + .175 + .125 * math.sin(t), .618))
tube("face_cradle", U, .044, root, top, 24)
bm = bmesh.new(); blob(bm, (.088, .088, .088), U[0], lump=0); blob(bm, (.088, .088, .088), U[-1], lump=0); from_bm("cradle_ends", bm, root, top, smooth=60)
rod("bolster", .070, W - .10, (0, cy - .52, .7180), root, tw, 40, bev=.024, axis="x")
pile("blanket", W - .10, .34, .020, 3, 0, cy - .20, .6495, root, tw, seed=3)
finish(a, {"02_cradle": dict(direction=(-.6, -.4, .8), box=((-.3, .6, .5), (.3, 1.15, .7)), lens=65)}, hero=(-1, -.75, .55))
