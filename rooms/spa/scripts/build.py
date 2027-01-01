"""Hotel spa: the sauna, the warm loungers and the desk, with the massage room for two beside it. Put together only from the items in this repo.
Run from the repo root: python3 rooms/spa/scripts/build.py rooms/spa"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from layouts import *

a = args()
R = Room("spa", -7.32, 2.4, -2.71, 2.71, light=True)
with R.at("spa", 0, 0, 0, -2.4, 2.4, -2.71, 2.71): spa(R); R.door("back", "room-door", 1.23); R.patch("floor-lobby", (2.4, 2.4), .76, 1.70, 2.71 + UNDER, 2.83, "floor_entrance")
with R.at("massage", -4.92, 0, 0, -2.4, 2.4, -2.71, 2.71): massage(R)
see_through(R)
finish_room(a, R, {
    "01_overview": dict(eye=(-9.0, -11.0, 9.4), look=(-2.4, .1, .4), lens=36, hide=("ceiling", "wall_front", "wall_left")),
    "02_from_the_door": dict(eye=(1.9, 2.3, 1.6), look=(-.9, -1.9, .9), lens=17),
    "03_sauna": dict(eye=(1.3, -.5, 1.5), look=(-1.5, -1.6, 1.0), lens=24),
    "04_massage": dict(eye=(-2.8, 2.2, 1.6), look=(-5.6, -1.2, .75), lens=18),
    "05_top_down": dict(eye=(-2.46, 0, 15), look=(-2.46, .01, 0), lens=42, hide=("ceiling",)),
}, lamps=[dict(loc=(x, y, 2.58), size=(3.0, 1.6), power=65) for x in (0, -4.92) for y in (-1.3, 1.4)], exposure=.1, sky=1.0)
