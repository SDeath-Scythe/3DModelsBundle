"""Roof deck of the restaurant: tables in the open air behind a white parapet, with slatted screens, and the house of the stairs.
Put together only from light copies of the items in this repo. Every table stands where the blueprint says (restaurant/blueprint).
Run from the repo root: node _shared/tools/light_items.mjs, then python3 rooms/lounge-roof/scripts/build.py rooms/lounge-roof"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from lounge import *

a = args()
R = Room("lounge-roof", X0, X1, OVER, MID, h=LOW, light=True)

if __name__ == "__main__":
    roof(R)
    finish_room(a, R, {
        "01_overview": dict(eye=(-13, -15, 14), look=(0, 3.2, 0), lens=34, hide=("ceiling",)),
        "02_deck": dict(eye=(7.6, -1.5, 1.65), look=(-5, 4.5, .9), lens=18),
        "03_to_the_stairs": dict(eye=(-1.5, 3.9, 1.65), look=(5, 8.6, 1.2), lens=20),
        "04_stair_house": dict(eye=(3.25, 8.8, 1.6), look=(6.6, 10.4, .6), lens=15),
        "05_over_the_street": dict(eye=(-3.6, 4.4, 1.65), look=(1.5, -2.4, .7), lens=20),
        "06_top_down": dict(eye=(0, 4.3, 52), look=(0, 4.31, 0), lens=42, hide=("ceiling",)),
    }, lamps=[dict(loc=(5.7, 9.8, 2.6), size=(4, 2), power=90)], exposure=-.1, sky=1.0, max_mb=30, outside=False)
