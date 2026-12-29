"""Room safe: a grey steel box with a keypad and a round handle. The door opens. Front faces -Y."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("room-safe")
grey = mat("paint_safe", "#4a4d51", .55, normal="paint_n.jpg", nstr=.05)
dark = mat("metal_dark", "#2a2b2d", .45, metal=.7)
steel = mat("metal_silver", "#c9ccd0", .28, metal=1)
black = mat("plastic_black", "#161718", .40)
key = mat("key_white", "#e9e9e6", .5)
felt = mat("carpet_charcoal", "#3a3a3d", .97, sheen=.4)
screen = mat("glass_black", "#0c0d0f", .08, coat=.5)
lit = mat("light_green", "#6dffa0", .4, emit="#4dff8c", estr=2.5)
W, D, H, T = .400, .350, .230, .005; F0 = .006; DT = .012
yF, yB = -D / 2, D / 2; zc = F0 + H / 2
for sx, s in ((-1, "left"), (1, "right")): box(f"side_{s}", (T, D, H), (sx * (W / 2 - T / 2), 0, zc), root, grey, bevel=.0012)
for sz, s in ((-1, "bottom"), (1, "top")): box(f"{s}", (W - 2 * T - .0004, D, T), (0, 0, zc + sz * (H / 2 - T / 2)), root, grey, bevel=.0008)
box("back", (W - 2 * T - .0006, T, H - 2 * T - .0006), (0, yB - T / 2 - .0002, zc), root, grey, bevel=0)
box("felt", (W - 2 * T - .001, D - DT - .032, .003), (0, .012, F0 + T + .0012), root, felt, bevel=0)
# inner frame the door closes on
f = .016; yf = yF + DT + .0075
for sx, s in ((-1, "left"), (1, "right")): box(f"frame_{s}", (f, .006, H - 2 * T - .0006), (sx * (W / 2 - T - f / 2 - .0002), yf, zc), root, dark, bevel=0)
for sz, s in ((-1, "bottom"), (1, "top")): box(f"frame_{s}", (W - 2 * T - 2 * f - .0010, .006, f), (0, yf, zc + sz * (H / 2 - T - f / 2 - .0002)), root, dark, bevel=0)
for i, (x, y) in enumerate(((-.17, -.14), (.17, -.14), (-.17, .14), (.17, .14))): cyl(f"foot_{i+1}", .010, F0 + .0004, (x, y, 0), root, black, 20)
# door, hinged on the left
dw, dh = W - 2 * T - .003, H - 2 * T - .003
P = empty("door", root, (-dw / 2, yF + .0005, 0))
X = lambda x: x + dw / 2
box("door_plate", (dw, DT, dh), (X(0), DT / 2, zc), root, grey, bevel=.0015, parent=P)
box("bolt_case", (.150, .0205, .120), (X(.080), DT + .0100, zc), root, dark, bevel=.002, parent=P)
for i, z in enumerate((-.032, .032)): cyl(f"bolt_{i+1}", .0075, .060, (X(.112), DT + .0110, zc + z), root, steel, 24, bev=.0015, axis="x", parent=P)
for i, z in enumerate((-.075, .075)): cyl(f"hinge_{i+1}", .0038, .034, (.0022, .0060, zc + z - .017), root, steel, 16, parent=P) 
prism("keypad", rounded_rect(.112, .150, .008, 6, c=(X(-.075), zc)), -.0100, .0004, root, black, bevel=.002, parent=P)
box("display", (.088, .0014, .026), (X(-.075), -.0104, zc + .048), root, screen, bevel=0, parent=P)
# "OPEN" in small lit bars
def bars(x, pts):
    for (u0, v0, u1, v1) in pts:
        BAR.append((x + (u0 + u1) / 2, (v0 + v1) / 2, abs(u1 - u0) + .0016, abs(v1 - v0) + .0016))
BAR = []; u, v = .0072, .0130
bars(0, [(0, 0, 0, v), (u, 0, u, v), (.0017, 0, u - .0017, 0), (.0017, v, u - .0017, v)])
bars(.0145, [(0, 0, 0, v), (.0017, v, u, v), (u, v / 2 + .0017, u, v - .0017), (.0017, v / 2, u, v / 2)])
bars(.0290, [(0, 0, 0, v), (.0017, v, u, v), (.0017, v / 2, u * .8, v / 2), (.0017, 0, u, 0)])
bars(.0435, [(0, 0, 0, v), (u, 0, u, v), (.0017, v, u - .0017, v)])
for i, (x, z, w_, h_) in enumerate(BAR): box(f"text_bar_{i+1}", (w_, .0006, h_), (X(-.075) - .0255 + x, -.0116, zc + .048 - v / 2 + z), root, lit, bevel=0, parent=P)
for r in range(4):
    for c in range(3): box(f"key_{r * 3 + c + 1}", (.022, .0040, .0165), (X(-.075) + (c - 1) * .029, -.0112, zc + .016 - r * .0235), root, key if r < 3 or c == 1 else (dark if c == 0 else steel), bevel=.0015, parent=P)
R_ = dict(loc=(X(.085), 0, zc), rot=(math.pi / 2, 0, 0), parent=P)
lathe("handle_rose", [(0, -.0006), (.031, -.0006), (.031, .003), (.028, .005), (.012, .005), (.012, .018), (0, .018)], root, steel, 48, **R_)
lathe("handle_knob", [(0, .0175), (.0225, .0175), (.0240, .0195), (.0240, .031), (.0220, .033), (0, .033)], root, steel, 48, **R_)
box("handle_grip", (.012, .0100, .058), (X(.085), -.0370, zc), root, steel, bevel=.003, parent=P)
finish(a, {
    "02_closeup_keypad": dict(direction=(-.35, -1, .2), box=((-.14, -.19, .04), (-.01, -.17, .20)), lens=75),
    "03_closeup_handle": dict(direction=(-.8, -1, .35), box=((.03, -.23, .07), (.14, -.17, .17)), lens=75),
}, hero=(-.6, -1, .35))
