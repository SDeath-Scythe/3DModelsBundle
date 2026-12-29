"""Hotel laundry room, 4.8 x 4.8 m inside, put together only from the items in this repo.
Run from the repo root: python3 rooms/laundry-room/scripts/build.py rooms/laundry-room"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from assemble import *

a = args()
R = Room("laundry-room", -2.4, 2.4, -2.4, 2.4)
P, T, D = ("wall-plain", 1.2), ("wall-tiled", 1.2), ("wall-door", 1.2)
R.wall("back", [T] * 4, skirting=(), cornice=False)
R.wall("left", [P] * 4, skirting=range(4), cornice=False)
R.wall("right", [P] * 4, skirting=range(4), cornice=False)
R.wall("front", [P, P, P, D], skirting=range(3), cornice=False)
R.tiles("floor-room", 0, (2.4, 2.4), "floor")
R.tiles("ceiling-grid-led", R.h, (2.4, 2.4), "ceiling")
R.door("front", "room-door", 1.8, inside=True)
for lo, hi in ((1.2, 1.271), (2.329, 2.4)): R.strip("front", "skirting", lo, hi)       # beside the door
R.patch("floor-room", (2.4, 2.4), 1.33, 2.27, -2.52, -2.4 - UNDER, "floor_entrance")   # floor under it
# three washing machines and three dryers
for i in range(3): R.put("washing-machine", -1.40 + .62 * i, 2.4 - .345); R.put("tumble-dryer", .46 + .62 * i, 2.4 - .345)
R.put("laundry-shelf", -2.13, 1.05, 0, 90); s2 = R.put("laundry-shelf", -2.13, -.17, 0, 90)
for c in s2.children_recursive:                                                        # the second shelf holds the same things in other places
    n = c.name.split("/")[-1]
    if c.parent != s2: continue
    if n.startswith("sheets_"): c.location.z += .440
    elif n.startswith(("towels_", "jug_")): c.location.z -= .440
    elif n.startswith("basket_1"): c.location.x += .570
    elif n.startswith("basket_2"): c.location.x -= .570
for y in (-.14, .6602): R.put("dining-table", 1.98, y)   # the folding table
R.put("towel-stack", 1.98, .75, .7503, -90); R.put("towel-stack", 1.98, .25, .7503, -90)
R.put("ironing-board", -.20, -1.55, 0, 4)
R.put("laundry-cart", .10, .40, 0, 8); R.put("laundry-cart", 2.02, -1.01, 0, 90)
R.put("housekeeping-cart", -2.09, -1.42, 0, 90)
R.on("front", "wall-clock", -.6, 1.80); R.on("front", "fire-extinguisher", .85, .60)
CUT = ("ceiling", "wall_front", "wall_left")
finish_room(a, R, {
    "01_overview": dict(eye=(-6.6, -8.4, 7.0), look=(0, .05, .5), lens=40, hide=CUT),
    "02_from_the_door": dict(eye=(1.75, -2.1, 1.65), look=(-.6, 1.4, .80), lens=18),
    "03_machines": dict(eye=(-1.0, -.7, 1.60), look=(.5, 2.1, .60), lens=20),
    "04_shelves": dict(eye=(.3, -.5, 1.60), look=(-2.2, .8, .90), lens=20),
    "05_top_down": dict(eye=(0, -.01, 10.5), look=(0, 0, 0), lens=42, hide=("ceiling",)),
}, lamps=[dict(loc=(x, y, 2.60), size=(1.8, 1.8), power=30) for x in (-1.2, 1.2) for y in (-1.2, 1.2)], exposure=-.35, sky=1.0)
