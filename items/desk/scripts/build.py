"""Writing desk in walnut: panel leg on one side, three drawers on the other, silver bar handles, cable hole in the top."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, D, H = 1.20, .50, .75
T, TT = .022, .028                      # board and top thickness
DW = .40                                # drawer unit width
GAP = .003

a = args()
root = start("desk")
wood = mat("wood_walnut", "#ffffff", .42, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.35)
inner = mat("wood_walnut_inside", "#b89f8c", .55, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.25)
steel = mat("metal_silver", "#cfcfce", .25, metal=1)
felt = mat("plastic_black", "#23211f", .7)

F = -D / 2
HS = H - TT - .0005                     # panels stop just under the top
box("top", (W, D, TT), (0, 0, H - TT / 2), root, wood, bevel=.003, seg=3, grain="x")
xs = [(-W / 2 + T / 2 + .002, "left"), (W / 2 - DW + T / 2, "middle"), (W / 2 - T / 2 - .002, "right")]
for i, (x, s) in enumerate(xs):
    o = box(f"side_{s}", (T, D - .010, HS - .004), (x, .002, (HS + .004) / 2), root, wood, bevel=.0018, grain="z")
    for l in o.data.uv_layers[0].data: l.uv.x += .27 * i
    for j, y in enumerate((F + .035, -F - .035)): cyl(f"glide_{s}_{j+1}", .009, .0045, (x, y, 0), root, felt, 16)
xl, xm, xr = (x for x, _ in xs)
box("modesty_panel", (xm - xl - T - .001, .016, .330), ((xl + xm) / 2, D / 2 - .060, HS - .165 - .0005), root, wood, bevel=.0012, grain="x")
box("front_rail", (xm - xl - T - .001, .020, .045), ((xl + xm) / 2, F + .030, HS - .0230), root, wood, bevel=.0012, grain="x")
bi = xr - xm - T                        # clear width of the drawer unit
xc = (xm + xr) / 2
box("unit_back", (bi - .001, .010, HS - .072), (xc, D / 2 - .020, (HS + .070) / 2), root, inner, bevel=.0008, grain="z")
box("unit_bottom", (bi - .001, D - .052, .018), (xc, -.004, .079), root, inner, bevel=.001, grain="x")
box("unit_plinth", (bi - .001, .018, .064), (xc, F + .045, .0365), root, wood, bevel=.001, grain="x")
z0, dh = .090, (HS - .090 - .002) / 3
for i in range(3):
    dr = empty(f"drawer_{i+1}", root, (xc, F + .006, z0 + dh * i + GAP / 2))
    n = i + 1
    o = box(f"drawer_{n}_front", (bi - GAP * 2, .018, dh - GAP), (0, .009, (dh - GAP) / 2), root, wood, bevel=.0018, grain="x", parent=dr)
    for l in o.data.uv_layers[0].data: l.uv.y += .21 * i
    bw, bd, bh = bi - .026, D - .090, .13
    for sx, s in ((-1, "left"), (1, "right")):
        box(f"drawer_{n}_side_{s}", (.012, bd, bh), (sx * (bw / 2 - .006), .0185 + bd / 2, .014 + bh / 2), root, inner, bevel=.001, parent=dr, grain="y")
        box(f"drawer_{n}_runner_{s}", (.0095, bd - .02, .034), (sx * (bw / 2 + .0055), .020 + bd / 2, .062), root, steel, bevel=.001, parent=dr)
        cyl(f"drawer_{n}_handle_post_{s}", .0042, -.0265, (sx * .064, -.0003, (dh - GAP) / 2), root, steel, 16, axis="y", parent=dr)
    box(f"drawer_{n}_back", (bw - .0245, .012, bh - .012), (0, .0185 + bd - .0065, .020 + bh / 2), root, inner, bevel=.001, parent=dr)
    box(f"drawer_{n}_bottom", (bw - .0245, bd - .014, .006), (0, .019 + (bd - .014) / 2, .0185), root, inner, bevel=.0006, parent=dr)
    bm = bmesh.new(); bm_cyl(bm, .0055, -.085, .085, 20, axis="x", bev=.0015)
    from_bm(f"drawer_{n}_handle_bar", bm, root, steel, loc=(0, -.0305, (dh - GAP) / 2), parent=dr)
lathe("cable_grommet", [(.022, .0002), (.032, .0002), (.033, .0012), (.032, .0026), (.024, .0030), (.022, .0022)], root, steel, 32, loc=(-.35, D / 2 - .075, H))
cyl("cable_cap", .0225, .0016, (-.35, D / 2 - .075, H + .0001), root, felt, 32, bev=.0004)

finish(a, {
    "02_closeup_drawers": dict(direction=(-.45, -1, .35), box=((.18, -.28, .35), (.60, -.2, .75)), lens=70),
    "03_knee_space": dict(direction=(.35, -1, .15), box=((-.6, -.25, 0), (.25, .1, .75)), lens=60),
})
