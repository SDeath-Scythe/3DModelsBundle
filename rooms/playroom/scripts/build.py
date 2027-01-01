"""Hotel playroom for children, 4.8 x 5.42 m inside, put together only from the items in this repo.
Run from the repo root: python3 rooms/playroom/scripts/build.py rooms/playroom"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from layouts import *

a = args()
R = Room("playroom", -2.4, 2.4, -2.71, 2.71, light=True)
with R.at("playroom", 0, 0, 0, -2.4, 2.4, -2.71, 2.71): playroom(R); R.door("back", "room-door", -1.20); R.patch("floor-lobby", (2.4, 2.4), -1.67, -.73, 2.71 + UNDER, 2.83, "floor_entrance")
see_through(R)
finish_room(a, R, {
    "01_overview": dict(eye=(-6.4, -8.6, 7.6), look=(0, .1, .4), lens=36, hide=("ceiling", "wall_front", "wall_left")),
    "02_from_the_door": dict(eye=(-1.6, 2.2, 1.55), look=(.7, -1.6, .5), lens=17),
    "03_house": dict(eye=(-.4, -.6, 1.25), look=(1.6, 2.0, .55), lens=24),
    "04_table": dict(eye=(.5, .2, 1.35), look=(-1.7, -1.4, .45), lens=24),
    "05_ball_pit": dict(eye=(.2, .3, 1.5), look=(1.5, -1.7, .2), lens=24),
    "06_top_down": dict(eye=(0, -.01, 12), look=(0, 0, 0), lens=42, hide=("ceiling",)),
}, lamps=[dict(loc=(x, y, 2.58), size=(1.8, 1.6), power=52) for x in (-1.2, 1.2) for y in (-1.3, 1.3)], exposure=.1, sky=1.1)
