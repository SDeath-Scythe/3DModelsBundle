"""Moroccan courtyard, 12.6 x 12.6 m inside, put together only from the items in this repo: an open court of 9 x 9 m with a fountain,
and a covered gallery round it behind horseshoe arches. Every side is five arches of 1.80 m, so it can be made longer by the arch.
Run from the repo root: python3 rooms/courtyard/scripts/build.py rooms/courtyard"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from courtyard import *

a = args()
R = Room("courtyard", -W, W, -W, W, groups=("floor", "arcade", "eave", "wall_back", "wall_left", "wall_right", "wall_front", "ceiling", "furniture"))
court(R, lattice=dict(back=(-2 * B, 2 * B)), arcade="arcade", eave="eave")
for x in (-.45, .45): R.put("terracotta-floor", x, W + .45, 0, 0, "floor")                        # under the open door and just behind it
CUT = ("ceiling", "wall_front", "wall_left")
finish_room(a, R, {
    "01_overview": dict(eye=(-10.5, -14, 24), look=(0, 0, .4), lens=35, hide=CUT),
    "02_under_the_arches": dict(eye=(-1.8, -6.05, 1.60), look=(-.2, 3, 2.0), lens=20),
    "03_fountain_and_door": dict(eye=(.0, -4.35, 1.60), look=(0, 3, 1.85), lens=20),
    "04_gallery": dict(eye=(5.62, -4.1, 1.60), look=(5.1, 3, 1.85), lens=20),
    "05_eave": dict(eye=(-2.6, -1.2, 1.6), look=(4.2, 4.2, 3.7), lens=24),
    "06_top_down": dict(eye=(0, -.01, 32), look=(0, 0, 0), lens=46, hide=("ceiling",)),
}, lamps=[dict(loc=(s * 5.45, y, 3.5), size=(.8, 2.4), power=26) for s in (-1, 1) for y in (-3, 0, 3)], exposure=.15, sky=1.1, outside=True)
