"""Roof floor of the hotel: the spa with its sauna, the massage room and the hammam with its steam room on one side, the children's playroom on the other,
and a lounge in front of the lifts that opens to the roof terrace. Changing rooms, the staff stairs and the service lift stand at the back.
Put together only from light copies of the items in this repo. Its plan is in _shared/hotel.py, so it lines up with the other floors and with the building.
Run from the repo root: node _shared/tools/light_items.mjs, then python3 rooms/roof-floor/scripts/build.py rooms/roof-floor"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from layouts import *

a = args()
R = Room("roof-floor", UNITS["U1"][0], UNITS["U4"][1], -Y_OUT, Y_OUT, light=True)

if __name__ == "__main__":
    roof_floor(R); see_through(R)
    grid = lambda x0, x1, y0, y1, nx, ny, p: [dict(loc=(x0 + (x1 - x0) * (i + .5) / nx, y0 + (y1 - y0) * (j + .5) / ny, 2.58), size=((x1 - x0) / nx * .6, (y1 - y0) / ny * .6), power=p) for i in range(nx) for j in range(ny)]
    finish_room(a, R, {
        "01_overview": dict(eye=(-15, -20, 20), look=(-1.6, -.2, 0), lens=36, hide=("ceiling",)),
        "02_spa": dict(eye=(-3.1, -1.35, 1.6), look=(-5.9, -5.4, .9), lens=17),
        "03_hammam": dict(eye=(-4.3, 1.3, 1.6), look=(-5.5, 5.4, 1.0), lens=17),
        "04_massage": dict(eye=(-8.0, -1.4, 1.6), look=(-10.8, -5.0, .75), lens=18),
        "05_steam_room": dict(eye=(-3.1, 6.3, 1.5), look=(-6.3, 7.9, .7), lens=16),
        "06_roof_lounge": dict(eye=(1.6, 1.6, 1.6), look=(-.4, -6.5, 1.1), lens=19),
        "07_corridor": dict(eye=(-12.2, -.35, 1.6), look=(4, .15, 1.2), lens=20),
        "08_playroom": dict(eye=(3.2, -1.4, 1.6), look=(6.4, -5.6, .7), lens=17),
        "09_changing": dict(eye=(3.0, 2.3, 1.6), look=(7.2, 1.6, 1.0), lens=16),
        "10_stairs": dict(eye=(2.35, 6.9, 1.7), look=(-1.6, 7.3, -.2), lens=16),
        "11_top_down": dict(eye=(-1.5, 0, 36), look=(-1.5, .01, 0), lens=46, hide=("ceiling",)),
    }, lamps=grid(-12.54, 7.62, -.9, .9, 6, 1, 26) + grid(-2.7, 2.7, 1.0, 3.3, 2, 1, 26) + grid(-2.7, 2.7, -6.4, -1, 1, 2, 50)
        + grid(-12.54, -7.74, -6.44, -1.02, 1, 2, 60) + grid(-7.62, -2.82, -6.44, -1.02, 1, 2, 60) + grid(2.82, 7.62, -6.44, -1.02, 1, 2, 70)
        + [dict(loc=(-5.22, 3.46, 2.66), size=(1.8, 1.8), power=80)] + grid(-7.62, -2.82, 1.1, 2.2, 2, 1, 22) + grid(-7.62, -2.82, 4.8, 5.8, 2, 1, 22) + grid(-7.62, -2.82, 6.02, 8.34, 2, 1, 26)
        + grid(2.82, 7.62, 1.02, 2.62, 1, 1, 45) + grid(2.82, 5.16, 2.74, 7.52, 1, 1, 45) + grid(5.28, 7.62, 2.74, 7.52, 1, 1, 45) + grid(-9.92, -7.74, 1.02, 6.42, 1, 2, 28)
        + [dict(loc=(1.8, 4.6, 2.58), size=(.8, 1.2), power=30), dict(loc=(0, 7.09, 2.58), size=(3.0, 1.4), power=50)] + [dict(loc=(x, 4.2, 2.20), size=(.8, .8), power=9) for x in LIFTS]
        + [dict(loc=(-11.29, 4.6, 2.58), size=(1.6, 4.8), power=80), dict(loc=(-8.83, 7.3, 2.20), size=(.8, .8), power=9)],
        exposure=.05, sky=1.0)
