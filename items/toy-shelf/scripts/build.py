"""A low open shelf with six boxes for toys, and a few toys on top. 1.20 x 0.36 m, 0.78 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from play import *
a = args()
root = start("toy-shelf")
wd, cr = wood(), paint("cream"); W, D, H, T = 1.20, .36, .78, .020; n = 3
for s in (-1, 1): box(f"side_{'left' if s < 0 else 'right'}", (T, D, H - T - .0004), (s * (W - T) / 2, -D / 2, (H - T) / 2), root, cr, bevel=.004, seg=3)
box("top", (W, D + .006, T), (0, -D / 2, H - T / 2), root, wd, bevel=.005, seg=3); w = (W - 2 * T - .0008) ; hs = (.040, .400)
for i, z in enumerate(hs): box(f"shelf_{i+1}", (w, D - .010, T), (0, -D / 2 + .002, z), root, cr, bevel=.002)
box("back", (w, .008, H - T - .0600), (0, -.0060, .0510 + (H - T - .0600) / 2), root, cr, bevel=0); box("plinth", (w, .016, .0290), (0, -D + .050, .0146), root, wd, bevel=.001); cw = (w - 2 * T) / 3
for j, (z0, z1) in enumerate(((.0504, .3896), (.4104, H - T - .0004))):
    for s in (-1, 1): box(f"divider_{j+1}_{1 if s < 0 else 2}", (T, D - .022, z1 - z0), (s * (cw + T) / 2, -D / 2 - .003, (z0 + z1) / 2), root, cr, bevel=.002)
ks = ("coral", "mustard", "sky", "sage", "rose", "coral"); r = random.Random(3)
for i in range(6):                                                     # soft boxes that stand in the shelf
    x = (i % 3 - 1) * (cw + T); z = (.0506, .4106)[i // 3]; bw, bd, bh = cw - .030, D - .060, .225; m = foam(ks[i]); y0 = -D / 2 - .010
    box(f"bin_floor_{i+1}", (bw - .014, bd - .014, .008), (x, y0, z + .0044), root, m, bevel=.001)
    for s in (-1, 1): box(f"bin_side_{i+1}_{1 if s < 0 else 2}", (.0060, bd - .0124, bh), (x + s * (bw / 2 - .003), y0, z + bh / 2), root, m, bevel=.002)
    F = rr(bw, bh, .004, (x, z + bh / 2), 2); holed(f"bin_front_{i+1}", F, [rr(.100, .030, .014, (x, z + bh - .050))], y0 - bd / 2, y0 - bd / 2 + .006, root, m, bevel=.0015); box(f"bin_back_{i+1}", (bw, .006, bh), (x, y0 + bd / 2 - .003, z + bh / 2), root, m, bevel=.002)
    bm = bmesh.new()
    for k in range(7): blob(bm, (.085, .085, .080), (x + (k % 3 - 1) * .095 + r.uniform(-.01, .01), y0 + (k // 3 - 1) * .078 + .02, z + bh - .045 + r.uniform(-.01, .012)), lump=.01, seed=k, sub=2)
    from_bm(f"bin_toys_{i+1}", bm, root, paint(ks[(i + 2) % 6]), smooth=70)
# on top: a stacking ring tower, a small train and a ball
Z = H + .0002; lathe("tower_foot", [(0, 0), (.065, 0), (.068, .004), (.066, .016), (.012, .018), (.011, .200), (0, .204)], root, wd, 44, loc=(-.42, -.18, Z))
for i, (R_, k) in enumerate(((.060, "coral"), (.052, "mustard"), (.045, "sage"), (.038, "sky"), (.031, "rose"))): lathe(f"tower_ring_{i+1}", [((R_ + .0125) / 2 + (R_ - .0125) / 2 * math.cos(t), .0160 + .0150 * math.sin(t)) for t in (2 * math.pi * j / 20 for j in range(20))] + [(R_, .0160)], root, paint(k), 44, loc=(-.42, -.18, Z + .0190 + .0322 * i), smooth=80)
blob_ = bmesh.new(); blob(blob_, (.034,) * 3, (-.42, -.18, Z + .2080), lump=0, sub=2); from_bm("tower_head", blob_, root, paint("coral"), smooth=80)
def wheel(nm, x, y, z, R_): rod(nm, R_, .012, (x, y, z + R_), root, paint("mustard"), 28, bev=.003, axis="y")
for i, (x, k) in enumerate(((-.05, "sky"), (.10, "sage"), (.25, "coral"))):
    box(f"car_{i+1}", (.120, .060, .022), (x, -.18, Z + .0310), root, wd, bevel=.005, seg=3)
    for s in (-1, 1):
        for q in (-1, 1): wheel(f"wheel_{i+1}_{1 if s < 0 else 2}_{1 if q < 0 else 2}", x + q * .036, -.18 + s * .0366, Z, .018)
    if i: box(f"load_{i+1}", (.090, .050, .046), (x, -.18, Z + .0654), root, paint(k), bevel=.006, seg=3)
    if i < 2: rod(f"coupling_{i+1}", .003, .0296, (x + .075, -.18, Z + .0300), root, dark(), 10, axis="x")
rod("boiler", .024, .070, (-.072, -.18, Z + .0664), root, paint("sky"), 36, bev=.005, axis="x"); box("cab", (.042, .056, .070), (-.0140, -.18, Z + .0774), root, paint("coral"), bevel=.005, seg=3); cyl("chimney", .009, .028, (-.090, -.18, Z + .0880), root, dark(), 20, bev=.002)
bm = bmesh.new(); blob(bm, (.130,) * 3, (.47, -.18, Z + .0650), lump=0, sub=3); from_bm("ball", bm, root, paint("mustard"), smooth=80)
finish(a, {"02_top": dict(direction=(-.3, -1, .6), box=((-.5, -.3, .78), (.4, -.1, 1.0)), lens=60)}, hero=(-.5, -1, .45))
