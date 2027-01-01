"""The glass front of a steam room, 2.40 m wide and 2.70 m high: a door between two fixed panes, frosted to shoulder height. The door turns on its own pivot."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from spa import *
a = args()
root = start("steam-room-front")
fr, gl, fg, br = mat("steel_bronze", "#4a3f33", .36, metal=1), mat("glass_clear", "#cfe3e0", .06, alpha=.20), mat("glass_frosted", "#dfeceb", .55, alpha=.62), brass()
W, H, DH, DW, T = 2.40, 2.70, 2.10, .84, .045
def bar(n, x0, x1, z0, z1): box(n, (x1 - x0, T, z1 - z0), ((x0 + x1) / 2, 0, (z0 + z1) / 2), root, fr, bevel=.002)
bar("frame_left", -W / 2, -W / 2 + .035, 0, H); bar("frame_right", W / 2 - .035, W / 2, 0, H); bar("frame_top", -W / 2 + .0352, W / 2 - .0352, H - .035, H)
bar("frame_cross", -W / 2 + .0352, W / 2 - .0352, DH, DH + .035)
for s, x in (("left", -DW / 2), ("right", DW / 2)):
    bar(f"post_{s}", x - .0175, x + .0175, 0, DH - .0002); x0, x1 = (-W / 2 + .0352, x - .0177) if s == "left" else (x + .0177, W / 2 - .0352); bar(f"foot_{s}", x0, x1, 0, .030)
    box(f"pane_{s}_frosted", (x1 - x0 + .016, .010, 1.420), ((x0 + x1) / 2, 0, .030 + .7020), root, fg, bevel=0); box(f"pane_{s}_clear", (x1 - x0 + .016, .010, DH - 1.4430), ((x0 + x1) / 2, 0, 1.4425 + (DH - 1.4430) / 2 + .004), root, gl, bevel=0)
box("pane_top", (W - .060, .010, H - DH - .060), (0, 0, (DH + H) / 2), root, gl, bevel=0)
pv = empty("door", root, (-DW / 2 + .0205, -.0120, 0)); w = DW - .041
L = lambda x, z: (x, .0120, z)
box("door_frosted", (w, .010, 1.4200), L(w / 2, .012 + .7100), root, fg, bevel=0, parent=pv); box("door_clear", (w, .010, DH - 1.4430), L(w / 2, 1.4325 + (DH - 1.4430) / 2), root, gl, bevel=0, parent=pv)
for i, z in enumerate((.30, 1.05, 1.80)): box(f"hinge_{i+1}", (.060, .024, .070), L(.030, z), root, br, bevel=.003, parent=pv)
for s in (-1, 1):
    y = .0120 + s * .050; rod(f"handle_{'out' if s < 0 else 'in'}", .0120, .620, (w - .075, y, 1.08), root, br, 24, bev=.003, parent=pv)
    for k in (-1, 1): rod(f"handle_foot_{'out' if s < 0 else 'in'}_{'low' if k < 0 else 'high'}", .0070, .0440, (w - .075, .0120 + s * .0275, 1.08 + k * .24), root, br, 16, axis="y", parent=pv)
finish(a, {"02_handle": dict(direction=(-.6, -1, .2), box=((.1, -.1, .7), (.5, .1, 1.5)), lens=70)}, hero=(-.5, -1, .2))
