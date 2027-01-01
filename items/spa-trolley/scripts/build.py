"""A small trolley for the massage room with two trays: rolled towels, oils and a bowl on top, more towels below."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from spa import *
a = args()
root = start("spa-trolley")
wd, br, tw = walnut(), brass(), mat("towel_sand", "#d9c6a8", .95, normal="linen_n.jpg", nstr=.5); W, D = .58, .38
for k, z in (("low", .200), ("high", .760)):
    box(f"tray_{k}", (W, D, .0200), (0, 0, z), root, wd, bevel=.003, grain="x")
    for s in (-1, 1): box(f"edge_{k}_{'front' if s < 0 else 'back'}", (W, .014, .050), (0, s * (D / 2 + .0072), z + .0100), root, wd, bevel=.003, grain="x"); box(f"edge_{k}_{'left' if s < 0 else 'right'}", (.014, D + .0284, .050), (s * (W / 2 + .0072), 0, z + .0100), root, wd, bevel=.003, grain="y")
for i, (x, y) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
    px, py = x * (W / 2 + .0240), y * (D / 2 - .030); cyl(f"post_{i+1}", .0090, .780, (px, py, .0800), root, br, 20, bev=.002)
    rod(f"wheel_{i+1}", .0320, .018, (px, py, .0320), root, dark(), 32, bev=.004, axis="x")
    for q in (-1, 1): box(f"fork_{i+1}_{1 if q < 0 else 2}", (.003, .022, .050), (px + q * .0118, py, .0480), root, br, bevel=.0005)
    box(f"fork_{i+1}_top", (.0266, .022, .006), (px, py, .0762), root, br, bevel=.0005)
for s in (-1, 1):
    x = s * (W / 2 + .024); tube(f"handle_{'left' if s < 0 else 'right'}", smooth_path([(x, -(D / 2 - .030), .860), (x, -(D / 2 - .040), .900), (x, -.10, .915), (x, .10, .915), (x, D / 2 - .040, .900), (x, D / 2 - .030, .860)], 6), .0085, root, br, 16)
Z = .7702
def roll(n, x, y, z, r, L, seed):                                      # a towel rolled up, its end shows the turns
    P = []; k = 64
    for i in range(k + 1): t = 2 * math.pi * 3.2 * i / k; q = .010 + (r - .012) * i / k; P.append((q * math.cos(t + seed), q * math.sin(t + seed)))
    O = []
    for i, (px, pz) in enumerate(P):
        j0, j1 = max(0, i - 1), min(k, i + 1); dx, dz = P[j1][0] - P[j0][0], P[j1][1] - P[j0][1]; l = math.hypot(dx, dz); O.append((px - dz / l * .0052, pz + dx / l * .0052, px + dz / l * .0052, pz - dx / l * .0052))
    prism(n, [(p[0], p[1]) for p in O] + [(p[2], p[3]) for p in O[::-1]], -L / 2, L / 2, root, tw, bevel=.0016, loc=(x, y, z + r), smooth=50)
R = .040
for i in range(3): roll(f"roll_high_{i+1}", -.225 + i * .084, .0, Z, R, .30, i * 1.3)
for i in range(2): roll(f"roll_high_{i+4}", -.183 + i * .084, .0, Z + .0710, R, .30, i * 1.7 + 2)
am, lb = mat("glass_amber", "#7a4a1c", .12, alpha=.85), mat("paper_label", "#f2ecdf", .8)
bottle("oil_one", .060, .085, Z, .024, .150, root, am, wd, label=lb); bottle("oil_two", .125, .085, Z, .024, .150, root, am, wd, label=lb); bottle("oil_three", .092, .020, Z, .020, .110, root, am, wd, label=lb)
lathe("bowl", [(0, 0), (.030, 0), (.034, .004), (.060, .030), (.072, .058), (.068, .058), (.056, .032), (.030, .008), (0, .007)], root, mat("stone_bowl", "#8d8a83", .7), 48, loc=(.195, -.060, Z))
bm = bmesh.new()
for i, (x, y) in enumerate(((.18, -.06), (.205, -.075), (.20, -.04))): blob(bm, (.046, .036, .020), (x, y, Z + .030 + .006 * i), (6 * i, 5, i * 50), i, .04)
from_bm("hot_stones", bm, root, mat("stone_basalt", "#45464a", .45), smooth=60)
pile("towels_low_one", .24, .30, .020, 7, -.140, 0, .2102, root, tw, seed=4); pile("towels_low_two", .24, .30, .020, 5, .140, 0, .2102, root, mat("towel_white", "#f4f1ea", .95, normal="linen_n.jpg", nstr=.5), seed=8)
finish(a, {"02_top": dict(direction=(-.4, -1, .8), box=((-.3, -.2, .74), (.3, .2, .95)), lens=65)}, hero=(-.55, -1, .45))
