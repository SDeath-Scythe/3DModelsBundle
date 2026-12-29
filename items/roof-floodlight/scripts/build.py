"""A floodlight on a short pole for a roof edge."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("roof-floodlight")
m = dark()
box("foot", (.22, .22, .012), (0, 0, .006), root, m, bevel=.003)
for i, (x, y) in enumerate(((-.08, -.08), (.08, -.08), (-.08, .08), (.08, .08))): cyl(f"bolt_{i+1}", .010, .012, (x, y, .0118), root, silver(), 6)
cyl("pole", .024, .60, (0, 0, .0118), root, m, 20, bev=.002)
pr = [(-.17, .665), (-.17, .625), (.17, .625), (.17, .665)]
tube("yoke", smooth_path([(-.185, 0, .80), (-.185, 0, .70), (-.15, 0, .625), (0, 0, .617), (.15, 0, .625), (.185, 0, .70), (.185, 0, .80)], 6), .010, root, m, 12)
p = empty("lamp_head", root, (0, 0, .80))
t = math.radians(-24); q = Matrix.Rotation(t, 4, "X")
def on(ob): ob.data.transform(Matrix.Translation(ob.location)); ob.data.transform(q); ob.location = (0, 0, 0); return ob
on(box("lamp_body", (.34, .09, .24), (0, .010, 0), root, m, bevel=.012, seg=3, parent=p))
on(slab("lamp_rim", [-.175, -.150, .150, .175], [-.125, -.100, .100, .125], -.052, -.034, root, m, [(1, 1)], bevel=.003, parent=p))
on(box("lamp_glass", (.305, .006, .205), (0, -.040, 0), root, mat("lamp_glass", "#fff4d6", .12, emit="#ffe9b8", estr=1.2), bevel=0, parent=p))
for i in range(9): on(box(f"lamp_fin_{i+1}", (.008, .032, .19), (-.12 + .03 * i, .070, 0), root, m, bevel=.001, seg=1, parent=p))
for s, x in (("left", -1), ("right", 1)): cyl(f"lamp_knob_{s}", .020, .030, (x * .1845 - .015, 0, 0), root, silver(), 20, bev=.003, axis="x", parent=p)

finish(a, {
    "02_closeup_head": dict(direction=(-.6, -1, .1), box=((-.2, -.1, .6), (.2, .1, .95)), lens=65),
    "03_back": dict(direction=(.6, 1, .25), box=((-.2, -.1, .6), (.2, .1, .95)), lens=65),
})
