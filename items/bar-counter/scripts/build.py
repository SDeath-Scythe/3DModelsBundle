"""Lounge bar counter: wood panel front with dark lines, stone top, foot rail, and shelves on the staff side."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, D, H = 2.40, .62, 1.08

a = args()
root = start("bar-counter")
teak = mat("wood_orange", "#e2cdbb", .40, tex="wood_orange.jpg", normal="wood_orange_n.jpg", nstr=.3)
seam = mat("seam_dark", "#1c1613", .7)
stone = mat("stone_top", "#d9d3c8", .22, tex="marble_cream.jpg", coat=.3)
inner = mat("laminate_inside", "#8b7f74", .6)
brass = mat("metal_brass", "#c79a4b", .2, metal=1)
FY = -D / 2 + .20                                       # front face, set back under the top
box("plinth", (W - .06, D - .30, .0795), (0, .10, .0398), root, seam, bevel=0)
box("front_core", (W - .004, .018, H - .1205), (0, FY + .0275, .0800 + (H - .1205) / 2), root, seam, bevel=0)
rows, J = (.0805, .385, .690, H - .0425), .008
for i in range(4):
    for k in range(3):
        o = box(f"front_panel_{i+1}_{k+1}", (W / 4 - J, .018, rows[k + 1] - rows[k] - J), (-W / 2 + W / 4 * (i + .5), FY + .009, (rows[k] + rows[k + 1]) / 2), root, teak, bevel=.0012, grain="x")
        for l in o.data.uv_layers[0].data: l.uv.x += .29 * i + .13 * k; l.uv.y += .23 * k + .07 * i
for sx, s in ((-1, "left"), (1, "right")): box(f"side_{s}", (.022, D - .238, H - .1205), (sx * (W / 2 - .0112), FY + .0370 + (D - .238) / 2, .0800 + (H - .1205) / 2), root, teak, bevel=.0012, grain="z")
box("top", (W + .04, D, .040), (0, 0, H - .020), root, stone, bevel=.005, seg=3, uv=1.6)
for k, z in enumerate((.0912, .40, .70)): box(f"shelf_{k+1}", (W - .0456, D - .260, .022), (0, FY + .0378 + (D - .260) / 2, z), root, inner, bevel=.001)
box("divider_low", (.022, D - .270, .2860), (0, FY + .0380 + (D - .270) / 2, .2456), root, inner, bevel=.001)
box("divider_middle", (.022, D - .270, .2770), (0, FY + .0380 + (D - .270) / 2, .5500), root, inner, bevel=.001)
RY, RZ = FY - .120, .19
bm = bmesh.new(); bm_cyl(bm, .0190, -W / 2 + .03, W / 2 - .03, 28, axis="x"); from_bm("foot_rail", bm, root, brass, loc=(0, RY, RZ))
for i in range(4):
    x = -W / 2 + .18 + (W - .36) / 3 * i
    tube(f"rail_bracket_{i+1}", smooth_path([(x, FY - .0050, RZ - .012), (x, FY - .025, RZ - .030), (x, RY - .002, RZ - .034), (x, RY, RZ - .0185)], 6), .0070, root, brass, 12)
    lathe(f"rail_plate_{i+1}", [(0, -.0003), (.020, -.0003), (.020, -.004), (.017, -.0055), (0, -.0055)], root, brass, 24, axis="y", loc=(x, FY, RZ - .012))
for sx, s in ((-1, "left"), (1, "right")): lathe(f"rail_end_{s}", [(0, 0), (.0215, 0), (.0215, sx * .006), (.014, sx * .014), (0, sx * .016)], root, brass, 28, axis="x", loc=(sx * (W / 2 - .0298), RY, RZ))

finish(a, {
    "02_closeup_top": dict(direction=(-.7, -1, .5), box=((-1.22, -.32, .75), (-.6, 0, 1.08)), lens=65),
    "03_staff_side": dict(direction=(.4, 1, .4), box=((-1.2, 0, 0), (1.2, .31, 1.08)), lens=50),
}, hero=(-.5, -1, .28))
