"""Hand dryer for a public toilet: a rounded steel case with an air outlet underneath and a small light. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("hand-dryer")
steel = mat("steel_brushed", "#b9bcbf", .30, metal=1)
black = mat("plastic_black", "#1c1b1b", .35)
blue = mat("light_blue", "#5aa7d8", .3, emit="#6cc4ff", estr=1.5)
W, H = .270, .310
P = lambda g, y, z=0: [Vector((x, y, v + z)) for x, v in rounded_rect(W - 2 * g, H - 2 * g, .050 - g * .5, 10)]
prism("wall_plate", rounded_rect(W - .010, H - .010, .046, 8), -.0060, -.0002, root, black)
loft("case", [P(0, -.0062), P(0, -.100), P(.004, -.118), P(.014, -.131), P(.030, -.139), P(.060, -.144)], root, steel, smooth=60, uv=.6)
prism("outlet", rounded_rect(.120, .046, .020, 8, c=(0, -.075)), -.0170, .0100, root, steel, plane="xy", bevel=.003, seg=3, loc=(0, 0, -H / 2))
prism("outlet_mouth", rounded_rect(.096, .026, .012, 8, c=(0, -.075)), -.0180, -.0168, root, black, plane="xy", loc=(0, 0, -H / 2))
prism("eye", rounded_rect(.044, .012, .005, 6, c=(0, -.112)), -.1434, -.1290, root, black, bevel=.0006)
cyl("light", .0045, -.0016, (0, -.1438, .070), root, blue, 24, axis="y")
for i in range(3):                                     # three waves of air
    x = (i - 1) * .022
    bm = bmesh.new(); bm_tube(bm, smooth_path([(x, 0, .022), (x + .006, 0, .010), (x - .006, 0, -.006), (x, 0, -.020)], 8), .0016, 8); from_bm(f"wave_{i+1}", bm, root, black, loc=(0, -.1442, .018), smooth=60)
finish(a, {
    "02_closeup_outlet": dict(direction=(-.5, -1, -.45), box=((-.10, -.14, -.18), (.10, -.02, -.06)), lens=75),
    "03_side": dict(direction=(-1, -.35, .1), box=((-.135, -.145, -.17), (.135, 0, .155)), lens=75),
}, hero=(-.6, -1, .2), lift=1.0)
