"""Hotel twin room with its bathroom, put together only from the items in this repo. The bedroom is 4.8 x 4.8 m inside and the
bathroom 2.4 x 2.4 m. They share one 12 cm wall, painted on one side and tiled on the other.
Run from the repo root: python3 rooms/twin-room/scripts/build.py rooms/twin-room"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from assemble import *
from guestroom import small_things
from looks import LOOKS

a = args()
OPEN = 80                                                          # the bathroom door stands open
R = Room("twin-room", -2.4, 2.4, -2.4, 2.4)
P, W, D, N = ("wall-plain", 1.2), ("wall-window", 2.4), ("wall-door", 1.2), ("wall-door-narrow", 1.2)
PAINT = .030                                                       # share of the painted side in the wall between bedroom and bathroom
R.wall("back", [P, P, P, P], skirting=(0, 3))
R.wall("left", [P, W, P], skirting=(0, 1, 2), cornice=(0, 2))      # the curtain rail takes the place of the cornice in the middle
R.wall("right", [P, P, P, N], skirting=(0, 1, 2), thick={1: .109, 2: PAINT, 3: PAINT})
R.wall("front", [P, P, P, D], skirting=(0, 1, 2))
for side, lo, hi in (("right", 1.2, 1.346), ("right", 2.254, 2.4), ("front", 1.2, 1.271), ("front", 2.329, 2.4)): R.strip(side, "skirting", lo, hi)   # beside the doors
R.tiles("floor-room", 0, (2.4, 2.4), "floor")
R.tiles("ceiling-room", R.h, (2.4, 2.4), "ceiling")
R.look = LOOKS["terracotta"]
R.on("left", "window", 0, .6205, out=-.066)
R.on("left", "curtains", 0)
R.door("front", "room-door", 1.8, inside=True)
R.door("right", "bathroom-door", 1.8, pose={"door_leaf": (0, 0, OPEN)})

HB = .015                                                          # headboards stand clear of the skirting
BED = R.y1 - HB - 1.033
for x in (-1.10, .60):
    R.on("back", "headboard-twin", x, out=HB); R.put("single-bed", x, BED); R.on("back", "reading-lamp", x, 1.32)
R.put("bedside-table", -.25, R.y1 - HB - .075 - .24)
R.put("telephone", -.25, R.y1 - HB - .29, .5205)
R.art("back", "art-arches", -.25, 1.90)
R.put("rug", .02, -.50)
R.put("wardrobe", R.x1 - .32, .10, 0, -90)
R.put("desk", -.45, R.y0 + .27, 0, 180); R.put("dining-chair", -.75, R.y0 + .72)
R.on("front", "tv", -.45, 1.10); small_things(R, "bedroom")
R.on("front", "split-ac", -1.6, 2.18)
R.put("coat-stand", .84, R.y0 + .28)
R.put("tub-armchair", -1.68, -.22, 0, 40)
R.put("tub-armchair", -1.68, -1.66, 0, 140)
R.put("round-table", -1.80, -.94)

# small things for the guest
R.put("kettle-tray", -.12, R.y0 + .27, .7505, 180)
R.put("minibar", .42, R.y0 + .235, 0, 180, pose={"door": (0, 0, -88)})   # closed; the viewer opens it
R.put("slippers", -.25, 1.12)                                      # between the beds
def shelf(key, i, out=0): R.put(key, R.x1 - .32 - out, .10 - .664, .092 + .356 * i + (.0115 if i else 0), -90)     # in the open shelves of the wardrobe
shelf("towel-stack", 1); shelf("room-safe", 2); shelf("toiletries", 3, .12)

R.look = None

# ---------------------------------------------------------------- bathroom, behind the back half of the right wall
BX = R.x1 + .12
R.zone(BX, BX + 2.4, 0, 2.4)
T, TD = ("wall-tiled", 1.2), ("wall-tiled-door", 1.2)
R.wall("left", [T, TD], cornice=False, thick={0: .12 - PAINT, 1: .12 - PAINT})
for side in ("back", "right", "front"): R.wall(side, [T, T], cornice=False)
R.tiles("floor-room", 0, (2.4, 2.4), "floor")
R.tiles("ceiling-room", R.h, (2.4, 2.4), "ceiling")
U = UNDER
R.patch("floor-room", (2.4, 2.4), 2.4 + U, BX - U, 1.4, 2.2, "floor_doorway")            # floor under the two doors
R.patch("floor-room", (2.4, 2.4), 1.33, 2.27, -2.52, -2.4 - U, "floor_entrance")
SX, SY = R.x1 - .4, R.y1 - .6                                      # shower in the far corner
R.put("shower-tray", SX, SY, 0, -90)
R.put("shower-screen", SX - .3735, SY, .075, -90)
R.put("shower-panel", R.x1 - .3775, SY - .589, .075, 180)
R.on("back", "shower-set", SX)
R.put("toilet", R.x1, R.y0 + .58, 0, -90)
R.put("basin", BX + .85, R.y0, 0, 180)
R.on("front", "mirror-shelf", BX + .85, 1.22)
R.on("front", "towel-ring", BX + .30, 1.30)
R.on("front", "hairdryer", BX + 1.40, 1.42); small_things(R, "bathroom")
for k in ("wall-hook", "bathrobe"): R.on("left", k, .60, 1.78)

CUT = ("ceiling", "wall_front", "wall_right")
finish_room(a, R, {
    "01_overview": dict(eye=(8.6, -8.4, 8.4), look=(1.35, .1, .5), lens=36, hide=CUT),
    "02_from_the_door": dict(eye=(1.30, -1.80, 1.60), look=(-.75, 1.6, .85), lens=19),
    "03_to_the_bathroom": dict(eye=(-1.0, .35, 1.55), look=(3.4, 1.65, 1.0), lens=22),
    "04_bed_wall": dict(eye=(0, -2.2, 1.45), look=(0, 2.4, 1.0), lens=22),
    "05_seating": dict(eye=(1.2, -1.2, 1.45), look=(-2.1, 0, .85), lens=24),
    "06_top_down": dict(eye=(1.25, -.01, 11.5), look=(1.25, 0, 0), lens=40, hide=("ceiling",)),
    "07_basin": dict(eye=(BX + 1.0, 1.95, 1.55), look=(BX + 1.1, 0, 1.0), lens=18),
    "08_shower": dict(eye=(BX + .25, .35, 1.55), look=(BX + 1.9, 2.1, .95), lens=18),
    "10_shelves": dict(eye=(.75, -.75, 1.45), look=(2.3, -.56, .95), lens=26),
    "09_desk_wall": dict(eye=(1.35, 1.3, 1.6), look=(-.5, -2.4, 1.2), lens=19),
}, lamps=[dict(loc=(0, 0, 2.62), size=(3.6, 3.6), power=95), dict(loc=(BX + 1.2, 1.2, 2.62), size=(1.8, 1.8), power=30)], exposure=.2, sky=1.2)
