"""Long head table, 1.8 x 0.75 m: white cloth on top and a red pleated skirt on the front and the two ends. The back is open for the chairs."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from cloth import *
a = args()
root = start("head-table")
red = mat("fabric_red", "#b3202a", .45, normal="linen_n.jpg", nstr=.10, sheen=.3, double=True)
white = mat("fabric_white", "#f7f5f0", .85, normal="linen_n.jpg", nstr=.25, double=True)
wood = mat("wood_pine", "#c9a77a", .6)
steel = mat("metal_dark", "#3a3c40", .45, metal=1)
X, Y, H = .900, .375, .750
box("table_top", (2 * X - .010, 2 * Y - .010, .022), (0, 0, H - .0155), root, wood, bevel=.002)
rr = lambda d, z, r=.012: [Vector((x, y, z)) for x, y in rounded_rect(2 * (X - d), 2 * (Y - d), r, 5)]
prism("cloth_sheet", rounded_rect(2 * X + .014, 2 * Y + .006, .014, 5, c=(0, -.004)), H - .0043, H, root, white, plane="xy", bevel=.0015)
# the sheet hangs a hand down at the back, over the open side
bm = bmesh.new(); n = 60; g = [[bm.verts.new((-(X - .004) + 2 * (X - .004) * i / n, Y - .0004 + f * (.004 + .003 * math.sin(i * .7)), z)) for i in range(n + 1)] for f, z in ((0, H - .003), (.4, H - .05), (1, H - .14))]
for r0, r1 in zip(g, g[1:]):
    for i in range(n): bm.faces.new((r0[i], r1[i], r1[i + 1], r0[i + 1]))
from_bm("cloth_back_drop", bm, root, white, smooth=70, uv=.2)
r = .02; q = rounded_rect(2 * X, 2 * Y, r, 6)            # starts at the right back corner, runs counter clockwise
k = [p for p in q]
front = [(-X, Y - .003)] + [p for p in k[7:]][0:0] + [(-X, -Y + r)] + [(-X + r - r * math.cos(t), -Y + r - r * math.sin(t)) for t in [math.pi / 2 * i / 6 for i in range(1, 7)]] + [(X - r, -Y)] + [(X - r + r * math.sin(t), -Y + r - r * math.cos(t)) for t in [math.pi / 2 * i / 6 for i in range(1, 7)]] + [(X, Y - .003)]
skirt("skirt", front, .004, H - .0046, root, red, pleat=.085, depth=.045, closed=False)
for sx, s in ((-1, "left"), (1, "right")):
    for sy, b_ in ((-1, "front"), (1, "back")):
        tube(f"leg_{b_}_{s}", [(sx * .74, sy * .29, H - .0268), (sx * .74, sy * .29, .010)], .0135, root, steel, 16)
        lathe(f"foot_{b_}_{s}", [(0, .0005), (.018, .0005), (.018, .014), (0, .014)], root, steel, 16, loc=(sx * .74, sy * .29, 0))
    tube(f"brace_{s}", [(sx * .74, -.29, .16), (sx * .74, .29, .16)], .009, root, steel, 12)
finish(a, {
    "02_closeup_skirt": dict(direction=(-.5, -1, .45), box=((-.92, -.4, .45), (-.4, -.1, .76)), lens=65),
    "03_open_back": dict(direction=(.5, 1, .35), box=((-.92, -.4, 0), (.92, .4, .76)), lens=55),
}, hero=(-.6, -1, .42))
