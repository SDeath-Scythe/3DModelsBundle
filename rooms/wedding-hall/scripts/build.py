"""Hotel event hall set for a wedding, 7.32 x 9.72 m inside, put together only from the items in this repo.
Run from the repo root: python3 rooms/wedding-hall/scripts/build.py rooms/wedding-hall"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from layouts import *

a = args()
R = Room("wedding-hall", -3.66, 3.66, -4.86, 4.86, light=True); D = (-3.08, .72)
with R.at("hall", 0, 0, 0, -3.66, 3.66, -4.86, 4.86):
    wedding_hall(R, D)
    for y in D: R.door("left", "hall-door", y, inside=True); R.patch("floor-lobby", (2.4, 2.4), -3.78, -3.66 - UNDER, y - .82, y + .82, f"floor_entrance_{'a' if y < 0 else 'b'}")
see_through(R)
finish_room(a, R, {
    "01_overview": dict(eye=(-9.6, -12.6, 10.4), look=(0, .1, .5), lens=38, hide=("ceiling", "wall_front", "wall_left")),
    "02_from_the_door": dict(eye=(-3.3, -4.3, 1.65), look=(.6, 2.6, 1.05), lens=19),
    "03_couple_seat": dict(eye=(.1, .3, 1.60), look=(0, 4.8, 1.35), lens=24),
    "04_cake": dict(eye=(-1.1, .2, 1.55), look=(-3.0, 2.5, 1.0), lens=28),
    "05_music": dict(eye=(-.9, -.9, 1.55), look=(3.2, 1.3, .95), lens=24),
    "06_table": dict(eye=(.3, -.9, 1.50), look=(1.9, -3.4, .80), lens=24),
    "07_top_down": dict(eye=(0, -.01, 16.5), look=(0, 0, 0), lens=42, hide=("ceiling",)),
}, lamps=[dict(loc=(x, y, 2.62), size=(2.2, 2.2), power=66) for x in (-1.8, 1.8) for y in (-3.0, -.2)] + [dict(loc=(0, 2.6, 2.62), size=(4, 1.2), power=80)], exposure=.1, sky=1.1)
