"""Upper floor of the restaurant: the lounge with its tables at the big window over the street, the private room, and the stairs.
Put together only from light copies of the items in this repo. Every wall and table stands where the blueprint says (restaurant/blueprint).
Run from the repo root: node _shared/tools/light_items.mjs, then python3 rooms/lounge-upper/scripts/build.py rooms/lounge-upper"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from lounge import *

a = args()
R = Room("lounge-upper", X0, X1, OVER, MID, h=H, light=True)

if __name__ == "__main__":
    upper(R); upper_front(R)
    C = ("ceiling", "wall_front")
    L = lambda x, y, z, w, d, p: dict(loc=(x, y, z), size=(w, d), power=p)
    finish_room(a, R, {
        "01_overview": dict(eye=(-13, -16, 18), look=(0, 3.4, 0), lens=34, hide=C),
        "02_along_the_window": dict(eye=(7.9, -.2, 1.6), look=(-4, -1.0, 1.2), lens=17),
        "03_lounge": dict(eye=(-3.1, 1.9, 1.6), look=(6.5, 5.5, 1.2), lens=17),
        "04_private_room": dict(eye=(-3.95, 3.6, 1.65), look=(-7.6, 7.0, 1.1), lens=16),
        "05_to_the_stairs": dict(eye=(2.2, 2.6, 1.65), look=(3.9, 9.5, 1.2), lens=18),
        "06_stairs": dict(eye=(3.3, 8.8, 1.65), look=(7.4, 10.2, 1.0), lens=16),
        "07_top_down": dict(eye=(0, 4.3, 52), look=(0, 4.31, 0), lens=42, hide=("ceiling",)),
        "08_from_outside": dict(eye=(4, -14, -3), look=(0, 0, 1.9), lens=26),
    }, lamps=[L(-5.6 + 5.6 * i, -.9 + 2.2 * j, 3.82, 3, 1.4, 105) for i in range(3) for j in range(2)] + [L(x, 5.6, 3.82, 2.6, 2.6, 130) for x in (-.6, 4.6)] + [L(-6, 5.7, 3.82, 3, 2.6, 130), L(5.7, 9.8, 8, 4, 2, 260)],
        exposure=.05, sky=1.0, max_mb=40)
