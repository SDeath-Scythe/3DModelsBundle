"""Low rectangular coffee table in dark wood with a lower shelf."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, D, H = 1.10, .60, .42
LEG = .055

a = args()
root = start("coffee-table")
wood = mat("wood_dark", "#5b4336", .35, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.10, coat=.15)
black = mat("plastic_black", "#1d1b1a", .6)
box("top", (W, D, .035), (0, 0, H - .0175), root, wood, bevel=.003, seg=3, grain="x")
X, Y = W / 2 - .012 - LEG / 2, D / 2 - .012 - LEG / 2
for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
    box(f"leg_{i+1}", (LEG, LEG, H - .0353 - .004), (sx * X, sy * Y, (H - .0353 + .004) / 2), root, wood, bevel=.002, seg=2, grain="z")
    cyl(f"glide_{i+1}", .016, .0038, (sx * X, sy * Y, 0), root, black, 20)
for sy, s in ((-1, "front"), (1, "back")): box(f"apron_{s}", (2 * X - LEG - .0006, .022, .060), (0, sy * (Y + .008), H - .0655), root, wood, bevel=.0015, grain="x")
for sx, s in ((-1, "left"), (1, "right")): box(f"apron_{s}", (.022, 2 * Y - LEG - .0006, .060), (sx * (X + .008), 0, H - .0655), root, wood, bevel=.0015, grain="y")
box("shelf", (2 * X + .0214, 2 * Y - LEG - .001, .022), (0, 0, .130), root, wood, bevel=.002, grain="x")
for sx, s in ((-1, "left"), (1, "right")): box(f"shelf_rail_{s}", (.022, 2 * Y - LEG - .0006, .030), (sx * X, 0, .1037), root, wood, bevel=.0015, grain="y")

finish(a, {
    "02_closeup_corner": dict(direction=(-.7, -1, .5), box=((-.56, -.31, .2), (-.2, 0, .43)), lens=65),
    "03_shelf": dict(direction=(-.4, -1, .25), box=((-.55, -.3, 0), (.2, .3, .3)), lens=55),
}, hero=(-.5, -1, .42))
