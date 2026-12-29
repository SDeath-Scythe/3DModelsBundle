"""Hotel billiard room, 7.2 x 7.2 m inside, put together only from the items in this repo.
Run from the repo root: python3 rooms/billiard-room/scripts/build.py rooms/billiard-room"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from assemble import *

a = args()
R = Room("billiard-room", -3.6, 3.6, -3.6, 3.6)
P, W, D = ("wall-plain", 1.2), ("wall-window", 2.4), ("wall-door", 1.2)
R.wall("back", [P] * 6, skirting=range(6), cornice=False)
R.wall("left", [P] * 6, skirting=range(6), cornice=False)
R.wall("right", [P, W, P, P, P], skirting=range(6), cornice=False)
R.wall("front", [P, P, P, P, P, D], skirting=range(5), cornice=False)
R.tiles("floor-lobby", 0, (2.4, 2.4), "floor")
R.tiles("ceiling-grid", R.h, (2.4, 2.4), "ceiling")
R.on("right", "window", -1.2, .6205, out=-.066); R.on("right", "curtains", -1.2)
R.door("front", "room-door", 3.0, inside=True)
for lo, hi in ((2.4, 2.471), (3.529, 3.6)): R.strip("front", "skirting", lo, hi)       # beside the door
R.patch("floor-lobby", (2.4, 2.4), 2.53, 3.47, -3.72, -3.6 - UNDER, "floor_entrance")   # floor under it
for x, y in ((.3, -2.1), (-2.1, 2.7)): R.put("cassette-ac", x, y, R.h, group="ceiling")
# the game
R.put("pool-table", -.30, -.95)
R.put("billiard-lamp", -.30, -.95, R.h, group="ceiling")
R.on("left", "cue-rack", -.95, .42)
# the sitting corner
SX = -1.2
R.put("rug", SX, 2.05)
R.put("leather-sofa", SX, 3.10)
R.put("leather-armchair", SX - 1.62, 1.95, 0, 78)
R.put("leather-armchair", SX + 1.62, 1.95, 0, -78)
R.put("coffee-table", SX, 1.95, .013)
R.on("back", "canvas-art", SX, 1.45)
R.put("planter", 3.1, 3.1)
for y in (1.0, 1.75): R.put("bar-stool", 3.15, y, 0, -90)
R.on("front", "wall-clock", -1.2, 1.80)
CUT = ("ceiling", "wall_front", "wall_left")
finish_room(a, R, {
    "01_overview": dict(eye=(-8.6, -10.6, 8.8), look=(0, .1, .5), lens=38, hide=CUT),
    "02_from_the_door": dict(eye=(2.9, -3.2, 1.65), look=(-1.4, .9, .75), lens=19),
    "03_pool_table": dict(eye=(-2.9, -3.0, 1.75), look=(.2, -.5, .95), lens=21),
    "04_sitting_corner": dict(eye=(1.6, -.3, 1.55), look=(-1.7, 2.9, .75), lens=22),
    "05_top_down": dict(eye=(0, -.01, 13.5), look=(0, 0, 0), lens=42, hide=("ceiling",)),
}, lamps=[dict(loc=(x, y, 2.60), size=(2.6, 2.6), power=80) for x in (-1.8, 1.8) for y in (-1.8, 1.8)], exposure=.1, sky=1.2)
