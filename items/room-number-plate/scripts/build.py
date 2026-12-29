"""Number plate for beside a door: a dark plate with a thin brass frame. It has no number: the numbers are their own model, so every room gets its own. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("room-number-plate")
dark = mat("plate_dark", "#22262b", .38, coat=.3)
brass = mat("brass_brushed", "#c8a45c", .28, metal=1)
cream = mat("paint_cream", "#f2ead8", .5)
W, H = .170, .120
prism("back_box", rounded_rect(W - .012, H - .012, .008, 5), -.0050, 0, root, dark)
prism("plate", rounded_rect(W, H, .012, 8), -.0110, -.0052, root, dark, bevel=.0015, seg=3)
ring = lambda g: [Vector((x, 0, z)) for x, z in rounded_rect(W - 2 * g, H - 2 * g, max(.012 - g, .003), 8)]
v = lambda R, y: [Vector((p.x, y, p.z)) for p in R]
loft("frame", [v(ring(.0045), -.0105), v(ring(.0045), -.0122), v(ring(.0062), -.0128), v(ring(.0079), -.0122), v(ring(.0079), -.0105)], root, brass, cap=False, smooth=40)
finish(a, {
    "02_closeup_corner": dict(direction=(-.5, -1, .4), box=((-.086, -.013, .015), (-.03, 0, .061)), lens=80),
    "03_side": dict(direction=(-1, -.4, .2), box=((-.085, -.013, -.06), (.085, 0, .06)), lens=80),
}, hero=(-.5, -1, .25))
