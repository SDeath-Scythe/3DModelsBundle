"""Middle floor of the hotel: the event hall with its pantry and the meeting room on one side, the gym, the billiard room and the toilets on the other,
and a reading lounge in front of the lifts. The staff room, the staff stairs and the service lift stand at the back.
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
        "03_library": dict(eye=(2.3, 2.9, 1.6), look=(-.6, -6.5, .9), lens=19),
        "04_meeting_room": dict(eye=(7.2, 8.0, 1.6), look=(4.4, 2.2, .85), lens=17),
        "05_gym": dict(eye=(-12.27, -1.35, 1.6), look=(-8.5, -7.3, .85), lens=17),
        "06_event_hall": dict(eye=(3.1, -1.5, 1.6), look=(11.8, -5.6, .8), lens=18),
        "07_billiard_room": dict(eye=(-7.3, -1.35, 1.6), look=(-4.2, -7.0, .7), lens=17),
        "08_event_pantry": dict(eye=(8.0, 1.4, 1.6), look=(8.8, 7.6, .95), lens=16),
        "13_prayer_room": dict(eye=(11.7, 1.5, 1.6), look=(10.9, 8.0, .95), lens=16),
        "09_staff_room": dict(eye=(-9.6, 1.3, 1.6), look=(-8.5, 6.4, 1.0), lens=16),
        "11_toilets_hall": dict(eye=(-3.05, 1.3, 1.6), look=(-7.4, 2.2, 1.1), lens=15),
        "12_staff_stairs": dict(eye=(-10.3, 1.4, 1.6), look=(-11.8, 6.0, .6), lens=15),
        "10_top_down": dict(eye=(0, 0, 36), look=(0, .01, 0), lens=42, hide=("ceiling",)),
    }, lamps=grid(-12.54, 12.54, -.9, .9, 8, 1, 26) + grid(-2.7, 2.7, 1.0, 3.3, 2, 1, 26) + grid(-2.7, 2.7, -8.3, -1, 1, 2, 60)
        + grid(-12.54, -7.74, -8.34, -1.02, 1, 2, 80) + grid(-7.62, -2.82, -8.34, -1.02, 1, 2, 85) + grid(2.82, 12.54, -8.34, -1.02, 3, 2, 62)
        + grid(2.82, 7.62, 1.02, 8.34, 1, 2, 80) + grid(7.74, 9.36, 1.02, 8.34, 1, 2, 45) + grid(9.48, 12.54, 1.02, 8.34, 1, 2, 60) + grid(-7.62, -2.82, 1.02, 2.62, 1, 1, 45)
        + grid(-7.62, -5.28, 2.74, 7.52, 1, 1, 45) + grid(-5.16, -2.82, 2.74, 7.52, 1, 1, 45) + grid(-9.92, -7.74, 1.02, 6.42, 1, 2, 28)
        + [dict(loc=(1.8, 4.6, 2.90), size=(.8, 1.2), power=30), dict(loc=(1.8, 7.09, 2.90), size=(1.0, 1.4), power=45)] + [dict(loc=(x, 4.2, 2.20), size=(.8, .8), power=9) for x in LIFTS]
        + [dict(loc=(-11.29, 2.6, 2.90), size=(1.6, 1.8), power=70), dict(loc=(-8.83, 7.3, 2.20), size=(.8, .8), power=9)],
        exposure=.05, sky=1.0, max_mb=32)
