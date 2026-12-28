"""Fixed glass side panel for the shower. It runs from the wall to the shower screen's post, on the short side of the tray."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, H, G = .755, 1.90, .008               # length from wall to screen, height, glass thickness

a = args()
root = start("shower-panel")
glass = mat("glass_clear", "#a9c9c2", .03, alpha=.09)
chrome = mat("metal_chrome", "#dfe1e3", .07, metal=1)
seal = mat("rubber_clear", "#dfe5e4", .4, alpha=.6)
prism("wall_channel", rounded_rect(.022, .030, .003, 4), 0, H + .014, root, chrome, plane="xy", bevel=.001, loc=(-W / 2 + .011, 0, 0))
box("bottom_channel", (W - .0235, .024, .012), (.0112, 0, .0060), root, chrome, bevel=.0012)
box("glass", (W - .0210, G, H - .025), (.0070, 0, .0075 + (H - .025) / 2), root, glass, bevel=.0008, seg=1)
bm = bmesh.new(); bm_cyl(bm, .0095, -W / 2 + .0175, W / 2 - .0040, 24, axis="x", bev=.001)
from_bm("top_bar", bm, root, chrome, loc=(0, 0, H + .0030))
for i, x in enumerate((-.18, .20)): box(f"glass_clamp_{i+1}", (.045, .020, .048), (x, 0, H - .0270), root, chrome, bevel=.002)
box("edge_seal", (.006, .012, H - .040), (W / 2 - .0030, 0, .014 + (H - .040) / 2), root, seal, bevel=.0015)

finish(a, {
    "02_closeup_clamp": dict(direction=(-.5, -1, .25), box=((.05, -.02, 1.75), (.375, .02, 1.92)), lens=70),
    "03_bottom": dict(direction=(-.6, -1, .4), box=((-.375, -.02, 0), (-.1, .02, .2)), lens=70),
}, hero=(-.55, -1, .18))
