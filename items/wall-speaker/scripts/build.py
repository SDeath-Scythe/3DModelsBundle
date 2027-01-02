"""A small pale grey speaker for outside, on a bent metal bracket that is screwed to the wall."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("wall-speaker")
g, gr, b = mat("plastic_grey", "#cfccc5", .55), mat("metal_grille", "#b5b2ab", .5, metal=.3), mat("steel_painted", "#bdbab3", .5, metal=.2)
box("wall_plate", (.060, .006, .110), (0, -.003, 0), root, b, bevel=.0015)
for i, z in enumerate((-.040, .040)): lathe(f"screw_{i+1}", [(0, 0), (.0055, 0), (.0050, -.0025), (0, -.0032)][::-1], root, steel(), 16, loc=(0, -.0061, z), axis="y")
rod("arm", .0090, .0438, (0, -.0281, 0), root, b, 20, axis="y")
e = empty("speaker", root, (0, -.135, 0)); W, H, D = .235, .150, .150
loft("box", [[Vector((x, y, z)) for x, z in rounded_rect(W * f, H * f, .020 * f, 6)] for y, f in ((D / 2, .74), (D / 2 - .010, .80), (D / 2 - .060, .97), (-D / 2 + .012, 1), (-D / 2 + .004, .985), (-D / 2 + .0035, .93))], root, g, cap=True, dome=0, parent=e)
prism("grille_plate", rounded_rect(W * .925, H * .89, .014, 6), -D / 2 + .0008, -D / 2 + .0033, root, gr, plane="xz", parent=e)
for i in range(21): box(f"grille_rib_{i+1:02d}", (W * .90 if 1 < i < 19 else W * .84, .0020, .0032), (0, -D / 2 - .0003, -H * .41 + i * H * .041), root, gr, bevel=.0007, parent=e)
h = H / 2 + .0130; C = [(0, -.0066, h)] + [(0, .071 + .012 * math.sin(t), h - .012 + .012 * math.cos(t)) for t in [math.pi / 2 * i / 6 for i in range(7)]]
sweep("bracket", C + [(x, y, -z) for x, y, z in C[::-1]], flat(.004, .030, .0008, 2), root, b, up=(1, 0, 0), parent=e)
for n, s in (("top", 1), ("bottom", -1)):
    rod(f"knob_{n}", .0125, .0100, (0, .010, s * (H / 2 + .0202)), root, black(), 20, bev=.002, parent=e)
    rod(f"bolt_{n}", .0045, .0180, (0, .010, s * (H / 2 + .0019)), root, steel(), 12, parent=e)
finish(a, {"02_closeup_grille": dict(direction=(-.6, -1, .25), box=((-.12, -.22, -.08), (.02, -.15, .08)), lens=70),
           "03_closeup_bracket": dict(direction=(-1, -.1, .45), lens=65)}, hero=(-.8, -1, .15), lift=.8)
