"""A branch of white duct that leaves the main duct, bends down and ends in a round outlet with rings. A rod holds the bend from the ceiling."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("duct-outlet")
R, C, B = .155, -.45, .24; m = mat("paint_white", "#f1efea", .55); s = steel()
P = [Vector((.93, 0, C)), Vector((.60, 0, C))] + [Vector((B + .02 - B * math.sin(t) - .02, 0, C - B + B * math.cos(t))) for t in [math.pi / 2 * i / 12 for i in range(13)]] + [Vector((0, 0, C - B - .030))]
tube("branch", P, R, root, m, 48)
for i, x in enumerate((.56,)): lathe(f"joint_{i+1}", [(R + .0004, x - .016), (R + .006, x - .012), (R + .007, x), (R + .006, x + .012), (R + .0004, x + .016), (R + .0004, x - .016)], root, m, 48, (0, 0, C), "x")
bm = bmesh.new(); V = []; XD = 1.091                                                    # a saddle that follows the round side of the big duct
for i in range(64):
    t = 2 * math.pi * i / 64; V.append([bm.verts.new((XD - math.sqrt(e * e - (q * math.sin(t)) ** 2), q * math.cos(t), C + q * math.sin(t))) for q, e in ((R + .0004, .2510), (R + .036, .2510), (R + .036, .2550), (R + .010, .2560), (R + .0004, .2640))])
for i in range(64):
    for j in range(5): bm.faces.new((V[i][j], V[i][(j + 1) % 5], V[(i + 1) % 64][(j + 1) % 5], V[(i + 1) % 64][j]))
from_bm("saddle", bm, root, m, smooth=40)
Z = C - B - .030                                                                         # where the outlet starts
lathe("outlet", [(R + .0004, Z + .020), (R + .006, Z + .020), (R + .006, Z - .006), (.222, Z - .050), (.228, Z - .054), (.226, Z - .060), (.218, Z - .058), (R - .002, Z - .012), (R + .0004, Z - .006), (R + .0004, Z + .020)], root, m, 56)
lathe("outlet_dark", [(0, Z - .0135), (R - .0025, Z - .0135), (R - .0025, Z - .0125), (0, Z - .0125)], root, mat("inside_dark", "#26262a", .95), 48)
for i, q in enumerate((.168, .128, .088, .048)):
    lathe(f"ring_{i+1}", [(q - .024, Z - .020), (q, Z - .052), (q + .0035, Z - .0535), (q + .0035, Z - .0510), (q - .020, Z - .018), (q - .024, Z - .020)], root, m, 48)
lathe("ring_middle", [(0, Z - .052), (.014, Z - .050), (.020, Z - .042), (.016, Z - .024), (0, Z - .022)], root, m, 32)
for t in (0, 1): box(f"ring_bar_{t+1}", ((.330, .004)[t], (.004, .330)[t], .005), (0, 0, Z - (.0178, .0230)[t]), root, m, bevel=0)
x = .34; lathe("strap", [(R + .0004, x - .0125), (R + .0024, x - .0125), (R + .0024, x + .0125), (R + .0004, x + .0125), (R + .0004, x - .0125)], root, s, 48, (0, 0, C), "x")
box("strap_tab", (.025, .010, .050), (x, 0, C + R + .0265), root, s, bevel=.001); rod("strap_bolt", .0055, .026, (x, 0, C + R + .034), root, s, 12, .001, "y")
z0 = C + R + .046; rod("drop_rod", .0045, -z0 - .004, (x, 0, (z0 - .004) / 2), root, s, 12); cyl("ceiling_cup", .020, .012, (x, 0, -.0124), root, s, 20, .002)
finish(a, {"02_closeup_rings": dict(direction=(-.4, -.8, -1), box=((-.23, -.23, Z - .06), (.23, .23, Z)), lens=65),
           "03_closeup_join": dict(direction=(1.2, -1, .1), box=((.25, -.2, -.65), (.9, .2, -.05)), lens=65)}, hero=(-.7, -1, -.45), lift=3)
