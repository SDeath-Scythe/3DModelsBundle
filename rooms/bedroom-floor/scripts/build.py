"""Bedroom floor of the hotel: five rooms and an apartment on one corridor, each with its own number and bathroom, with the lifts, the stairs and a lounge.
The linen room, the staff stairs and the service lift stand at the back.
Put together only from light copies of the items in this repo. Its plan is in _shared/hotel.py, so it lines up with the other floors and with the building.
Run from the repo root: node _shared/tools/light_items.mjs, then python3 rooms/bedroom-floor/scripts/build.py rooms/bedroom-floor"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from layouts import *

a = args()
R = Room("bedroom-floor", UNITS["U1"][0], UNITS["U4"][1], -Y_OUT, Y_OUT, light=True)

if __name__ == "__main__":
    bedroom_floor(R); see_through(R)
    lamp = lambda x, y, p, s=1.0: dict(loc=(x, y, 2.58), size=(s, s), power=p)
    lamps = [lamp(-11 + 22 * i / 7, 0, 24) for i in range(8)] + [lamp(x, 2.1, 26) for x in (-1.3, 1.3)] + [lamp(0, y, 60, 1.6) for y in (-3, -6.5)]
    for u, side in ((u, s) for u in ("U1", "U2", "U3", "U4") for s in (-1, 1)):
        if (u, side) == ("U1", 1): continue                       # the staff core
        c = sum(UNITS[u]) / 2; yo = lambda d: side * (Y_OUT - d)   # d = metres in from the window wall
        lamps += [lamp(c, yo(1.6), 55, 1.4), lamp(c, yo(3.8), 38, 1.2)]
        if (u, side) == ("U3", -1): lamps += [lamp(c, yo(6.1), 40, 1.2)]; continue
        # the bathroom is on the side of the beds: low x in front, high x at the back
        lamps += [lamp(c + side * 1.2, yo(6.1), 30, .8), lamp(c - side * 1.2, yo(6.1), 22, .8)]
    finish_room(a, R, {
        "01_overview": dict(eye=(-15, -21, 20), look=(-.2, -.8, 0), lens=34, hide=("ceiling",)),
        "02_corridor": dict(eye=(-12.2, -.35, 1.6), look=(4, .15, 1.2), lens=20),
        "03_guest_room": dict(eye=(-8.1, -4.3, 1.6), look=(-11.8, -7.4, .85), lens=17),
        "04_twin_room": dict(eye=(-3.1, -4.3, 1.6), look=(-7.2, -7.3, .85), lens=17),
        "05_room_hall": dict(eye=(-9.0, -7.6, 1.6), look=(-9.3, -1.0, 1.15), lens=17),
        "06_bathroom": dict(eye=(-10.3, -3.25, 1.6), look=(-12.3, -1.1, .85), lens=15),
        "07_apartment_living": dict(eye=(7.2, -1.4, 1.6), look=(3.6, -7.6, .85), lens=17),
        "08_apartment_bedroom": dict(eye=(12.0, -4.3, 1.6), look=(8.1, -7.2, .85), lens=17),
        "09_lounge": dict(eye=(2.3, 2.9, 1.6), look=(-.6, -6.5, .9), lens=19),
        "11_linen_room": dict(eye=(-9.6, 1.3, 1.6), look=(-8.5, 6.4, 1.0), lens=16),
        "12_accessible_bedroom": dict(eye=(3.2, 5.4, 1.6), look=(6.9, 7.0, .8), lens=16),
        "10_top_down": dict(eye=(0, 0, 36), look=(0, .01, 0), lens=42, hide=("ceiling",)),
    }, lamps=lamps + [dict(loc=(1.8, 4.6, 2.90), size=(.8, 1.2), power=30), dict(loc=(1.8, 7.09, 2.90), size=(1.0, 1.4), power=45)]
        + [dict(loc=(x, 4.2, 2.20), size=(.8, .8), power=9) for x in LIFTS]
        + [dict(loc=(-11.29, 2.6, 2.90), size=(1.6, 1.8), power=70), dict(loc=(-8.83, 7.3, 2.20), size=(.8, .8), power=9)]
        + [dict(loc=(-8.83, y, 2.58), size=(1.2, 1.4), power=28) for y in (2.4, 5.0)], exposure=.05, sky=1.0)
