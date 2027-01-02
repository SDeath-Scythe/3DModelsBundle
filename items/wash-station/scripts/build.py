"""A place to wash before prayer: a low trough with a grate, a tiled wall and a tap with a long handle at the height of someone sitting down. 0.80 m wide; it repeats side by side. The back is on y = 0 and the floor is z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

a = args()
root = start("wash-station")
W = .80; tile = mat("zellige_wall", "#ffffff", .25, tex="zellige_wall.jpg", normal="zellige_wall_n.jpg", nstr=.3, coat=.4); st = mat("marble_cream", "#ffffff", .28, tex="marble_cream.jpg", coat=.3); m, dark = mat("brass_brushed", "#c8a45c", .28, metal=1), mat("hole_dark", "#101112", .8)
box("wall", (W, .100, 1.060), (0, -.050, .530), root, tile, bevel=0, uv=.5); box("shelf", (W, .135, .030), (0, -.0675, 1.075), root, st, .004)
# the trough on the floor: a stone rim round a sunken tray
T = .46; box("trough_floor", (W, T, .020), (0, -.100 - T / 2, .010), root, st, 0)
box("trough_front", (W, .070, .130), (0, -.100 - T + .035 - .0, .085), root, st, .006, 3)
for i, s in enumerate((-1, 1), 1): box(f"trough_side_{i}", (.030, T - .0704, .110), (s * (W / 2 - .015), -.100 - (T - .070) / 2, .0752), root, st, .004)
box("drain_slot", (W - .0608, .060, .002), (0, -.145, .0212), root, dark, 0); bm = bmesh.new()
for i in range(36): bm_box(bm, (.010, .060, .005), (-.36 + .0206 * i, -.145, .0250), .0008, 1)
from_bm("drain_bars", bm, root, m)
# tap: wall plate, body, spout and a long lever
Z = .640; o = lathe("tap_plate", [(0, 0), (.034, 0), (.034, .004), (.024, .009)], root, m, 40, axis="y"); o.rotation_euler = (0, 0, math.pi); o.location = (0, -.100, Z); rod("tap_body", .0165, .080, (0, -.145, Z), root, m, 32, .003, axis="y")
bm = bmesh.new(); bm_tube(bm, smooth_path([(0, -.170, Z - .004), (0, -.235, Z - .004), (0, -.262, Z - .016), (0, -.268, Z - .050)], 8), .0110, 16); from_bm("tap_spout", bm, root, m, smooth=60)
lv = empty("tap_lever", root, (0, -.155, Z + .014)); cyl("lever_hub", .0120, .022, (0, 0, .0), root, m, 28, .003, parent=lv); bm = bmesh.new(); bm_tube(bm, [(0, 0, .014), (0, -.060, .026), (0, -.110, .032)], .0055, 12); from_bm("lever_arm", bm, root, m, smooth=60, parent=lv)
# soap on the shelf and a hook for a towel
so, lab = mat("bottle_amber", "#7a4a1e", .2, coat=.5), mat("label_cream", "#efe7d6", .7); lathe("soap_bottle", [(0, 0), (.030, 0), (.032, .004), (.032, .110), (.026, .124), (.012, .130), (.012, .140), (0, .140)], root, so, 36, loc=(.270, -.070, 1.090)); lathe("soap_label", [(.0325, .030), (.0325, .090)], root, lab, 36, loc=(.270, -.070, 1.090)); cyl("soap_neck", .0070, .030, (.270, -.070, 1.229), root, m, 20, .001); rod("soap_spout", .0045, .050, (.270, -.090, 1.256), root, m, 14, .001, axis="y")
for i, x in enumerate((-.300, -.240), 1): bm = bmesh.new(); bm_tube(bm, smooth_path([(x, -.098, .960), (x, -.130, .955), (x, -.150, .965), (x, -.152, .985)], 6), .0045, 10); from_bm(f"hook_{i}", bm, root, m, smooth=60)
finish(a, {"02_tap": dict(direction=(-.7, -1, .3), box=((-.06, -.28, .56), (.06, -.1, .70)), lens=70), "03_trough": dict(direction=(-.4, -1, .9), box=((-.4, -.56, 0), (.4, -.1, .15)), lens=60)}, hero=(-.6, -1, .4))
