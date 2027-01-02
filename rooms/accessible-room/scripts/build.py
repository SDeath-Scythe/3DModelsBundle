"""Hotel double room for a guest in a wheelchair, 7.3 x 4.8 m inside, with a wide bathroom. Put together only from the items in this repo.
Run from the repo root: python3 rooms/accessible-room/scripts/build.py rooms/accessible-room"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from layouts import *

a = args()
R = Room("accessible-room", -3.66, 3.66, -2.4, 2.4)
with R.at("room", 0, 0, 0, -3.66, 3.66, -2.4, 2.4):
    bedroom_access(R, False, False); R.door("right", "room-door", -1.2, inside=True); R.patch("floor-lobby", (2.4, 2.4), 3.66 + UNDER, 3.78, -1.67, -.73, "floor_entrance")
CUT = ("ceiling", "wall_front", "wall_left")
finish_room(a, R, {
    "01_overview": dict(eye=(-7.4, -8.6, 8.6), look=(.1, .1, .4), lens=38, hide=CUT),
    "02_from_the_door": dict(eye=(3.4, -1.15, 1.35), look=(-2.2, .2, .9), lens=17),
    "03_beside_the_bed": dict(eye=(-3.2, -2.0, 1.6), look=(.3, 1.5, .7), lens=18),
    "04_bathroom": dict(eye=(3.3, .2, 1.6), look=(.9, 2.1, .7), lens=17),
    "05_shower": dict(eye=(.4, .35, 1.6), look=(3.1, 2.0, .9), lens=18),
    "06_plan": dict(eye=(0, -.01, 9.5), look=(0, 0, 0), lens=40, hide=("ceiling",)),
}, lamps=[dict(loc=(-1.9, 0, 2.62), size=(2.8, 3.6), power=90), dict(loc=(1.9, -1.2, 2.62), size=(2.2, 1.4), power=40), dict(loc=(1.9, 1.2, 2.62), size=(2.6, 1.6), power=45)], exposure=.1, sky=1.0)
