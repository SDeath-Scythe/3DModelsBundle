"""Tall steel fridge with two doors for a hotel kitchen, with a small display. The doors open and there are shelves inside. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
import food as F, random
a = args(); root = start("steel-fridge")
steel = mat("steel_brushed", "#c3c6c8", .32, metal=1); dark = mat("metal_dark", "#3a3b3d", .4, metal=.9); black = mat("plastic_black", "#1f1f21", .5); liner = mat("steel_liner", "#dcdedf", .4, metal=.6); seal = mat("rubber", "#6b6d6f", .8); disp = mat("display_lit", "#0f1d2b", .2, emit="#5fc4e8", estr=.6)
W, D, H = 1.320, .800, 2.020; T = .055; Z0, Z1 = .150, 1.830; YF = -D + .062
for i, (x, y) in enumerate(((-1, -D + .10), (1, -D + .10), (-1, -.08), (1, -.08))): lathe(f"leg_{i + 1}", [(0, 0), (.026, 0), (.026, .008), (.019, .014), (.019, .112), (0, .112)], root, steel, 24, loc=(x * (W / 2 - .07), y, 0), smooth=35)
depth = -YF
box("floor", (W, depth, .040), (0, YF / 2, .131), root, steel, bevel=.003); box("back", (W - 2 * T, .040, Z1 - Z0), (0, -.020, (Z0 + Z1) / 2), root, liner, bevel=0)
for s, n in ((-1, "left"), (1, "right")): box(f"side_{n}", (T, depth, Z1 - Z0 + .002), (s * (W / 2 - T / 2), YF / 2, (Z0 + Z1) / 2), root, steel, bevel=.003)
box("head", (W, depth, H - Z1), (0, YF / 2, (H + Z1) / 2), root, steel, bevel=.003); box("head_front", (W, .058, .176), (0, YF - .0292, 1.930), root, steel, bevel=.006, seg=3)
prism("display", rounded_rect(.150, .050, .006, 5, (0, 1.930)), YF - .0600, YF - .0575, root, black, bevel=.0005)
from lettering import letters
letters("display_text", "3°C", .034, root, disp, (0, YF - .0603, 1.930))
bm = bmesh.new()
for i in range(9): bm_box(bm, (.230, .003, .0045), (.470, YF - .0590, 1.895 + i * .0085), bevel=.001, seg=1)
from_bm("grille", bm, root, black)
for k in range(4):
    z = .420 + .350 * k; bm = bmesh.new(); w = W - 2 * T - .020
    for y in (-.070, YF + .070): bm_box(bm, (w, .008, .008), (0, y, z), bevel=.001, seg=1)
    for i in range(40): bm_box(bm, (.0036, -YF - .140, .0036), (-w / 2 + .01 + i * (w - .02) / 39, (YF) / 2, z + .0055))
    from_bm(f"shelf_{k + 1}", bm, root, steel, smooth=20)
bx = [mat("box_white", "#eef0ee", .4), mat("box_green", "#7fa06a", .5), mat("box_red", "#b4503f", .5)]; r = random.Random(3)
for k in range(5):
    z = (.153 if k == 0 else .420 + .350 * (k - 1) + .0078); x = -W / 2 + T + .05
    q = 0
    while x < W / 2 - T - .26:
        w, h = r.choice((.20, .26, .32)), r.choice((.10, .15, .20)); d = r.uniform(.36, .46); m = bx[r.choice((0, 0, 1, 2))]; box(f"box_{k + 1}{'abcdefgh'[q]}", (w, d, h), (x + w / 2, YF / 2 - .02, z + h / 2), root, m, bevel=.008, seg=3); box(f"box_{k + 1}{'abcdefgh'[q]}_lid", (w + .008, d + .008, .012), (x + w / 2, YF / 2 - .02, z + h + .0063), root, bx[0], bevel=.003); x += w + r.uniform(.03, .08); q += 1
for s, n in ((-1, "left"), (1, "right")):
    d = empty(f"door_{n}", root, (s * (W / 2 - .003), YF - .004, 0)); dw = W / 2 - .006; c = -s * dw / 2; zc, hh = (Z0 + 1.838) / 2 - .008, 1.838 - Z0 + .010
    box(f"door_{n}_panel", (dw, .054, hh), (c, -.029, zc), root, steel, bevel=.006, seg=3, parent=d); box(f"door_{n}_seal", (dw - .040, .006, hh - .050), (c, .0006, zc), root, seal, bevel=.002, parent=d); box(f"door_{n}_liner", (dw - .100, .010, hh - .110), (c, .0050, zc), root, liner, bevel=.003, parent=d)
    hx = -s * (dw - .050); rod(f"door_{n}_handle", .0110, .460, (hx, -.0960, 1.060), root, steel, 24, bev=.002, parent=d)
    for q in (-1, 1): rod(f"door_{n}_handle_foot_{'ab'[q > 0]}", .0070, .042, (hx, -.0760, 1.060 + q * .190), root, steel, 16, axis="y", parent=d)
finish(a, {"02_the_top": dict(direction=(-.4, -1, .1), box=((-.66, -.86, 1.60), (.66, -.76, 2.02)), lens=60)}, hero=(-.55, -1, .15))
