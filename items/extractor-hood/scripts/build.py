"""Steel hood over the hotel range, with grease filters and two lamps underneath. The back is on y = 0 and the lower edge on z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
import food as F, random
a = args(); root = start("extractor-hood")
steel = mat("steel_brushed", "#c3c6c8", .32, metal=1); dark = mat("metal_dark", "#3a3b3d", .4, metal=.9); black = mat("plastic_black", "#1f1f21", .5); lamp = mat("lamp_glass", "#fff6e2", .3, emit="#ffe9c0", estr=3)
W, D, H = 1.600, .950, .420
def ring(w, y0, y1, z): return [Vector(p) for p in ((-w / 2, y0, z), (w / 2, y0, z), (w / 2, y1, z), (-w / 2, y1, z))]
loft("shell", [ring(W, -D, 0, 0), ring(W, -D, 0, .110), ring(W - .002, -.520, 0, H), ring(W - .008, -.516, -.004, H), ring(W - .008, -D + .004, -.004, .108), ring(W - .008, -D + .004, -.004, 0)], root, steel, cap=False, closed=True, smooth=20)
box("lid", (W - .006, .512, .003), (0, -.260, H - .0018), root, steel, bevel=.0006)
for s, n in ((-1, "left"), (1, "right")): tube(f"gutter_{n}", [(s * (W / 2 - .012), -D + .014, .010), (s * (W / 2 - .012), -.014, .010)], .0080, root, steel, 8)
tube("gutter_front", [(-W / 2 + .012, -D + .014, .010), (W / 2 - .012, -D + .014, .010)], .0080, root, steel, 8)
for i in range(3):                                          # sloping filters with slats
    x = -.500 + .500 * i; f = empty(f"filter_{i + 1}", root, (x, -.300, .060)); f.rotation_euler.x = math.radians(38)
    bm = bmesh.new()
    for u in (-1, 1): bm_box(bm, (.018, .026, .420), (u * .233, 0, .205), bevel=.002, seg=1); bm_box(bm, (.484, .026, .018), (0, 0, .205 + u * .201), bevel=.002, seg=1)
    for k in range(15): b = bmesh.new(); bm_box(b, (.0245, .0024, .386), (0, 0, 0)); b.transform(Matrix.Translation((-.210 + k * .030, .0, .205)) @ Matrix.Rotation(math.radians(28 if k % 2 else -28), 4, "Z")); F.add(bm, b, 0)
    from_bm(f"filter_{i + 1}_frame", bm, root, steel, smooth=20, parent=f); box(f"filter_{i + 1}_back", (.462, .003, .400), (0, .0150, .205), root, dark, bevel=0, parent=f)
    tube(f"filter_{i + 1}_grip", smooth_path([(-.040, -.012, .060), (-.034, -.034, .060), (.034, -.034, .060), (.040, -.012, .060)], 5), .0032, root, dark, 8, parent=f)
box("back_baffle", (W - .010, .296, .003), (0, -.152, .062), root, steel, bevel=0)
box("front_baffle", (W - .010, .003, .150), (0, -.640, .175), root, steel, bevel=0).rotation_euler.x = math.radians(-60)
for i, x in enumerate((-.420, .420)):
    box(f"lamp_{i + 1}_body", (.360, .090, .040), (x, -.810, .085), root, steel, bevel=.004); box(f"lamp_{i + 1}_glass", (.330, .070, .010), (x, -.810, .063), root, lamp, bevel=.004)
box("lamp_tray", (W - .010, .150, .003), (0, -.800, .1065), root, steel, bevel=0)
prism("switch_plate", rounded_rect(.110, .046, .006, 4, (.640, .055)), -D - .002, -D + .001, root, dark, bevel=.0005)
for i in range(2): lathe(f"switch_{i + 1}", [(0, 0), (.013, 0), (.012, -.010), (0, -.011)], root, black, 24, loc=(.615 + .050 * i, -D - .002, .055), axis="y", smooth=35)
finish(a, {"02_from_below": dict(direction=(-.4, -1, -.75), box=((-.80, -.95, 0), (.80, 0, .40)), lens=50)}, hero=(-.5, -1, -.12), lift=1.9)
