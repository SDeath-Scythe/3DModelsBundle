"""Hotel prayer room, 3.1 x 7.3 m inside, with a place to wash. Put together only from the items in this repo.
Run from the repo root: python3 rooms/prayer-room/scripts/build.py rooms/prayer-room"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from layouts import *

a = args(); CX, CY = (PANTRY_WALL + .06 + UNITS["U4"][1]) / 2, (Y_IN + Y_OUT) / 2          # where its middle is on the floor of the hotel
R = Room("prayer-room", -1.53, 1.53, -3.66, 3.66)
with R.at("prayer_room", -CX, -CY, 0, CX - 1.53, CX + 1.53, Y_IN, Y_OUT):
    prayer_room(R); R.door("front", "room-door", PRAYER_DOOR, inside=True); R.patch("floor-lobby", (2.4, 2.4), PRAYER_DOOR - .47, PRAYER_DOOR + .47, Y_IN - T, Y_IN - UNDER, "floor_entrance")
CUT = ("ceiling", "wall_front", "wall_right")
finish_room(a, R, {
    "01_overview": dict(eye=(7.4, -8.2, 8.2), look=(0, -.1, .3), lens=38, hide=CUT),
    "02_from_the_door": dict(eye=(.95, -3.35, 1.6), look=(-.25, 2.2, 1.0), lens=17),
    "03_washing_place": dict(eye=(1.25, -1.75, 1.5), look=(-1.5, -2.5, .6), lens=20),
    "04_niche": dict(eye=(.1, -.6, 1.25), look=(0, 3.6, 1.15), lens=22),
    "05_back_to_the_door": dict(eye=(-1.0, 2.9, 1.6), look=(.8, -2.4, .7), lens=18),
}, lamps=[dict(loc=(0, y, 2.62), size=(2.0, 1.6), power=42) for y in (-2.4, 0, 2.4)], exposure=.1, sky=1.0)
