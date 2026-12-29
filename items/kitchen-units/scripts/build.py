"""Kitchen run for an apartment, 2.4 m wide: black gloss base and wall units with silver lines, a dark stone top, a sink, a hob and a white hood. Back on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, D, TOP = 2.40, .60, .90
UW = .60                                # one unit
WD, WZ0, WZ1 = .33, 1.45, 2.15          # wall units: depth, bottom, top

a = args()
root = start("kitchen-units")
gloss = mat("gloss_black", "#1b1b1d", .12, coat=.6)
carc = mat("laminate_dark", "#2c2a29", .6)
line = mat("metal_silver", "#cfcfce", .22, metal=1)
stone = mat("granite_black", "#24252a", .16, coat=.4)
steel = mat("metal_steel", "#c9cbcc", .28, metal=1)
white = mat("metal_white", "#efeeea", .3, coat=.3)
glassb = mat("glass_black", "#0c0c0e", .05, coat=.6)
G = .003
box("plinth", (W - .004, D - .110, .0990), (0, -(D - .110) / 2 - .004, .0495), root, carc, bevel=0)
def handle(n, x, y, z, L, p, axis="x"):
    bm = bmesh.new(); bm_cyl(bm, .0055, -L / 2, L / 2, 18, axis=axis, bev=.001); from_bm(f"{n}_handle", bm, root, line, loc=(x, y - .034, z), parent=p)
    for i, s in enumerate((-1, 1)):
        q = s * (L / 2 - .03); b2 = bmesh.new(); bm_cyl(b2, .0040, -.0300, 0, 12, axis="y"); from_bm(f"{n}_handle_post_{i+1}", b2, root, line, loc=(x + (q if axis == "x" else 0), y, z + (q if axis == "z" else 0)), parent=p)
FY = -(D - .025)                        # plane of the base unit carcass fronts
for i in range(4):
    x = -W / 2 + UW * (i + .5)
    # base carcass as five boards, open at the front and top
    for s, nx in (("left", -1), ("right", 1)): box(f"base_{i+1}_side_{s}", (.016, D - .029, .764), (x + nx * (UW / 2 - .0083), -(D - .029) / 2 - .003, .0995 + .382), root, carc, bevel=0)
    box(f"base_{i+1}_floor", (UW - .034, D - .029, .016), (x, -(D - .029) / 2 - .003, .1080), root, carc, bevel=0)
    box(f"base_{i+1}_back", (UW - .034, .008, .740), (x, -.0075, .1165 + .370), root, carc, bevel=0)
    if i == 2:                          # three drawers under the hob
        for k, (z0, z1) in enumerate(((.105, .375), (.375, .645), (.645, .862))):
            p = empty(f"drawer_{k+1}", root, (x, FY, (z0 + z1) / 2)); n = f"drawer_{k+1}"
            box(f"{n}_front", (UW - G, .018, z1 - z0 - G), (0, -.0095, 0), root, gloss, bevel=.0010, parent=p)
            box(f"{n}_line", (UW - .06, .0024, .006), (0, -.0194, (z1 - z0) / 2 - .020), root, line, bevel=.0004, parent=p)
            handle(n, 0, -.0185, (z1 - z0) / 2 - .060, .32, p)
            hb = z1 - z0 - .09
            box(f"{n}_base", (UW - .060, .44, .010), (0, .222, -hb / 2 - .010), root, carc, bevel=0, parent=p)
            for s, nx in (("left", -1), ("right", 1)): box(f"{n}_side_{s}", (.012, .44, hb), (nx * (UW / 2 - .0360), .222, -.0040), root, carc, bevel=0, parent=p)
            box(f"{n}_end", (UW - .086, .012, hb), (0, .435, -.0040), root, carc, bevel=0, parent=p)
    else:
        L = -1 if i in (0, 3) else 1
        hx = x + L * (UW / 2 - .002); p = empty(f"door_base_{i+1}", root, (hx, FY, 0)); n = f"door_base_{i+1}"
        box(f"{n}_front", (UW - G, .018, .757 - G), (-L * (UW / 2 - .002), -.0095, .105 + .3785), root, gloss, bevel=.0010, parent=p)
        box(f"{n}_line", (UW - .06, .0024, .006), (-L * (UW / 2 - .002), -.0194, .842), root, line, bevel=.0004, parent=p)
        handle(n, -L * (UW - .055), -.0185, .70, .20, p, "z")
# top with a real cut out for the sink
SX, SW_, SD = -.90, .50, .38
bm = bmesh.new()
bm_slab(bm, (-W / 2, SX - SW_ / 2, SX + SW_ / 2, W / 2), (-D - .005, -.31 - SD / 2, -.31 + SD / 2, -.0010), -TOP, -.8640, [(1, 1)])
bm.transform(Matrix(((1, 0, 0, 0), (0, 0, 1, 0), (0, -1, 0, 0), (0, 0, 0, 1))))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
bmesh.ops.bevel(bm, geom=[e for e in bm.edges if e.calc_face_angle(0) > .7], offset=.0015, segments=2, profile=.5, affect="EDGES", clamp_overlap=True)
from_bm("worktop", bm, root, stone)
box("upstand", (W, .012, .060), (0, -.0072, TOP + .0304), root, stone, bevel=.001)
# sink bowl, open at the top, with a drain and a tap
def ring(w, d, r, z): return [Vector((SX + x, -.31 + y, z)) for x, y in rounded_rect(w, d, r, 8)]
loft("sink_bowl", [ring(SW_ + .020, SD + .020, .004, TOP - .0365), ring(SW_ - .006, SD - .006, .040, TOP - .046), ring(SW_ - .030, SD - .030, .050, TOP - .190), ring(SW_ - .080, SD - .080, .050, TOP - .205),
                  ring(SW_ - .078, SD - .078, .050, TOP - .207), ring(SW_ - .026, SD - .026, .050, TOP - .192), ring(SW_ - .003, SD - .003, .040, TOP - .0475), ring(SW_ + .021, SD + .021, .004, TOP - .0380)], root, steel, cap=False, closed=True, smooth=60)
prism("sink_floor", rounded_rect(.424, .304, .052, 8), TOP - .2071, TOP - .2051, root, steel, plane="xy", bevel=0, loc=(SX, -.31, 0))
lathe("sink_drain", [(0, .0004), (.030, .0004), (.038, .0022), (.040, .0010), (.040, 0), (0, 0)], root, line, 40, loc=(SX, -.31, TOP - .2049))
lathe("tap_base", [(0, 0), (.024, 0), (.024, .010), (.017, .016), (.017, .070), (.0135, .076), (0, .076)], root, line, 32, loc=(SX, -.070, TOP + .0002))
tube("tap_spout", smooth_path([(SX, -.070, TOP + .074), (SX, -.070, TOP + .20), (SX, -.105, TOP + .275), (SX, -.185, TOP + .285), (SX, -.225, TOP + .235)], 8), .0100, root, line, 18)
tl = empty("tap_lever", root, (SX + .0170, -.070, TOP + .045))
bm = bmesh.new(); bm_cyl(bm, .0105, -.0010, .0180, 20, axis="x", bev=.001); from_bm("tap_lever_hub", bm, root, line, parent=tl)
tube("tap_lever_arm", [Vector((.012, 0, .006)), Vector((.022, 0, .030)), Vector((.034, 0, .075))], .0042, root, line, 12, parent=tl)
# hob over the drawers
HX = -W / 2 + UW * 2.5
box("hob_glass", (.56, .49, .0060), (HX, -.300, TOP + .0032), root, glassb, bevel=.0015)
for i, (dx, dy, r) in enumerate(((-.14, .11, .075), (.14, .11, .095), (-.14, -.09, .095), (.14, -.09, .075))):
    lathe(f"hob_ring_{i+1}", [(r - .0022, 0), (r - .0022, .0005), (r, .0005), (r, 0)], root, line, 64, loc=(HX + dx, -.300 + dy, TOP + .00625))
for i in range(4): lathe(f"hob_knob_{i+1}", [(0, 0), (.015, 0), (.0135, .015), (0, .016)], root, line, 24, loc=(HX - .075 + .05 * i, -.515, TOP + .0064))
# wall units, with a gap for the hood over the hob
for i in (0, 1, 3):
    x = -W / 2 + UW * (i + .5); FYW = -WD + .0205
    for s, nx in (("left", -1), ("right", 1)): box(f"wall_unit_{i+1}_side_{s}", (.016, WD - .024, WZ1 - WZ0), (x + nx * (UW / 2 - .0083), -(WD - .024) / 2 - .003, (WZ0 + WZ1) / 2), root, carc, bevel=0)
    for s, z in (("floor", WZ0 + .008), ("shelf", (WZ0 + WZ1) / 2), ("roof", WZ1 - .008)): box(f"wall_unit_{i+1}_{s}", (UW - .034, WD - .032, .016), (x, -(WD - .032) / 2 - .0110, z), root, carc, bevel=0)
    box(f"wall_unit_{i+1}_back", (UW - .034, .007, WZ1 - WZ0), (x, -.0068, (WZ0 + WZ1) / 2), root, carc, bevel=0)
    L = -1 if i in (0, 3) else 1
    hx = x + L * (UW / 2 - .002); p = empty(f"door_wall_{i+1}", root, (hx, FYW - .0030, 0)); n = f"door_wall_{i+1}"; dx = -L * (UW / 2 - .002)
    box(f"{n}_front", (UW - G, .018, WZ1 - WZ0), (dx, -.0095, (WZ0 + WZ1) / 2), root, gloss, bevel=.0010, parent=p)
    for k, z in enumerate((WZ0 + .10, WZ1 - .10)): box(f"{n}_line_{k+1}", (UW - .06, .0024, .006), (dx, -.0194, z), root, line, bevel=.0004, parent=p)
    handle(n, -L * (UW - .055), -.0185, WZ0 + .22, .16, p, "z")
def hr(w, d, z): return [Vector((HX + x, -d / 2 - .001 + y, z)) for x, y in rounded_rect(w, d, .004, 4)]
loft("hood_canopy", [hr(.590, .480, 1.600), hr(.590, .480, 1.655), hr(.250, .260, 1.840), hr(.250, .260, 1.8405)], root, white, smooth=25)
prism("hood_chimney", [(-.110, 1.8410), (.110, 1.8410), (.110, 2.690), (-.110, 2.690)], -.235, -.0010, root, white, bevel=.0015, loc=(HX, 0, 0))
box("hood_filter", (.50, .38, .0060), (HX, -.245, 1.5966), root, steel, bevel=.001)
for i in range(3): bm = bmesh.new(); bm_cyl(bm, .0060, -.0030, 0, 16, axis="y"); from_bm(f"hood_button_{i+1}", bm, root, line, loc=(HX - .03 + .03 * i, -.4811, 1.628))

finish(a, {
    "02_closeup_sink": dict(direction=(-.3, -1, .8), box=((-1.2, -.6, .8), (-.6, -.05, 1.2)), lens=60),
    "03_hob_and_hood": dict(direction=(-.5, -1, .35), box=((0, -.6, .85), (.65, 0, 1.9)), lens=55),
}, hero=(-.5, -1, .28))
