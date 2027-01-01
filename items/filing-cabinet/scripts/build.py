"""A steel cabinet with four drawers for paper files; the top one opens. 0.46 x 0.6 m, 1.32 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from plant import *
a = args()
root = start("filing-cabinet")
m, z = steel("light"), zinc(); W, D, H = .46, .60, 1.32; hh = .302
for s in (-1, 1): box(f"side_{'left' if s < 0 else 'right'}", (.016, D - .022, H - .0420), (s * (W - .016) / 2, .0110, .0210 + (H - .0420) / 2 + .0002), root, m, bevel=.002)
box("back", (W - .0328, .010, H - .0420), (0, D / 2 - .0050, .0212 + (H - .0420) / 2), root, m, bevel=0); box("top", (W, D, .0200), (0, 0, H - .0100), root, m, bevel=.004, seg=3); box("plinth", (W - .010, D - .060, .0206), (0, .020, .0104), root, steel("dark"), bevel=.002)
for i in range(3): box(f"rail_{i+1}", (W - .0328, .030, .008), (0, -D / 2 + .0400, .0250 + (hh + .0165) * (i + 1) - .0080), root, m, bevel=0)
pp = mat("folder", "#d9c08c", .85); r = random.Random(2)
for i in range(4):
    zz = .0260 + (hh + .0165) * i; p = empty(f"drawer_{i+1}", root, (0, -D / 2, zz)); box(f"front_{i+1}", (W - .006, .0200, hh + .010), (0, .0100, hh / 2 + .004), root, m, bevel=.004, seg=3, parent=p); box(f"pull_{i+1}", (.130, .020, .012), (0, -.0102, hh * .60), root, z, bevel=.004, seg=3, parent=p); box(f"label_frame_{i+1}", (.090, .0040, .044), (0, -.0021, hh * .80), root, z, bevel=.001, parent=p); box(f"label_{i+1}", (.078, .0010, .032), (0, -.0048, hh * .80), root, mat("paper_white", "#fbfaf5", .85), bevel=0, parent=p)
    text(("GUESTS", "SUPPLIERS", "STAFF", "ARCHIVE")[3 - i], .0110, f"label_words_{i+1}", root, steel("black"), (0, -.0057, hh * .80), depth=.0006, parent=p)
    if i == 3:                                                         # only the drawer that opens has an inside
        box("tray_floor", (W - .060, D - .070, .004), (0, .0206 + (D - .070) / 2, .0180), root, m, bevel=0, parent=p)
        for s in (-1, 1): box(f"tray_side_{1 if s < 0 else 2}", (.004, D - .070, .160), (s * (W - .056) / 2, .0206 + (D - .070) / 2, .0960), root, m, bevel=0, parent=p)
        for k in range(16): box(f"folder_{k+1}", (.330, .0040, .225 + .006 * (k % 3)), (0, .060 + .029 * k, .0204 + (.225 + .006 * (k % 3)) / 2), root, pp if k % 4 else mat("folder_green", "#8fb39b", .85), bevel=0, parent=p)
lathe("lock", [(0, 0), (.010, 0), (.010, -.005), (0, -.006)], root, z, 24, axis="y", loc=(W / 2 - .050, -D / 2 - .0002, H - .0600))
finish(a, {"02_labels": dict(direction=(-.3, -1, .1), box=((-.2, -.32, .7), (.2, -.3, 1.28)), lens=70)}, hero=(-.5, -1, .3))
