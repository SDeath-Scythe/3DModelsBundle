"""Lift cabin, 1.6 m wide and 1.4 m deep inside: steel walls with wood panels, a mirror, a hand rail, buttons and a lit ceiling. The open front is on y = 0 and the cabin goes back from it."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("lift-cabin")
steel = mat("steel_brushed", "#b9bcbf", .34, metal=1)
wood = mat("wood_walnut", "#c9a98e", .4, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.2, coat=.2)
mirror = mat("mirror", "#e6e9ea", .02, metal=1)
chrome = mat("metal_chrome", "#dfe1e3", .12, metal=1)
floor_ = mat("granite_dark", "#ffffff", .22, tex="granite_dark.jpg", coat=.2)
black = mat("glass_black", "#0c0d0f", .08, coat=.5)
white = mat("paint_white", "#efeeea", .5)
glow = mat("light_panel", "#ffffff", .4, emit="#fff3dc", estr=11)
lit = mat("light_red", "#ff5a3c", .4, emit="#ff5a3c", estr=2)
ring = mat("light_ring", "#ffe2a8", .4, emit="#ffcf73", estr=2)
W, D, H, T = 1.60, 1.40, 2.30, .030; Y0, Y1 = .002, .002 + T + D       # inside from Y0 + T to Y1
X = W / 2
FRONT, ROOF = empty("front", root), empty("top", root)        # the viewer hides these two when you look through them
box("floor_plate", (W + 2 * T, Y1 + T - Y0, .030), (0, (Y0 + Y1 + T) / 2, -.0220), root, steel, bevel=0)
box("floor", (W - .001, D + T - .001, .0070), (0, (Y0 + Y1) / 2, -.0036), root, floor_, bevel=0, uv=.8)
box("roof", (W + 2 * T, Y1 + T - Y0, .030), (0, (Y0 + Y1 + T) / 2, H + .0152), root, steel, bevel=0, parent=ROOF)
for sx, s in ((-1, "left"), (1, "right")): box(f"wall_{s}", (T, Y1 - Y0 + T, H + .0068), (sx * (X + T / 2), (Y0 + Y1 + T) / 2, H / 2 - .0034), root, steel, bevel=0)
box("wall_back", (W - .0004, T, H + .0068), (0, Y1 + T / 2, H / 2 - .0034), root, steel, bevel=0)
# front returns beside the 0.9 m opening, and the head above it
CW, CH = .900, 2.050; fw = X - CW / 2
for sx, s in ((-1, "left"), (1, "right")): box(f"front_{s}", (fw - .0004, T, H - .0004), (sx * (CW / 2 + fw / 2), Y0 + T / 2, H / 2), root, steel, bevel=.001, parent=FRONT)
box("front_head", (CW - .0004, T, H - CH), (0, Y0 + T / 2, (H + CH) / 2 - .0002), root, steel, bevel=.001, parent=FRONT)
yi = Y0 + T
# side panels: two wood boards a side over a steel skirting, small shadow gaps between
for sx, s in ((-1, "left"), (1, "right")):
    for i in range(2):
        w = D / 2 - .012
        box(f"panel_{s}_{i+1}", (.012, w, 1.98), (sx * (X - .0062), yi + D / 4 + i * D / 2, .150 + .99), root, wood, bevel=.0015, grain="z")
    box(f"skirting_{s}", (.012, D - .002, .125), (sx * (X - .0062), yi + D / 2, .0640), root, steel, bevel=.001)
box("skirting_back", (W - .026, .012, .125), (0, Y1 - .0062, .0640), root, steel, bevel=.001)
box("panel_back", (W - .030, .012, .785), (0, Y1 - .0062, .150 + .3925), root, wood, bevel=.0015, grain="x")
box("mirror_back", (W - .030, .006, 1.170), (0, Y1 - .0032, .9475 + .585), root, mirror, bevel=0)
# hand rail on the back and the left side
for nm, p, wall_ in (("back", [(-X + .12, Y1 - .055, .895), (X - .12, Y1 - .055, .895)], "y"), ("left", [(-X + .058, yi + .16, .895), (-X + .058, Y1 - .16, .895)], "x")):
    p = [Vector(q) for q in p]; d = (p[1] - p[0]).normalized()
    tube(f"hand_rail_{nm}", p, .017, root, chrome, 24)
    for i, e in enumerate((p[0] + d * .10, p[1] - d * .10)):
        q = Vector((e.x, Y1 - .0120, e.z)) if wall_ == "y" else Vector((-X + .0120, e.y, e.z))
        tube(f"rail_bracket_{nm}_{i+1}", [q, e], .0085, root, chrome, 16)
        cyl(f"rail_rose_{nm}_{i+1}", .022, .005, (q.x if wall_ == "x" else q.x, q.y - (.005 if wall_ == "y" else 0), q.z), root, chrome, 28, axis="y" if wall_ == "y" else "x")
# buttons on the right side by the door
px, py = X - .0124, yi + .20
box("panel_plate", (.006, .190, 1.20), (px - .0030, py, 1.250), root, steel, bevel=.0015)
box("panel_display", (.003, .130, .090), (px - .0072, py, 1.755), root, black, bevel=.001)
for n, (y, z, w, h) in enumerate(((0, .020, .018, .004), (0, 0, .018, .004), (0, -.020, .018, .004), (-.0105, .010, .004, .015), (-.0105, -.010, .004, .015))): box(f"digit_bar_{n+1}", (.001, w, h), (px - .0090, py - .02 + y, 1.755 + z), root, lit, bevel=0)
prism("arrow", [(py + .028 + y, 1.755 + z) for y, z in ((0, .020), (.016, .002), (.006, .002), (.006, -.020), (-.006, -.020), (-.006, .002), (-.016, .002))], px - .0096, px - .0086, root, lit, plane="yz")
for i in range(10):
    y, z = py + (.035 if i % 2 == 0 else -.035), 1.02 + .115 * (i // 2)
    on = i == 5
    lathe(f"button_{i+1}", [(0, .0062), (0, .0062), (.0165, .0062), (.0165, .0105), (.0150, .0118), (0, .0118)][1:], root, chrome, 28, loc=(px, y, z), rot=(0, math.radians(-90), 0))
    lathe(f"button_ring_{i+1}", [(.0172, .0058), (.0205, .0058), (.0205, .0082), (.0172, .0082), (.0172, .0058)], root, ring if on else black, 28, loc=(px, y, z), rot=(0, math.radians(-90), 0))
# floor numbers on the buttons, in the same bars as the display: a top, b c right, d bottom, e f left, g middle
SEG = dict(a=(0, 1, 1), b=(1, .5, 0), c=(1, -.5, 0), d=(0, -1, 1), e=(-1, -.5, 0), f=(-1, .5, 0), g=(0, 0, 1))
NUM = ("abcdef", "bc", "abged", "abgcd", "fgbc", "afgcd", "afgedc", "abc", "abcdefg", "abcdfg")
for i in range(10):
    bm = bmesh.new(); t = str(i + 1)
    for j, ch in enumerate(t):
        u0 = (j - (len(t) - 1) / 2) * .0100 - (.0030 if t == "1" else 0)
        for q in NUM[int(ch)]:
            u, v, flat_ = SEG[q]; bm_box(bm, (.0014, *((.0074, .0014) if flat_ else (.0014, .0064))), (0, -(u0 + u * .0030), v * .0060))
    from_bm(f"button_number_{i+1}", bm, root, black, loc=(px - .0120, py + (.035 if i % 2 == 0 else -.035), 1.02 + .115 * (i // 2)))
for i, (y, m) in enumerate(((.035, black), (-.035, lit))): lathe(f"button_low_{i+1}", [(0, .0058), (.0175, .0058), (.0175, .0100), (.0160, .0112), (0, .0112)], root, m, 28, loc=(px, py + y, .84), rot=(0, math.radians(-90), 0))
for i in range(5): box(f"speaker_slot_{i+1}", (.0010, .070, .003), (px - .0063, py, .715 + .010 * i), root, black, bevel=0)
# ceiling: white tray with one glowing panel and four small lights
box("ceiling", (W - .002, D - .002, .012), (0, yi + D / 2, H - .0068), root, white, bevel=0, parent=ROOF)
box("ceiling_light", (.90, .74, .010), (0, yi + D / 2, H - .0180), root, glow, bevel=.001, parent=ROOF)
for sx, s in ((-1, "left"), (1, "right")): box(f"light_frame_{s}", (.022, .784, .020), (sx * .4614, yi + D / 2, H - .0230), root, chrome, bevel=.002, parent=ROOF)
for sy, s in ((-1, "front"), (1, "back")): box(f"light_frame_{s}", (.9004, .022, .020), (0, yi + D / 2 + sy * .3812, H - .0230), root, chrome, bevel=.002, parent=ROOF)
finish(a, {
    "02_buttons": dict(direction=(-1, -.3, .1), box=((.75, .08, .65), (.80, .36, 1.85)), lens=60),
    "03_inside": dict(direction=(-.25, -1, .12), box=((-.8, 0, 0), (.8, 1.4, 2.3)), lens=40),
}, hero=(-.45, -1, .12))
