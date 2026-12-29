"""Lift lobby with two lifts and, behind a fire door, the stairs. A piece of the corridor runs past it. Put together only from the items in this repo.
Run from the repo root: python3 rooms/lift-lobby/scripts/build.py rooms/lift-lobby"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotel import *

a = args()
R = Room("lift-lobby", -5.1, 5.1, -CW, CW)
lobby(R, "1")
with R.at("corridor", 0, 0, 0, -5.1, 5.1, -CW, CW):
    R.fit("front", plain(10.2), skirting=True, cornice=True)
    for x0, x1 in ((-5.1, -2.7), (2.7, 5.1)):
        R.zone(x0, x1, -CW, CW); R.fit("back", plain(2.4), half=True, skirting=True, cornice=True, ends=(x0 < 0, x0 > 0))
        s = -1 if x0 < 0 else 1
        R.piece("back", "skirting", 2.686 if s > 0 else -2.7, 2.7 if s > 0 else -2.686); R.piece("back", "cornice", 2.58 if s > 0 else -2.7, 2.7 if s > 0 else -2.58, R.h)
    R.zone(-5.1, 5.1, -CW, CW)
    R.fit("left", [("wall-end", 1.8, 1.8)]); R.fit("right", [("wall-end", 1.8, 1.8)])
    for i in range(4):
        x = -5.1 + 2.55 * (i + .5); o = R.put("floor-corridor", x, 0, 0, 90, "floor"); o.scale.y = 2.55 / 2.4 + .0005
        o = R.put("ceiling-corridor", x, 0, R.h, 90, "ceiling"); o.scale.y = 2.55 / 2.4 + .0005; o.scale.x = 1 + 2 * UNDER / 1.8
        R.put("ceiling-light", x, 0, R.h + .072, 0, "ceiling")
    for x in (-3.9, -1.3, 1.3, 3.9): R.on("front", "wall-art-panel", x, 1.05)
    R.put("floor-bin", -3.05, CW - .18)
finish_room(a, R, {
    "01_overview": dict(eye=(-8.0, -8.0, 8.4), look=(.1, 3.2, .9), lens=40, hide=("ceiling", "wall_front", "wall_left")),
    "02_lifts": dict(eye=(.6, -.65, 1.62), look=(-.75, 3.3, 1.25), lens=19),
    "03_fire_door": dict(eye=(-1.9, .2, 1.62), look=(1.5, 3.3, 1.2), lens=22),
    "04_stairs": dict(eye=(2.45, 5.35, 1.62), look=(-1.6, 7.6, 1.55), lens=15),
    "05_from_the_landing": dict(eye=(-2.2, 6.3, 3.2), look=(2.4, 7.4, 2.2), lens=18),
    "06_along_the_corridor": dict(eye=(-4.8, -.45, 1.60), look=(2.0, .7, 1.25), lens=20),
    "07_top_down": dict(eye=(0, 3.71, 19), look=(0, 3.72, 0), lens=50, hide=("ceiling",)),
}, lamps=[dict(loc=(x, 0, 2.60), size=(1.6, .7), power=26) for x in (-3.8, -1.3, 1.3, 3.8)] + [dict(loc=(x, 2.1, 2.60), size=(1.4, 1.2), power=26) for x in (-1.35, 1.35)]
    + [dict(loc=(1.8, 4.6, 2.90), size=(.8, 1.2), power=30), dict(loc=(1.8, 7.09, 2.90), size=(1.0, 1.4), power=45), dict(loc=(-1.0, 6.4, 4.1), size=(1.5, 1.0), power=45)]
    + [dict(loc=(x, 4.2, 2.20), size=(.8, .8), power=9) for x in LIFTS], exposure=.05, sky=1.0)
