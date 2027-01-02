"""Ground floor of the restaurant: the terrace, the lounge with its counter, the hall with the long table, the courtyard, the stairs, the kitchen and the toilets.
Put together only from light copies of the items in this repo. Every wall and table stands where the blueprint says (restaurant/blueprint).
Run from the repo root: node _shared/tools/light_items.mjs, then python3 rooms/lounge-ground/scripts/build.py rooms/lounge-ground"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from lounge import *

a = args()
R = Room("lounge-ground", X0, X1, FRONT, MID, h=H, light=True)

if __name__ == "__main__":
    ground(R); ground_front(R)
    C = ("ceiling", "wall_front")
    L = lambda x, y, z, w, d, p: dict(loc=(x, y, z), size=(w, d), power=p)
    finish_room(a, R, {
        "01_overview": dict(eye=(-15, -17, 20), look=(-.3, 6.0, 0), lens=32, hide=C),
        "02_lounge": dict(eye=(7.6, .9, 1.6), look=(-4, 6.0, 1.3), lens=17),
        "03_niches": dict(eye=(-2.6, .9, 1.6), look=(-8.4, 5.2, 1.3), lens=18),
        "04_counter": dict(eye=(3.0, 2.2, 1.6), look=(7.0, 7.6, 1.3), lens=18),
        "05_hall": dict(eye=(-4.3, 8.9, 1.65), look=(-6.9, 16.5, 1.2), lens=17),
        "06_courtyard": dict(eye=(-.3, 8.8, 1.65), look=(-.3, 17, 1.7), lens=16),
        "07_courtyard_back": dict(eye=(2.3, 17.4, 1.7), look=(-1.6, 9, 1.7), lens=16),
        "08_stairs": dict(eye=(3.4, 7.6, 1.6), look=(5.4, 10.6, 1.7), lens=16),
        "09_kitchen": dict(eye=(3.55, 11.35, 1.7), look=(7.6, 13.3, 1.0), lens=15),
        "10_toilets": dict(eye=(3.35, 15.7, 1.6), look=(7.6, 15.6, 1.1), lens=15),
        "11_terrace": dict(eye=(7.9, -4.4, 1.7), look=(-3, -1.2, 1.0), lens=18),
        "12_top_down": dict(eye=(0, 6.06, 62), look=(0, 6.07, 0), lens=42, hide=("ceiling",)),
        "13_front": dict(eye=(3, -14, 1.5), look=(0, 0, 1.9), lens=24),
    }, lamps=[L(-5.6 + 5.6 * i, 1.5 + 3.2 * j, 3.82, 3, 1.6, 110) for i in range(3) for j in range(2)] + [L(-6, y, 3.82, 2.4, 2, 110) for y in (10.5, 13.4, 16.3)]
        + [L(-.3, 13.3, 9, 6, 8, 900), L(5.7, 9.8, 8, 4, 2, 260), L(4.6, 13, 2.6, 2.4, 1.4, 60), L(7.2, 13, 2.6, 2, 1.4, 60), L(4.6, 15.7, 2.6, 2, .8, 30), L(7.2, 15.7, 2.6, 2, .8, 30), L(4.3, 17.3, 2.6, 1, .8, 18), L(7.1, 17.3, 2.6, 1, .8, 18)],
        exposure=.05, sky=1.0, max_mb=60)
