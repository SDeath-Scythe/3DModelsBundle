"""The whole restaurant seen from outside: a white frame round a big window over the street, a terrace with four steps in front, a courtyard behind it and a deck on the roof.
Put together only from light copies of the items in this repo. The road is z = 0, the front looks towards -Y and the walls stand where the blueprint says (restaurant/blueprint).
Run from the repo root: node _shared/tools/light_items.mjs, then python3 rooms/lounge-building/scripts/build.py rooms/lounge-building"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from lounge import *

a = args()
R = Room("lounge-building", X0, X1, TERRACE[1], BACK, h=H, light=True, groups=("ground", "front", "side_left", "side_right", "side_back", "back", "tower", "roof", "floor", "furniture", *OUT))

if __name__ == "__main__":
    shell(R)
    R.lift = P; terrace(R); steps(R); ground_front(R); lounge(R); courtyard(R)
    R.lift = UP; upper_front(R); upper_lounge(R)
    R.lift = TOP; R.h = LOW; roof_deck(R)
    with R.at("top", 0, 0, 0, *STAIRS[::2], *STAIRS[1::2]):              # the front of the stair house
        o = R.put(WAY, 3.75, MID, 0, 0, "tower"); o.scale.z = LOW / WALL; o = R.put(LIME, 6.69, MID + .0605, 0, 180, "tower"); o.scale = (3.48 / 2.4, .5, LOW / WALL)
    for i in range(9):
        for j in range(3): R.put("pavers", -9.6 + 2.4 * i, TERRACE[1] - 1.2 - 2.4 * j, PAVE, 0, "ground")
    L = lambda x, y, z, w, d, p: dict(loc=(x, y, z), size=(w, d), power=p)
    finish_room(a, R, {
        "01_front_corner": dict(eye=(-16.5, -22, 5.2), look=(.2, 0, 4.6), lens=30),
        "02_front": dict(eye=(0, -31, 4.6), look=(0, 0, 5.0), lens=40),
        "03_entrance": dict(eye=(8.6, -10.5, 1.9), look=(3.2, 0, 2.6), lens=22),
        "04_other_corner": dict(eye=(19, -18, 9), look=(0, 2, 4.8), lens=32),
        "05_from_above": dict(eye=(-19, -15, 24), look=(0, 5.5, 4.0), lens=32),
        "06_back_corner": dict(eye=(19, 32, 12), look=(.5, 8, 4.4), lens=32),
        "07_supply_door": dict(eye=(15.2, 20, 3), look=(8.6, 13, 2), lens=26),
        "08_courtyard": dict(eye=(-3, 30, 15), look=(-.2, 11, 3.6), lens=32),
    }, lamps=[L(-5.4 + 5.4 * i, 4.2, z + 3.8, 3, 3, 150) for i in range(3) for z in (P, UP)] + [L(-4 + 8 * i, -.9, UP + 3.8, 3, 1.4, 90) for i in range(2)], exposure=-.35, sky=.85, outside=True, max_mb=40)
