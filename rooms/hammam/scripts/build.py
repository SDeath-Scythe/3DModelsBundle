"""Hotel hammam, 4.8 x 4.9 m inside, with the steam room behind its glass front. Put together only from the items in this repo.
Run from the repo root: python3 rooms/hammam/scripts/build.py rooms/hammam"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from layouts import *

a = args()
R = Room("hammam", -2.4, 2.4, -2.44, 5.0, light=True)
with R.at("hammam", 0, 0, 0, -2.4, 2.4, -2.44, 2.44): hammam(R)
with R.at("steam_room", 0, 3.72, 0, -2.4, 2.4, -1.16, 1.16): steam_room(R)
with R.at("hammam", 0, 0, 0, -2.4, 2.4, -2.44, 2.44): R.door("front", "room-door", 1.23); R.patch("floor-lobby", (2.4, 2.4), .76, 1.70, -2.56, -2.44 - UNDER, "floor_entrance")
CUT = ("ceiling", "wall_front", "wall_left")
finish_room(a, R, {
    "01_overview": dict(eye=(-7.2, -9.0, 8.4), look=(0, .9, .5), lens=38, hide=CUT),
    "02_from_the_door": dict(eye=(1.5, -2.2, 1.6), look=(-.5, 1.6, 1.0), lens=17),
    "03_basin": dict(eye=(.2, -.3, 1.45), look=(-2.3, -1.5, .75), lens=24),
    "04_dome": dict(eye=(-.9, -1.9, 1.0), look=(.1, .5, 3.0), lens=17),
    "05_steam_room": dict(eye=(2.1, 2.9, 1.5), look=(-1.2, 4.6, .7), lens=17),
}, lamps=[dict(loc=(0, 0, 2.66), size=(1.8, 1.8), power=95)] + [dict(loc=(x, y, 2.58), size=(1.2, .6), power=24) for x in (-1.4, 1.4) for y in (-1.9, 1.9)] + [dict(loc=(x, 3.72, 2.58), size=(1.6, 1.4), power=26) for x in (-1.2, 1.2)], exposure=.1, sky=1.0)
