"""Hotel reception and lobby lounge, 7.2 x 7.2 m inside, put together only from the items in this repo.
Run from the repo root: python3 rooms/reception/scripts/build.py rooms/reception"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from layouts import *

a = args()
R = Room("reception", -3.6, 3.6, -3.6, 3.6)
P, O, M, W, D = ("wall-plain", 1.2), ("wall-wood", 1.2), ("wall-marble", 2.4), ("wall-window", 2.4), ("wall-door", 1.2)
R.wall("back", [O, O, M, O, O], cornice=False)
R.wall("left", [W, W, W], cornice=False, skirting=(0, 1, 2))
R.wall("right", [D, O, O, O, O, O], cornice=False)
R.wall("front", [W, ("entrance-glass", 2.4), W], cornice=False, skirting=(0, 2))
R.tiles("floor-lobby", 0, (2.4, 2.4), "floor")
R.tiles("ceiling-tray", R.h, (3.6, 3.6), "ceiling")
R.put("air-diffuser", 0, 0, R.h, 0, "ceiling")
for y in (-2.4, 0, 2.4): R.on("left", "window", y, .6205, out=-.066); R.on("left", "curtains", y)
for x in (-2.4, 2.4): R.on("front", "window", x, .6205, out=-.066)
R.door("right", "room-door", -3.0)
R.strip("right", "skirting", -3.6, -3.529); R.strip("right", "skirting", -2.471, -2.4)
R.patch("floor-lobby", (2.4, 2.4), 3.612, 3.72, -3.47, -2.53, "floor_door")             # floor under the room door
R.patch("floor-lobby", (2.4, 2.4), -1.2, 1.2, -4.80, -3.70, "floor_outside")            # floor where the entrance doors open

R.put("reception-desk", 0, 1.75); reception_things(R, 0, 1.75); R.on("back", "reception-sign", 0, 2.24)
for i, x in enumerate((-.60, 0, .60)): R.on("back", "wall-clock", x, 1.95, pose={"hand_hour": (0, 90 * i, 0)})
for x in (-2.0, 2.0): R.put("planter", x, 2.95)
R.put("tea-trolley", 2.95, 3.20)
# lounge by the windows
for y in (-1.85, .25):
    R.put("lounge-chair", -2.90, y, 0, 90); R.put("lounge-chair", -1.05, y, 0, -90); R.put("side-table", -1.975, y)
R.put("planter", -2.90, -.80); R.put("planter", -2.90, -3.05)
# bar on the right
R.put("bar-counter", 2.45, -.30, 0, -90)
for y in (-1.05, -.30, .45): R.put("bar-stool", 1.70, y, 0, 90)
R.put("luggage-cart", 1.75, -2.95, 0, 0)

CUT = ("ceiling", "wall_front", "wall_left")
finish_room(a, R, {
    "01_overview": dict(eye=(-8.8, -10.4, 8.8), look=(0, .1, .7), lens=38, hide=CUT),
    "02_from_the_entrance": dict(eye=(.55, -3.35, 1.60), look=(-.15, 2.2, 1.30), lens=20),
    "03_lounge": dict(eye=(.9, .75, 1.55), look=(-3.0, -1.0, .75), lens=20),
    "04_desk": dict(eye=(-1.5, -.55, 1.55), look=(.35, 2.6, 1.15), lens=24),
    "05_bar": dict(eye=(-.6, 1.15, 1.55), look=(2.7, -.75, .95), lens=22),
    "07_behind_the_desk": dict(eye=(.75, 2.95, 1.62), look=(-.35, 1.75, .86), lens=22),
    "06_top_down": dict(eye=(0, -.01, 14), look=(0, 0, 0), lens=32, hide=("ceiling",)),
}, lamps=[dict(loc=(x, y, 2.62), size=(2.4, 2.4), power=70) for x in (-1.8, 1.8) for y in (-1.8, 1.8)], exposure=.1, sky=1.3)
