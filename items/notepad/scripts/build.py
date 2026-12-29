"""Yellow notepad with a pen on it."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("notepad")
yellow = mat("paper_yellow", "#f3d56a", .85)
line = mat("ink_line", "#b9983c", .85)
card = mat("paper_grey", "#a89f8d", .9)
red = mat("tape_red", "#a3312a", .7)
pen = mat("plastic_black", "#1d1f24", .3, coat=.3)
steel = mat("metal_silver", "#c9ccd0", .25, metal=1)
W, L = .148, .210
box("card", (W, L - .0138, .0012), (0, -.0069, .0006), root, card, bevel=0)
box("pages", (W - .0006, L - .0141, .0068), (0, -.00675, .0047), root, yellow, bevel=.0003, seg=1)
box("binding", (W + .0004, .0142, .0084), (0, L / 2 - .0068, .0043), root, red, bevel=.0004, seg=1)
for i in range(20): box(f"line_{i+1}", (W - .010, .0005, .0001), (0, L / 2 - .030 - i * .0085, .00818), root, line, bevel=0)
p, d = Vector((.040, -.062, .01235)), Vector((.28, 1, 0)).normalized()
q = d.to_track_quat("Z", "Y").to_euler()
lathe("pen", [(0, .0095), (.0024, .0095), (.0042, .020), (.0042, .118), (.0034, .1200), (.0034, .1215), (0, .1215)], root, pen, 20, loc=p, rot=q)
lathe("pen_tip", [(0, 0), (.0004, 0), (.0007, .0015), (.0023, .0094), (0, .0094)], root, steel, 16, loc=p, rot=q)
lathe("pen_ring", [(.0043, .070), (.0046, .070), (.0046, .0725), (.0043, .0725), (.0043, .070)], root, steel, 20, loc=p, rot=q)
lathe("pen_button", [(0, .1217), (.0022, .1217), (.0022, .130), (.0015, .1312), (0, .1312)], root, steel, 16, loc=p, rot=q)
c = p + d * .098 + Vector((0, 0, .0058)); box("pen_clip", (.0022, .040, .0009), c, root, steel, bevel=.0002, seg=1, rot=(0, 0, -math.atan2(d.x, d.y)))
c = p + d * .1165 + Vector((0, 0, .0044)); box("pen_clip_foot", (.0022, .0030, .0024), c, root, steel, bevel=0, rot=(0, 0, -math.atan2(d.x, d.y)))
finish(a, {
    "02_closeup_pen": dict(direction=(-.5, -1, .8), box=((.02, -.07, 0), (.08, .06, .02)), lens=80),
    "03_binding": dict(direction=(-.5, 1, .8), box=((-.08, .06, 0), (0, .11, .01)), lens=80),
}, hero=(-.5, -1, .9))
