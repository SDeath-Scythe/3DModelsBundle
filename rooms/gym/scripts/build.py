"""Hotel gym, 7.2 x 4.8 m inside, put together only from the items in this repo.
Run from the repo root: python3 rooms/gym/scripts/build.py rooms/gym"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from assemble import *

a = args()
R = Room("gym", -3.6, 3.6, -2.4, 2.4)
P, W, D, M = ("wall-plain", 1.2), ("wall-window", 2.4), ("wall-door", 1.2), ("mirror-wall", 1.2)
R.wall("back", [M] * 6)
R.leave_out("socket", keep=(1, 4))          # one socket by the dumbbells, one behind the treadmills
R.wall("left", [P] * 4, skirting=range(4))
R.wall("right", [P, W, P], skirting=range(4), cornice=False)
R.wall("front", [P, D, P, P, P, P], skirting=(0, 2, 3, 4, 5))
R.tiles("floor-wood", 0, (2.4, 2.4), "floor")
R.tiles("ceiling-room", R.h, (2.4, 2.4), "ceiling")
R.on("right", "window", 0, .6205, out=-.066); R.on("right", "curtains", 0)
R.door("front", "room-door", -1.8, inside=True)
for lo, hi in ((-2.4, -2.329), (-1.271, -1.2)): R.strip("front", "skirting", lo, hi)   # beside the door
R.patch("floor-wood", (2.4, 2.4), -2.27, -1.33, -2.52, -2.4 - UNDER, "floor_entrance")   # floor under it
R.on("front", "split-ac", 1.2, 2.18)
R.on("front", "wall-clock", 2.7, 1.75)
R.on("left", "canvas-art", -.3, 1.45)
for x in (2.55, 1.35): R.put("treadmill", x, 1.12)
R.put("cross-trainer", .25, 1.12)
R.put("exercise-bike", -.80, 1.40, 0, 180)
R.put("weight-bench", -2.05, .55, 0, 180)
R.put("dumbbell-rack", -3.20, 1.95)
R.put("exercise-ball", -3.15, .95)
R.put("planter", 3.2, -1.95)
CUT = ("ceiling", "wall_front", "wall_left")
finish_room(a, R, {
    "01_overview": dict(eye=(-7.6, -9.0, 7.6), look=(0, .1, .6), lens=38, hide=CUT),
    "02_from_the_door": dict(eye=(-1.9, -2.1, 1.65), look=(1.1, 1.6, .85), lens=19),
    "03_dumbbells": dict(eye=(.7, -1.6, 1.55), look=(-2.6, 1.3, .65), lens=22),
    "04_treadmills": dict(eye=(-.4, -1.5, 1.65), look=(2.2, 1.4, .80), lens=22),
    "05_top_down": dict(eye=(0, -.01, 11), look=(0, 0, 0), lens=42, hide=("ceiling",)),
}, lamps=[dict(loc=(x, 0, 2.62), size=(2.8, 3.6), power=85) for x in (-1.8, 1.8)], exposure=.1, sky=1.2)
