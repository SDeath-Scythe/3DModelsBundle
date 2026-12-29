"""Ceiling air conditioner that blows four ways. It fills one 60 cm ceiling tile and hangs just below the ceiling at z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("cassette-ac")
white = mat("plastic_white", "#f3f2ee", .38)
grey = mat("plastic_grey", "#c9cac8", .5)
dark = mat("rubber_black", "#1b1c1e", .7)
led = mat("led_green", "#39c46a", .4, emit="#39c46a", estr=2)
H = .310
rr = lambda s, z, r: [Vector((x, y, z)) for x, y in rounded_rect(2 * s, 2 * s, r, 6)]
# outer frame of the panel, from the ceiling down to the edge of the air slots
loft("panel_frame", [rr(H, -.0005, .020), rr(H, -.012, .020), rr(H - .010, -.026, .018), rr(H - .034, -.0325, .014), rr(H - .038, -.0320, .013), rr(H - .038, -.0050, .013)], root, white, cap=False, smooth=60)
s0, s1 = H - .0385, .192                                   # slot ring between frame and grille
box("slot_floor", (2 * s0 + .010, 2 * s0 + .010, .004), (0, 0, -.0040), root, dark, bevel=0)
loft("grille_frame", [rr(s1, -.0062, .010), rr(s1, -.030, .010), rr(s1 - .003, -.0335, .010), rr(s1 - .022, -.0335, .006), rr(s1 - .022, -.0062, .006)], root, white, cap=False, smooth=40)
g = s1 - .0215
for i in range(17):
    y = -g + 2 * g * (i + .5) / 17
    box(f"grille_bar_{i+1}", (2 * g, .0110, .0035), (0, y, -.0290), root, white, bevel=.0008, seg=1, rot=(math.radians(28), 0, 0))
for i in range(3): box(f"grille_rib_{i+1}", (.004, 2 * g, .010), ((i - 1) * .11, 0, -.0200), root, grey, bevel=0)
# corner bridges and the four flaps
for i in range(4):
    e = empty(f"side_{i+1}", root); e.rotation_euler = (0, 0, i * math.pi / 2)
    m = (s0 + s1) / 2; w = s0 - s1
    box(f"corner_{i+1}", (w + .004, w + .004, .026), (m, m, -.0192), root, white, bevel=.002, parent=e)
    ob = box(f"flap_{i+1}", (2 * s1 - .012, .052, .0045), (0, -.0225, 0), root, white, bevel=.0015, parent=empty(f"flap_pivot_{i+1}", root, (0, -s1 - .008, -.0290), parent=e))
    ob.parent.rotation_euler = (math.radians(24), 0, 0)
    for sx in (-1, 1): cyl(f"flap_pin_{i+1}_{'l' if sx < 0 else 'r'}", .003, .016, (sx * (s1 - .0065) - (.016 if sx < 0 else 0), -s1 - .008, -.0290), root, grey, 10, axis="x", parent=e)
box("receiver", (.030, .010, .002), (H - .058, -(H - .022), -.0296), root, dark, bevel=.0006, rot=(math.radians(-15.2), 0, 0))
cyl("status_led", .0018, .0012, (H - .085, -(H - .022), -.0299), root, led, 12, rot=(math.radians(-15.2), 0, 0))
finish(a, {
    "02_closeup_flap": dict(direction=(-.4, -1, -.7), box=((-.31, -.31, -.05), (0, -.1, 0)), lens=65),
    "03_corner": dict(direction=(1, -.8, -.7), box=((.1, -.31, -.05), (.31, -.1, 0)), lens=70),
}, hero=(-.5, -1, -.75), lift=2.7)
