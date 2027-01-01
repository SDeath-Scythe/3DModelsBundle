"""A DJ desk with a lit white front, two decks, a mixer and headphones. 1.8 x 0.65 m, 1.1 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from party import *
a = args()
root = start("dj-desk")
bk, wh = black(), white(); lt = mat("light_front", "#ffe9cf", .5, emit="#ffd9a8", estr=2.2); st = mat("steel_brushed", "#c6c8c9", .30, metal=1); W, D, H = 1.80, .65, .95; kn = mat("knob_black", "#111113", .4); gm = mat("deck_grey", "#3a3b40", .4, metal=.3)
box("front_light", (W - .10, .030, H - .12), (0, -D / 2 + .030, H / 2), root, lt, bevel=.004)
for i in range(9): x = -W / 2 + .1 + (W - .2) * i / 8; box(f"slat_{i+1}", (.022, .020, (H - .1204)), (x, -D / 2 + .0046, H / 2), root, wh, bevel=.003)
for nm, z in (("low", .0300), ("high", H - .0300)): box(f"rail_{nm}", (W, .060, .0596), (0, -D / 2 + .030, z), root, wh, bevel=.004)
for s in (-1, 1): box(f"side_{'left' if s < 0 else 'right'}", (.040, D - .0610, H - .0004), (s * (W / 2 - .020), .0304, H / 2), root, wh, bevel=.003)
box("top", (W + .02, D + .02, .030), (0, 0, H + .0152), root, wh, bevel=.005, seg=3); box("shelf", (W - .0810, D - .12, .020), (0, .04, .46), root, wh, bevel=.002); Z = H + .0304
for s in (-1, 1):
    k = "left" if s < 0 else "right"; x = s * .44; box(f"deck_{k}", (.420, .400, .048), (x, 0, Z + .0300), root, gm, bevel=.006, seg=3)
    for i, (u, v) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))): cyl(f"deck_foot_{k}_{i+1}", .018, .0056, (x + u * .17, v * .16, Z + .0002), root, kn, 20)
    z = Z + .0542; lathe(f"plate_{k}", [(0, 0), (.148, 0), (.150, .002), (.150, .012), (.146, .016), (0, .016)], root, st, 72, loc=(x - .03, .01, z))
    R_ = [(0, 0), (.1450, 0), (.1452, .0018)] + [(q, .0018 + (.0005 if i % 2 else 0)) for i, q in enumerate([.1440 - .0055 * j for j in range(17)])] + [(.0500, .0022), (0, .0022)]
    lathe(f"record_{k}", R_, root, mat("record_black", "#131315", .25, coat=.4), 72, loc=(x - .03, .01, z + .0162)); cyl(f"record_label_{k}", .0480, .0006, (x - .03, .01, z + .0184), root, mat("record_label", "#b9485a", .6), 40); cyl(f"spindle_{k}", .0032, .0120, (x - .03, .01, z + .0190), root, st, 14, bev=.001)
    cyl(f"arm_base_{k}", .026, .030, (x + .165, .125, z), root, gm, 36, bev=.003); tube(f"arm_{k}", smooth_path([(x + .165, .160, z + .034), (x + .165, .100, z + .034), (x + .160, .000, z + .034), (x + .130, -.070, z + .030), (x + .104, -.098, z + .024)], 6), .0040, root, st, 12); box(f"arm_head_{k}", (.016, .030, .008), (x + .0985, -.1040, z + .0220), root, kn, bevel=.002)
    box(f"pitch_{k}", (.014, .120, .0012), (x + .178, -.090, z + .0004), root, kn, bevel=0); box(f"pitch_grip_{k}", (.020, .012, .010), (x + .178, -.080, z + .0062), root, st, bevel=.002)
box("mixer", (.300, .380, .070), (0, .0, Z + .0354), root, gm, bevel=.005, seg=3); z = Z + .0706; bm, b2 = bmesh.new(), bmesh.new()
for i in range(4):
    for j in range(5): bm_cyl(bm, .0095, 0, .0140, 20, (-.105 + .070 * i, .165 - .034 * j, z), .0015); bm_box(b2, (.0016, .0080, .0004), (-.105 + .070 * i, .165 - .034 * j + .004, z + .0143))
    bm_box(bm, (.0040, .080, .0010), (-.105 + .070 * i, -.075, z + .0004)); bm_box(b2, (.0200, .0110, .0080), (-.105 + .070 * i, -.090 + .016 * i, z + .0054), .0015)
bm_box(bm, (.110, .0040, .0010), (0, -.150, z + .0004)); bm_box(b2, (.0110, .0220, .0080), (.012, -.150, z + .0054), .0015); from_bm("mixer_knobs", bm, root, kn, smooth=40); from_bm("mixer_marks", b2, root, wh)
for j in range(8): box(f"level_{j+1}", (.007, .0060, .0010), (.0, .0300 - .0085 * j + .09, z + .0004), root, mat(*(("level_green", "#3fae5a", .4, 0) if j > 2 else ("level_red", "#d23b2c", .4, 0)), emit="#3fae5a" if j > 2 else "#d23b2c", estr=1.5), bevel=0)
c = (.765, -.06, Z); tube("headphone_band", smooth_path([(c[0] - .030, c[1] - .078, c[2] + .030), (c[0] + .030, c[1] - .060, c[2] + .022), (c[0] + .075, c[1], c[2] + .014), (c[0] + .030, c[1] + .060, c[2] + .022), (c[0] - .030, c[1] + .078, c[2] + .030)], 8), .0090, root, kn, 14)
for s in (-1, 1): lathe(f"headphone_cup_{1 if s < 0 else 2}", [(0, 0), (.034, 0), (.038, s * .004), (.038, s * .016), (.030, s * .024), (0, s * .024)], root, kn, 36, axis="y", loc=(c[0] - .040, c[1] + s * .068, c[2] + .0384))
finish(a, {"02_decks": dict(direction=(-.4, 1, 1.0), box=((-.7, -.25, .95), (.7, .25, 1.1)), lens=60), "03_front": dict(direction=(-.7, -1, .3), box=((-.95, -.35, 0), (.1, .2, 1.1)), lens=60)}, hero=(-.5, -1, .55))
