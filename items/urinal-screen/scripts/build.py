"""Screen between two urinals: a dark walnut board that stands out from the wall on two steel brackets. The back is on y = 0, z = 0 is the lower edge."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("urinal-screen")
wood = mat("laminate_walnut", "#c9a98e", .42, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.12, coat=.15)
dark = mat("steel_dark", "#4a4d50", .5, metal=1)
edge = mat("edge_black", "#26211e", .5)
steel = mat("steel_brushed", "#b9bcbf", .30, metal=1)
D, H, T, G = .600, 1.300, .030, .030                    # depth, height, thickness, gap to the wall
P = [(y, z + H / 2) for y, z in rounded_rect(D, H, .060, 12)]
prism("board", [(y - G - D / 2, z) for y, z in P], -T / 2 + .0008, T / 2 - .0008, root, edge, plane="yz", bevel=.001)
Q = [(y * (D - .008) / D - G - D / 2, H / 2 + (z - H / 2) * (H - .008) / H) for y, z in P]
prism("board_face_left", Q, -T / 2, -T / 2 + .0010, root, wood, plane="yz")
prism("board_face_right", Q, T / 2 - .0010, T / 2, root, wood, plane="yz")
for i, z in enumerate((.18, H - .18)):
    n = ("low", "high")[i]
    prism(f"bracket_{n}_plate", rounded_rect(.080, .060, .008, 6), -.0045, -.0002, root, steel, bevel=.001, loc=(0, 0, z))
    for s in (-1, 1):
        w = 'left' if s < 0 else 'right'
        cyl(f"bracket_{n}_plate_screw_{w}", .0055, .0018, (s * .029, -.0063, z), root, steel, 20, axis="y")
        cyl(f"bracket_{n}_plate_socket_{w}", .0026, .0004, (s * .029, -.0066, z), root, dark, 6, axis="y")
        box(f"bracket_{n}_cheek_{'left' if s < 0 else 'right'}", (.004, .072, .046), (s * (T / 2 + .0021), -.0405, z), root, steel, bevel=.0012)
        cyl(f"bracket_{n}_screw_{'left' if s < 0 else 'right'}", .0065, .003, (s * (T / 2 + .0040) if s > 0 else s * (T / 2 + .0070), -.056, z), root, steel, 20, axis="x")
        cyl(f"bracket_{n}_socket_{w}", .0028, .0004, (s * (T / 2 + .0040) + (.0030 if s > 0 else -.0034), -.056, z), root, dark, 6, axis="x")
finish(a, {
    "02_closeup_bracket": dict(direction=(-1, -.8, .35), box=((-.05, -.12, H - .26), (.05, 0, H - .10)), lens=75),
    "03_side": dict(direction=(-1, -.15, .1), box=((-.02, -.63, 0), (.02, 0, H)), lens=75),
}, hero=(-1, -.8, .3))
