"""A short round lamp that stands on the floor and throws colored light up a wall. 0.24 m wide, 0.24 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from party import *
a = args()
root = start("stage-light")
bk = black(); st = mat("steel_black", "#1d1d20", .4, metal=.6); em = mat("light_colour", "#ffd0b8", .4, emit="#ff9d74", estr=5)
for s in (-1, 1): box(f"bracket_{'left' if s < 0 else 'right'}", (.006, .030, .150), (s * .1140, 0, .0790), root, st, bevel=.001); cyl(f"knob_{'left' if s < 0 else 'right'}", .0160, .0120, (s * .1232, 0, .1300), root, bk, 24, bev=.002, axis="x")
box("bracket_foot", (.2340, .120, .006), (0, 0, .0032), root, st, bevel=.001)
h = empty("head", root, (0, 0, .1300)); h.rotation_euler = (math.radians(12), 0, 0)
lathe("case", [(0, -.070), (.078, -.070), (.088, -.062), (.0930, -.040), (.1000, .040), (.1040, .062), (.1060, .076), (.1000, .078), (.0960, .068), (0, .060)], root, bk, 64, parent=h, smooth=40)
bm = bmesh.new()
for i in range(20): t = 2 * math.pi * i / 20; bm_cyl(bm, .0030, -.055, -.005, 8, (.0945 * math.cos(t), .0945 * math.sin(t), 0), .001)
from_bm("fins", bm, root, bk, smooth=40, parent=h); bm = bmesh.new()
for q, n in ((0, 1), (.030, 6), (.060, 12)):
    for i in range(n): t = 2 * math.pi * i / n; bm_cyl(bm, .0115, .0560, .0660, 20, (q * math.cos(t), q * math.sin(t), 0), .002)
from_bm("lenses", bm, root, em, smooth=40, parent=h); lathe("lens_plate", [(0, .0602), (.0930, .0602), (.0930, .0620), (0, .0620)], root, st, 56, parent=h)
finish(a, {"02_lenses": dict(direction=(-.3, -.6, 1), box=((-.11, -.11, .15), (.11, .11, .23)), lens=75)}, hero=(-.5, -1, .6))
