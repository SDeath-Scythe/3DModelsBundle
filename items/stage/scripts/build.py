"""Stage, 4.8 x 2.4 m and 40 cm high: four carpeted decks on metal legs, with an aluminium edge and a black pleated skirt on the front and both sides. The back stands against a wall."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from cloth import *
a = args()
root = start("stage")
carpet = mat("carpet_charcoal", "#4b4a4d", .95, normal="velvet_n.jpg", nstr=.6, sheen=.2)
alu = mat("metal_aluminium", "#c5c8cb", .35, metal=1)
black = mat("fabric_black", "#17171a", .75, normal="linen_n.jpg", nstr=.15, sheen=.25, double=True)
ply = mat("wood_pine", "#c9a77a", .6)
rub = mat("rubber_black", "#151516", .7)
X, Y, H = 2.40, 1.20, .400
E = .020
n = 0
for sx in (-1, 1):
    for sy in (-1, 1):
        n += 1; cx, cy = sx * 1.2, sy * .6; w, d = 2.4 - .001, 1.2 - .001
        box(f"deck_board_{n}", (w - 2 * E, d - 2 * E, .018), (cx, cy, H - .0150), root, ply, bevel=0)
        box(f"deck_carpet_{n}", (w - 2 * E - .0004, d - 2 * E - .0004, .0058), (cx, cy, H - .0029), root, carpet, bevel=.001, seg=1, uv=.35)
        for s, (ww, dd, x, y) in dict(front=(w, E, 0, -(d - E) / 2), back=(w, E, 0, (d - E) / 2), left=(E, d - 2 * E - .0004, -(w - E) / 2, 0), right=(E, d - 2 * E - .0004, (w - E) / 2, 0)).items():
            box(f"deck_edge_{n}_{s}", (ww, dd, .075), (cx + x, cy + y, H - .0372), root, alu, bevel=.0012, seg=1)
        for i, (lx, ly) in enumerate(((-1.10, -.50), (1.10, -.50), (-1.10, .50), (1.10, .50))):
            cyl(f"leg_{n}_{i+1}", .024, H - .036, (cx + lx, cy + ly, .012), root, alu, 20)
            lathe(f"foot_{n}_{i+1}", [(0, .0005), (.030, .0005), (.030, .012), (.0245, .020), (.0245, .0118), (0, .0118)], root, rub, 20, loc=(cx + lx, cy + ly, 0))
f = [(-X, Y - .004), (-X, -Y), (X, -Y), (X, Y - .004)]
skirt("skirt", f, .004, H - .030, root, black, pleat=.075, depth=.016, closed=False)
finish(a, {
    "02_closeup_corner": dict(direction=(-.8, -1, .6), box=((-2.43, -1.23, 0), (-1.7, -.7, .42)), lens=60),
    "03_carpet": dict(direction=(-.3, -1, .8), box=((-.4, -.4, .36), (.4, .4, .42)), lens=60),
}, hero=(-.6, -1, .45))
