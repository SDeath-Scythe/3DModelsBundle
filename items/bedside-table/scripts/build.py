"""Bedside table in walnut: panel sides, one drawer that slides, a silver bar handle, an open shelf."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, D, H = .46, .42, .52
T = .020                               # board thickness
DRAWER_H = .150
SHELF_Z = .115
GAP = .003

a = args()
root = start("bedside-table")
wood = mat("wood_walnut", "#ffffff", .42, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.35)
inner = mat("wood_walnut_inside", "#b89f8c", .55, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.25)
steel = mat("metal_silver", "#cfcfce", .25, metal=1)
felt = mat("plastic_black", "#23211f", .7)

F = -D / 2                             # front plane
TT = .026
ob = box("top", (W, D, TT), (0, 0, H - TT / 2), root, wood, bevel=.003, seg=3, grain="x")
for sx, s in ((-1, "left"), (1, "right")):
    o = box(f"side_{s}", (T, D - .008, H - TT - .0005 - .004), (sx * (W / 2 - T / 2 - .002), .002, (H - TT - .0005 + .004) / 2), root, wood, bevel=.0018, grain="z")
    for l in o.data.uv_layers[0].data: l.uv.x += .27 * (sx + 1)
    for j, y in enumerate((F + .03, -F - .03)):
        cyl(f"glide_{s}_{j+1}", .008, .0045, (sx * (W / 2 - T / 2 - .002), y, 0), root, felt, 16)
IN = W / 2 - T - .0025                 # inside half width
box("shelf", (2 * IN, D - .034, .018), (0, .006, SHELF_Z), root, inner, bevel=.0012, grain="x")
box("back", (2 * IN, .008, H - TT - SHELF_Z + .02), (0, D / 2 - .016, (H - TT + SHELF_Z - .022) / 2), root, inner, bevel=.0008, grain="z")
ZD = H - TT - DRAWER_H - GAP * 2
box("drawer_divider", (2 * IN, D - .038, .016), (0, .004, ZD - .0085), root, inner, bevel=.0012, grain="x")

# drawer: everything hangs on one pivot, slide it along -Y to open
dr = empty("drawer", root, (0, F + .004, ZD + GAP))
box("drawer_front", (2 * IN - GAP * 2, .018, DRAWER_H - GAP), (0, .009, (DRAWER_H - GAP) / 2), root, wood, bevel=.0018, grain="x", parent=dr)
bw, bd, bh = 2 * IN - .026, D - .075, .100
for sx, s in ((-1, "left"), (1, "right")):
    box(f"drawer_side_{s}", (.012, bd, bh), (sx * (bw / 2 - .006), .0185 + bd / 2, .012 + bh / 2), root, inner, bevel=.001, parent=dr, grain="y")
    box(f"drawer_runner_{s}", (.0095, bd - .02, .030), (sx * (bw / 2 + .0055), .020 + bd / 2, .052), root, steel, bevel=.001, parent=dr)
box("drawer_back", (bw - .0245, .012, bh - .012), (0, .0185 + bd - .0065, .018 + bh / 2), root, inner, bevel=.001, parent=dr)
box("drawer_bottom", (bw - .0245, bd - .014, .006), (0, .0185 + (bd - .014) / 2 + .0005, .0165), root, inner, bevel=.0006, parent=dr)
hz = (DRAWER_H - GAP) / 2
for sx, s in ((-1, "left"), (1, "right")):
    cyl(f"handle_post_{s}", .0042, -.0265, (sx * .064, -.0003, hz), root, steel, 16, axis="y", parent=dr)
bm = bmesh.new(); bm_cyl(bm, .0055, -.085, .085, 20, axis="x", bev=.0015)
from_bm("handle_bar", bm, root, steel, loc=(0, -.0305, hz), parent=dr)

finish(a, {
    "02_closeup_handle": dict(direction=(-.5, -1, .4), box=((-.13, -.25, .33), (.25, -.2, .52)), lens=75),
    "03_shelf": dict(direction=(.55, -1, .15), box=((-.25, -.21, .0), (.25, .1, .36)), lens=65),
})
