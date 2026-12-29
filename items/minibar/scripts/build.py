"""Minibar: a small fridge with a black door that opens, two glass shelves, door racks and drinks inside. Front faces -Y."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("minibar")
black = mat("paint_black", "#1d1e20", .42)
door_m = mat("glass_black", "#101113", .10, coat=.6)
white = mat("plastic_white", "#efeeea", .45)
seal = mat("rubber_grey", "#8b8d90", .8)
chrome = mat("metal_chrome", "#dfe1e3", .15, metal=1)
glass = mat("glass_clear", "#dfeeea", .06, alpha=.30, double=True)
glow = mat("light_cold", "#ffffff", .4, emit="#f2f8ff", estr=2.5)
water = mat("bottle_clear", "#cfe4ea", .08, alpha=.45)
blue = mat("cap_blue", "#2a6fc0", .5)
red = mat("can_red", "#b8252b", .3, metal=.5)
gold = mat("can_gold", "#c9a24a", .3, metal=.7)
green = mat("bottle_green", "#2f5a35", .10, coat=.5)
brown = mat("choc_brown", "#5a3420", .5)
W, D, H, T = .400, .420, .550, .032; F0 = .014              # case, wall thickness, feet
DT = .046                                                  # door thickness
yF, yB = -D / 2 + DT + .004, D / 2                         # case front (door in front of it) and back
z0, z1 = F0, F0 + H
def shell(name, w, h, y0, y1, zc, m, bev): return box(name, (w, y1 - y0, h), (0, (y0 + y1) / 2, zc), root, m, bevel=bev)
zc = (z0 + z1) / 2
for sx, s in ((-1, "left"), (1, "right")):
    box(f"side_{s}", (.012, yB - yF, H), (sx * (W / 2 - .006), (yF + yB) / 2, zc), root, black, bevel=.002)
    box(f"liner_{s}", (T - .0124, yB - yF - .030, H - 2 * T), (sx * (W / 2 - .0122 - (T - .0124) / 2), (yF + yB) / 2 - .0142, zc), root, white, bevel=0)
box("top", (W - .0246, yB - yF, .012), (0, (yF + yB) / 2, z1 - .0062), root, black, bevel=.001)
box("bottom", (W - .0246, yB - yF, .012), (0, (yF + yB) / 2, z0 + .0062), root, black, bevel=.001)
box("back", (W - .0246, .012, H - .0252), (0, yB - .0062, zc), root, black, bevel=0)
box("liner_top", (W - .0248, yB - yF - .030, T - .0126), (0, (yF + yB) / 2 - .0142, z1 - .0124 - (T - .0126) / 2), root, white, bevel=0)
box("liner_bottom", (W - .0248, yB - yF - .030, T - .0126), (0, (yF + yB) / 2 - .0142, z0 + .0124 + (T - .0126) / 2), root, white, bevel=0)
box("liner_back", (W - .0250, .0150, H - .0256), (0, yB - .0205, zc), root, white, bevel=0)
for i, (x, y) in enumerate(((-.16, yF + .03), (.16, yF + .03), (-.16, yB - .03), (.16, yB - .03))): cyl(f"foot_{i+1}", .014, F0 + .0004, (x, y, 0), root, seal, 24, bev=.001)
box("cooling_unit", (.24, .038, .090), (0, yB - .0472, z1 - T - .062), root, white, bevel=.008)
box("light", (.060, .010, .024), (0, yB - .0705, z1 - T - .062), root, glow, bevel=.003)
IW = W - 2 * T
SH = (z0 + T + .165, z0 + T + .300)
ys0, ys1 = yF + .090, yB - .0300
for i, z in enumerate(SH):
    box(f"shelf_{i+1}", (IW - .004, ys1 - ys0, .005), (0, (ys0 + ys1) / 2, z), root, glass, bevel=.001)
    box(f"shelf_edge_{i+1}", (IW - .004, .008, .011), (0, ys0 - .0038, z), root, chrome, bevel=.002)
    for sx, s in ((-1, "left"), (1, "right")): box(f"shelf_rest_{s}_{i+1}", (.008, ys1 - ys0 - .02, .006), (sx * (IW / 2 - .0038), (ys0 + ys1) / 2, z - .0054), root, white, bevel=.001)
# the door turns on its right edge
P = empty("door", root, (W / 2 - .004, -D / 2 + DT, 0))
def dx(x): return x - (W / 2 - .004)
box("door_panel", (W, DT - .012, H), (dx(0), -DT + (DT - .012) / 2, zc), root, door_m, bevel=.004, parent=P)
box("door_liner", (W - .030, .0125, H - .030), (dx(0), -.0060, zc), root, white, bevel=.003, parent=P)
for nm, size, c in (("top", (W - .034, .006, .012), (0, z1 - .024)), ("bottom", (W - .034, .006, .012), (0, z0 + .024)), ("left", (.012, .006, H - .0604), (-W / 2 + .023, zc)), ("right", (.012, .006, H - .0604), (W / 2 - .023, zc))):
    box(f"door_seal_{nm}", size, (dx(c[0]), .0026, c[1]), root, seal, bevel=0, parent=P)
box("door_handle", (.014, .018, .150), (dx(-W / 2 + .026), -DT - .0080, z1 - .13), root, chrome, bevel=.004, parent=P)
RW = IW - .060
for i, z in enumerate((z0 + .060, z0 + .300)):
    box(f"rack_floor_{i+1}", (RW, .070, .005), (dx(0), .0352, z), root, white, bevel=.001, parent=P)
    box(f"rack_front_{i+1}", (RW, .004, .050), (dx(0), .0718, z + .0225), root, glass, bevel=.001, parent=P)
    for sx, s in ((-1, "left"), (1, "right")): box(f"rack_side_{s}_{i+1}", (.004, .068, .050), (dx(sx * (RW / 2 + .0016)), .0354, z + .0225), root, white, bevel=.001, parent=P)
def bottle(name, x, y, z, h, r, m, cap, parent=None):
    lathe(name, [(0, 0), (r * .86, 0), (r, .006), (r, h * .60), (r * .40, h * .80), (r * .36, h * .915), (0, h * .915)], root, m, 28, loc=(x, y, z), parent=parent)
    lathe(name + "_cap", [(r * .30, h * .905), (r * .45, h * .905), (r * .45, h), (0, h)], root, cap, 24, loc=(x, y, z), parent=parent)
def can(name, x, y, z, m, parent=None):
    lathe(name, [(0, 0), (.022, 0), (.0265, .006), (.0265, .094), (.0225, .104), (.0225, .1065), (.0212, .1065), (.0205, .1025), (0, .1025)], root, m, 32, loc=(x, y, z), parent=parent)
fl = z0 + T - .0004
bottle("water_1", -.110, .06, fl, .150, .027, water, blue); bottle("water_2", -.045, .06, fl, .150, .027, water, blue); bottle("water_3", .020, .06, fl, .150, .027, water, blue)
bottle("water_4", .088, .06, fl, .150, .027, water, blue)
for i in range(4): can(f"can_low_{i+1}", -.110 + .066 * i, .02, SH[0] + .0022, red if i < 2 else gold)
for i in range(3): can(f"can_top_{i+1}", -.115 + .062 * i, .00, SH[1] + .0022, gold if i == 1 else red)
box("snack_1", (.030, .100, .012), (.080, -.01, SH[1] + .0082), root, brown, bevel=.002); box("snack_2", (.030, .100, .012), (.082, -.012, SH[1] + .0199), root, red, bevel=.002)
for i in range(3): bottle(f"door_bottle_{i+1}", dx(-.085 + .085 * i), .036, z0 + .0622, .195, .029, green if i != 1 else water, gold if i != 1 else blue, parent=P)
for i in range(4): can(f"door_can_{i+1}", dx(-.095 + .063 * i), .036, z0 + .3022, red if i % 2 else gold, parent=P)
# two hinges on the turning line: a plate and a pin on the case, a knuckle on the door
for s, zp, zk, zq in (("top", z1 + .0013, z1 - .0110, z1 - .0120), ("bottom", z0 - .0013, z0 + .0010, z0 - .0020)):
    box(f"hinge_plate_{s}", (.030, .028, .003), (W / 2 - .0155, yF + .0060, zp), root, chrome, bevel=.0005)
    cyl(f"hinge_pin_{s}", .0022, .0140, (W / 2 - .004, -D / 2 + DT, zq), root, chrome, 16)
    cyl(f"hinge_knuckle_{s}", .0037, .0100, (0, 0, zk), root, black, 20, parent=P)
    box(f"hinge_arm_{s}", (.0070, .0130, .0098), (0, -.0070, zk + .0050), root, black, bevel=0, parent=P)
P.rotation_euler.z = math.radians(88)
finish(a, {
    "02_inside": dict(direction=(-.35, -1, .25), box=((-.2, -.2, 0), (.2, .2, .56)), lens=60),
    "03_door_rack": dict(direction=(-1, -.6, .45), box=((.10, -.57, .02), (.27, -.15, .56)), lens=60),
}, hero=(-.75, -1, .35))
