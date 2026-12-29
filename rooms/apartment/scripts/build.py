"""Apartment lounge with an open kitchen, 4.8 x 4.8 m inside, put together only from the items in this repo.
Run from the repo root: python3 rooms/apartment/scripts/build.py rooms/apartment"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from assemble import *

a = args()
R = Room("apartment", -2.4, 2.4, -2.4, 2.4)
P, W, D, N = ("wall-plain", 1.2), ("wall-window", 2.4), ("wall-door", 1.2), ("wall-door-narrow", 1.2)
R.wall("back", [P] * 4, skirting=(0, 1))
R.wall("left", [P, W, P], skirting=range(3), cornice=False)
R.wall("right", [P, P, P, P], skirting=(0, 1, 2))
R.wall("front", [N, P, P, D], skirting=(1, 2))
R.tiles("floor-room", 0, (2.4, 2.4), "floor")
R.tiles("ceiling-room", R.h, (2.4, 2.4), "ceiling")
R.on("left", "window", 0, .6205, out=-.066); R.on("left", "curtains", 0)
R.door("front", "room-door", 1.8, inside=True)
R.door("front", "bathroom-door", -1.8)
for lo, hi in ((-2.4, -2.254), (-1.346, -1.2), (1.2, 1.271), (2.329, 2.4)): R.strip("front", "skirting", lo, hi)   # beside the doors
R.patch("floor-room", (2.4, 2.4), 1.33, 2.27, -2.52, -2.4 - UNDER, "floor_entrance")     # floor under the doors
R.patch("floor-room", (2.4, 2.4), -2.2, -1.4, -2.52, -2.4 - UNDER, "floor_doorway")
R.on("back", "kitchen-units", 1.2)
R.strip("right", "skirting", 1.2, 1.767)                       # up to the kitchen units
R.put("dining-table", 1.95, .15)
for dx, dy, t in ((0, .52, 0), (-.52, 0, 90), (0, -.52, 180)): R.put("dining-chair", 1.95 + dx, .15 + dy, 0, t)
# lounge, facing the screen on the back wall
R.put("rug", -1.15, .30, 0, 90)
R.put("sofa", -1.05, -1.02, 0, 180)
R.put("coffee-table", -1.15, .15, .014)
R.on("back", "tv", -1.05, 1.10)
R.put("planter", -2.03, 2.01)
R.put("tub-armchair", .10, .35, 0, -75)
R.on("right", "split-ac", -1.35, 2.18)
R.on("right", "canvas-art", .15, 1.45)
CUT = ("ceiling", "wall_front", "wall_left")
finish_room(a, R, {
    "01_overview": dict(eye=(-6.2, -7.4, 6.2), look=(0, .1, .75), lens=38, hide=CUT),
    "02_from_the_door": dict(eye=(1.9, -2.2, 1.60), look=(-.9, 1.6, .85), lens=19),
    "03_kitchen": dict(eye=(-.6, -.4, 1.55), look=(1.4, 2.3, 1.05), lens=21),
    "04_lounge": dict(eye=(.9, 1.7, 1.50), look=(-1.5, -1.0, .65), lens=20),
    "05_top_down": dict(eye=(0, -.01, 9.5), look=(0, 0, 0), lens=50, hide=("ceiling",)),
}, lamps=[dict(loc=(0, 0, 2.62), size=(3.6, 3.6), power=95)], exposure=.1, sky=1.2)
