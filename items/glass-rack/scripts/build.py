"""A brass rack that hangs from the ceiling over the bar, with sixteen wine glasses upside down. 1.20 x 0.40 m, 0.75 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from bar import *
a = args()
root = start("glass-rack")
br = brass(); gl, sd, rm = mat("glass_bowl", "#f4f9f8", .03, alpha=.16, double=True, coat=.7), solid(), rim(); W, D, Z = 1.20, .40, -.55
for i, (x, y) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
    X, Y = x * (W / 2 - .05), y * (D / 2 - .0060); cyl(f"rod_{i+1}", .0060, -Z - .0102, (X, Y, Z + .0060), root, br, 18); lathe(f"plate_{i+1}", [(0, 0), (.026, 0), (.026, -.004), (.012, -.010), (0, -.010)], root, br, 32, loc=(X, Y, 0))
for s in (-1, 1): box(f"side_{'front' if s < 0 else 'back'}", (W, .012, .012), (0, s * (D / 2 - .0060), Z), root, br, bevel=.002); box(f"end_{'left' if s < 0 else 'right'}", (.012, D - .0244, .012), (s * (W / 2 - .0060), 0, Z), root, br, bevel=.002)
n = 4; ys = [-.140 + .0933 * i for i in range(n)]
for i, y in enumerate(ys):
    for s in (-1, 1): box(f"rail_{i+1}_{1 if s < 0 else 2}", (W - .0244, .0200, .0040), (0, y + s * .0185, Z - .0036), root, br, bevel=.0008)
foot = [(0, 0), (.0340, 0), (.0350, .0010), (.0340, .0022), (.0200, .0044), (.0070, .0080), (.0040, .0150), (.0036, .0400), (.0036, .0700), (.0050, .0820), (.0090, .0880), (0, .0880)]
B_ = [(.0070, 0), (.0210, .0040), (.0320, .0140), (.0385, .0300), (.0400, .0450), (.0385, .0650), (.0350, .0850), (.0325, .0980)]
bf, bb, br_ = bmesh.new(), bmesh.new(), bmesh.new(); t_ = .0011
inn = [(max(r - t_, .0015), max(z, .0024)) for r, z in B_[::-1]]
for i, y in enumerate(ys):
    for j in range(4):
        x = -.44 + .293 * j + (.06 if i % 2 else 0) - .03; top = Z - .0014 + .0023                # the foot rests on its two rails
        bm_lathe(bf, [(r, -z) for r, z in foot], 40, (x, y, top)); bm_lathe(bb, [(r, -z) for r, z in [(0, 0)] + B_ + [(.0319, .0984)] + inn + [(0, .0024)]], 40, (x, y, top - .0881))
from_bm("glass_feet", bf, root, sd, smooth=60); from_bm("glass_bowls", bb, root, gl, smooth=60)
finish(a, {"02_glasses": dict(direction=(-.5, -1, -.15), box=((-.6, -.2, -.78), (-.1, .2, -.5)), lens=70)}, hero=(-.5, -1, -.25), lift=4)
