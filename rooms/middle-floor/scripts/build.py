"""Middle floor of the hotel: meeting room, gym, event hall, library, laundry and billiard room on one corridor, with the lifts, the stairs and a lounge.
Put together only from light copies of the items in this repo. Its plan is in _shared/hotel.py, so it lines up with the other floors and with the building.
Run from the repo root: node _shared/tools/light_items.mjs, then python3 rooms/middle-floor/scripts/build.py rooms/middle-floor"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from layouts import *

a = args()
R = Room("middle-floor", UNITS["U1"][0], UNITS["U4"][1], -Y_OUT, Y_OUT, light=True)

if __name__ == "__main__":
    middle_floor(R); see_through(R)
    grid = lambda x0, x1, y0, y1, nx, ny, p: [dict(loc=(x0 + (x1 - x0) * (i + .5) / nx, y0 + (y1 - y0) * (j + .5) / ny, 2.58), size=((x1 - x0) / nx * .6, (y1 - y0) / ny * .6), power=p) for i in range(nx) for j in range(ny)]
    finish_room(a, R, {
        "01_overview": dict(eye=(-15, -21, 20), look=(-.2, -.8, 0), lens=34, hide=("ceiling",)),
        "02_corridor": dict(eye=(-12.2, -.35, 1.6), look=(4, .15, 1.2), lens=20),
        "03_lounge": dict(eye=(2.3, 2.9, 1.6), look=(-.6, -6.5, .9), lens=19),
        "04_meeting_room": dict(eye=(-12.1, -8.0, 1.6), look=(-9.3, -2.2, .85), lens=17),
        "05_gym": dict(eye=(-7.35, -1.35, 1.6), look=(-3.6, -7.3, .85), lens=17),
        "06_event_hall": dict(eye=(3.1, -1.5, 1.6), look=(11.8, -5.6, .8), lens=18),
        "07_library": dict(eye=(-12.2, 1.35, 1.6), look=(-8.3, 6.6, .95), lens=17),
        "08_laundry": dict(eye=(-3.2, 1.5, 1.6), look=(-5.9, 8, .8), lens=17),
        "09_billiard_room": dict(eye=(12.2, 1.35, 1.6), look=(4.4, 6.6, .7), lens=18),
        "10_top_down": dict(eye=(0, 0, 36), look=(0, .01, 0), lens=42, hide=("ceiling",)),
    }, lamps=grid(-12.54, 12.54, -.9, .9, 8, 1, 26) + grid(-2.7, 2.7, 1.0, 3.3, 2, 1, 26) + grid(-2.7, 2.7, -8.3, -1, 1, 2, 60)
        + grid(-12.54, -7.74, -8.34, -1.02, 1, 2, 80) + grid(-7.62, -2.82, -8.34, -1.02, 1, 2, 85) + grid(2.82, 12.54, -8.34, -1.02, 3, 2, 62)
        + grid(-12.54, -7.74, 1.02, 8.34, 1, 2, 75) + grid(-7.62, -2.82, 1.02, 8.34, 1, 2, 48) + grid(2.82, 12.54, 1.02, 8.34, 3, 2, 62)
        + [dict(loc=(1.8, 4.6, 2.90), size=(.8, 1.2), power=30), dict(loc=(1.8, 7.09, 2.90), size=(1.0, 1.4), power=45)] + [dict(loc=(x, 4.2, 2.20), size=(.8, .8), power=9) for x in LIFTS],
        exposure=.05, sky=1.0)
