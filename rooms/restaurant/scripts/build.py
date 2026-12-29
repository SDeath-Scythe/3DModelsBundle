"""Hotel breakfast restaurant, 7.2 x 7.2 m inside, put together only from the items in this repo.
Run from the repo root: python3 rooms/restaurant/scripts/build.py rooms/restaurant"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from assemble import *

a = args()
R = Room("restaurant", -3.6, 3.6, -3.6, 3.6)
P, O, W, D = ("wall-plain", 1.2), ("wall-wood", 1.2), ("wall-window", 2.4), ("wall-door", 1.2)
R.wall("back", [P] * 6, skirting=range(6))
R.wall("left", [W, W, W], cornice=False, skirting=range(3))
R.wall("right", [O] * 6, cornice=False)
R.wall("front", [P, P, P, P, P, D], skirting=range(5))
R.tiles("floor-lobby", 0, (2.4, 2.4), "floor")
R.tiles("ceiling-tray", R.h, (3.6, 3.6), "ceiling")
R.put("air-diffuser", 0, 0, R.h, 0, "ceiling")
for y in (-2.4, 0, 2.4): R.on("left", "window", y, .6205, out=-.066); R.on("left", "curtains", y)
R.door("front", "room-door", 3.0, inside=True)
for lo, hi in ((2.4, 2.471), (3.529, 3.6)): R.strip("front", "skirting", lo, hi)       # beside the door
R.patch("floor-lobby", (2.4, 2.4), 2.53, 3.47, -3.72, -3.6 - UNDER, "floor_entrance")   # floor under it
# buffet along the back wall, with room to walk behind it
for x in (-1.4075, 1.0075): R.put("buffet-counter", x, 2.45)
R.on("back", "canvas-art", -.20, 1.62)
R.put("planter", -3.0, 3.19); R.put("planter", 3.22, 3.20)
for x in (-2.15, -.02, 2.11):
    for y in (-2.25, .15):
        R.put("dining-table", x, y)
        for dx, dy, t in ((0, -.52, 180), (0, .52, 0), (-.52, 0, 90), (.52, 0, -90)): R.put("dining-chair", x + dx, y + dy, 0, t)
        for k, t in ((-1, 0), (1, 180)):                       # laid for two, facing each other
            R.put("plate-setting", x + k * .035, y + k * .228, .7503, t)
            R.put("water-goblet", x - k * .305, y + k * .115, .7503, t); R.put("cup-and-saucer", x - k * .300, y + k * .275, .7503, t - 35)
        R.put("cruet-set", x - .085, y, .7503, 0); R.put("bud-vase", x + .075, y, .7503, 40 * x)
# coffee and juice on the right wall
R.put("drinks-station", 3.6 - .305, 1.45, 0, -90)
R.put("coffee-machine", 3.6 - .32, 1.86, .9003, -90); R.put("juice-dispenser", 3.6 - .30, 1.20, .9003, -90)
CUT = ("ceiling", "wall_front", "wall_left")
finish_room(a, R, {
    "01_overview": dict(eye=(-8.8, -10.4, 8.8), look=(0, .1, .7), lens=38, hide=CUT),
    "02_from_the_door": dict(eye=(3.0, -3.2, 1.60), look=(-1.2, 1.8, .85), lens=20),
    "03_buffet": dict(eye=(-.2, .35, 1.60), look=(-.2, 3.4, 1.0), lens=20),
    "04_tables": dict(eye=(-2.9, 1.1, 1.50), look=(1.2, -2.2, .65), lens=22),
    "05_table_close": dict(eye=(-1.05, -1.35, 1.45), look=(-.02, .15, .78), lens=30),
    "06_drinks": dict(eye=(1.0, .75, 1.50), look=(3.4, 1.5, .95), lens=30),
    "07_top_down": dict(eye=(0, -.01, 14), look=(0, 0, 0), lens=50, hide=("ceiling",)),
}, lamps=[dict(loc=(x, y, 2.62), size=(2.4, 2.4), power=60) for x in (-1.8, 1.8) for y in (-1.8, 1.8)], exposure=.1, sky=1.3)
