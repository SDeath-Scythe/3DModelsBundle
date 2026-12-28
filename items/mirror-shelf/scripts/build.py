"""Square bathroom mirror in a thick black frame, with a glass shelf on chrome brackets under it, a cup in a holder and small bottles. Back on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

S, FR, FD = .70, .045, .030             # mirror size with frame, frame width and depth
SZ = -.13                               # shelf height below the mirror's lower edge
SW, SD = .56, .125

a = args()
root = start("mirror-shelf")
black = mat("wood_black", "#1c1b1a", .38)
mirror = mat("mirror", "#eef1f2", .02, metal=1)
chrome = mat("metal_chrome", "#dfe1e3", .07, metal=1)
glass = mat("glass_shelf", "#cfe6e1", .04, alpha=.35)
frost = mat("glass_frosted", "#eef3f2", .55, alpha=.75)
bot = mat("plastic_cream", "#e9e2d2", .35); bot2 = mat("plastic_sage", "#a9b59a", .35)
cap = mat("plastic_dark", "#2a2826", .4)
soap = mat("paper_soap", "#f0ead9", .7)

h = S / 2
for n, pts in (("bottom", [(-h, 0), (h, 0), (h - FR, FR), (-h + FR, FR)]), ("top", [(-h + FR, S - FR), (h - FR, S - FR), (h, S), (-h, S)]),
               ("left", [(-h, .0003), (-h + FR, FR + .0003), (-h + FR, S - FR - .0003), (-h, S - .0003)]), ("right", [(h, .0003), (h, S - .0003), (h - FR, S - FR - .0003), (h - FR, FR + .0003)])):
    prism(f"frame_{n}", pts, -FD, -.0005, root, black, bevel=.0022, uv=.5)
box("mirror_glass", (S - 2 * FR + .010, .004, S - 2 * FR + .010), (0, -.0125, h), root, mirror, bevel=0)
box("mirror_back", (S - .03, .0080, S - .03), (0, -.0055, h), root, cap, bevel=0)
prism("shelf_glass", rounded_rect(SW, SD, .014, 6, (0, -.012 - SD / 2)), SZ, SZ + .006, root, glass, plane="xy", bevel=.0008)
for sx, s in ((-1, "left"), (1, "right")):
    x = sx * (SW / 2 - .035)
    o = lathe(f"bracket_plate_{s}", [(0, 0), (.0190, 0), (.0190, .003), (.0165, .006), (.0110, .008), (.0105, .034), (0, .035)], root, chrome, 32, axis="y", loc=(x, 0, SZ - .0085)); o.rotation_euler = (0, 0, math.pi)
    cyl(f"bracket_knob_{s}", .0085, .0045, (x, -.024, SZ + .0062), root, chrome, 24, bev=.001)
rail = [Vector((-SW / 2 + .018, -.030, 0)), Vector((-SW / 2 + .018, -SD + .006, 0)), Vector((-SW / 2 + .034, -SD - .004, 0)), Vector((SW / 2 - .034, -SD - .004, 0)), Vector((SW / 2 - .018, -SD + .006, 0)), Vector((SW / 2 - .018, -.030, 0))]
tube("shelf_rail", rail, .0028, root, chrome, 10, loc=(0, 0, SZ + .034))
for i, (x, y) in enumerate(((-SW / 2 + .018, -.034), (SW / 2 - .018, -.034), (-.12, -SD - .004), (.12, -SD - .004))):
    cyl(f"rail_post_{i+1}", .0025, .0270, (x, y, SZ + .0063), root, chrome, 12)
z = SZ + .0064
def bottle(n, x, y, r, hh, m):
    lathe(f"bottle_{n}", [(0, 0), (r - .001, 0), (r, .0012), (r, hh * .74), (r * .86, hh * .81), (r * .46, hh * .845), (0, hh * .846)], root, m, 28, loc=(x, y, z))
    lathe(f"bottle_{n}_cap", [(0, hh * .8463), (r * .60, hh * .8463), (r * .60, hh - .001), (r * .56, hh), (0, hh)], root, cap, 24, loc=(x, y, z))
for n, (x, m) in enumerate(((-.075, bot), (-.036, bot2), (.003, bot)), 1): bottle(n, x, -.062, .0145, .078, m)
box("soap_box", (.050, .034, .018), (.060, -.066, z + .0091), root, soap, bevel=.0025)
lathe("cup", [(0, 0), (.026, 0), (.0275, .002), (.0330, .098), (.0325, .099), (.0308, .098), (.0255, .006), (0, .005)], root, frost, 36, loc=(.165, -.066, z))

finish(a, {
    "02_closeup_shelf": dict(direction=(-.4, -1, .45), box=((-.29, -.14, SZ - .02), (.29, 0, SZ + .11)), lens=65),
    "03_frame_corner": dict(direction=(-.7, -1, .4), box=((-.35, -.03, .5), (-.15, 0, .7)), lens=75),
}, hero=(-.5, -1, .15), lift=1.2)
