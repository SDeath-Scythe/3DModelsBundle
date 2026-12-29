"""Lift call buttons: a steel plate with an up and a down button. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("lift-buttons")
steel = mat("steel_brushed", "#b9bcbf", .34, metal=1)
chrome = mat("metal_chrome", "#dfe1e3", .12, metal=1)
black = mat("glass_black", "#0c0d0f", .08, coat=.5)
ring = mat("light_ring", "#ffe2a8", .4, emit="#ffcf73", estr=2)
prism("plate", rounded_rect(.092, .220, .008, 6, c=(0, .110)), -.0060, -.0010, root, steel, bevel=.0015)
prism("back_box", rounded_rect(.080, .208, .006, 4, c=(0, .110)), -.0020, 0, root, black)
for z, k, up in ((.152, "up", 1), (.068, "down", -1)):
    R_ = dict(loc=(0, 0, z), rot=(math.pi / 2, 0, 0))
    lathe(f"button_{k}", [(0, .0055), (.0210, .0055), (.0210, .0100), (.0195, .0114), (0, .0114)], root, chrome, 36, **R_)
    lathe(f"button_ring_{k}", [(.0217, .0052), (.0255, .0052), (.0255, .0084), (.0217, .0084), (.0217, .0052)], root, ring if up > 0 else black, 36, **R_)
    prism(f"arrow_{k}", [(x, z + up * q) for x, q in ((0, .0085), (.0098, -.0060), (-.0098, -.0060))], -.0122, -.0112, root, black)
for z in (.012, .208): cyl(f"screw_{'low' if z < .1 else 'high'}", .0030, .0012, (0, -.0070, z), root, chrome, 16, axis="y")
finish(a, {
    "02_closeup_up": dict(direction=(-.5, -1, .3), box=((-.03, -.015, .12), (.03, 0, .185)), lens=80),
    "03_side": dict(direction=(-1, -.35, .1), box=((-.046, -.015, 0), (.046, 0, .22)), lens=80),
}, hero=(-.6, -1, .2))
