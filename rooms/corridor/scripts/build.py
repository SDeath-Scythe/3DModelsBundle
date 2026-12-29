"""Hotel corridor, 1.8 m wide and 9.6 m long, put together only from the items in this repo. Its sections repeat, so it can be made longer.
Run from the repo root: python3 rooms/corridor/scripts/build.py rooms/corridor"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from assemble import *

a = args()
R = Room("corridor", -.9, .9, -4.8, 4.8)
P, D = ("wall-plain", 1.2), ("wall-door", 1.2)
R.wall("left", [P, D, P, P, P, D, P, P], skirting=(0, 2, 3, 4, 6, 7))
R.wall("right", [P, P, D, P, P, P, D, P], skirting=(0, 1, 3, 4, 5, 7))
R.wall("back", [("wall-end", 1.8)], cornice=False)
R.wall("front", [("wall-end", 1.8)], cornice=False)
R.tiles("floor-corridor", 0, (1.8, 2.4), "floor")
R.tiles("ceiling-corridor", R.h, (1.8, 2.4), "ceiling")
for y in (-3.0, 1.8): R.door("left", "room-door", y)
for y in (-1.8, 3.0): R.door("right", "room-door", y)
for side, y in (("left", -3.0), ("left", 1.8), ("right", -1.8), ("right", 3.0)):      # skirting up to the door frames, and floor under the doors
    R.strip(side, "skirting", y - .6, y - .529); R.strip(side, "skirting", y + .529, y + .6)
    x0, x1 = (R.x0 - .12, R.x0 - .012) if side == "left" else (R.x1 + .012, R.x1 + .12)
    R.patch("floor-room", (2.4, 2.4), x0, x1, y - .47, y + .47, f"floor_door_{side}_{'near' if y < 0 else 'far'}")
for y in (-3.6, -1.2, 1.2, 3.6): R.put("ceiling-light", 0, y, R.h + .072, 0, "ceiling")
R.on("left", "wall-art-panel", -.6, 1.05); R.on("right", "wall-art-panel", .6, 1.05); R.on("left", "wall-art-panel", 4.0, 1.05); R.on("right", "wall-art-panel", -3.9, 1.05)
R.put("floor-bin", R.x1 - .18, -.70)
R.put("floor-bin", R.x0 + .18, 3.0)

finish_room(a, R, {
    "01_overview": dict(eye=(-7.0, -9.5, 7.4), look=(0, -.3, .4), lens=40, hide=("ceiling", "wall_left", "wall_front")),
    "02_along": dict(eye=(.15, -4.55, 1.60), look=(-.05, 4.8, 1.25), lens=20),
    "03_door": dict(eye=(.75, -.60, 1.55), look=(-.9, 1.9, 1.10), lens=20),
    "04_back_along": dict(eye=(-.2, 4.5, 1.60), look=(.1, -4.8, 1.2), lens=20),
    "05_top_down": dict(eye=(-.01, 0, 15), look=(0, 0, 0), lens=44, hide=("ceiling",)),
}, lamps=[dict(loc=(0, y, 2.60), size=(.7, 1.6), power=26) for y in (-3.6, -1.2, 1.2, 3.6)], exposure=.15, sky=1.0)
