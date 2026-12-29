"""Hotel event hall, 9.6 x 9.6 m inside, put together only from the items in this repo.
Run from the repo root: python3 rooms/event-hall/scripts/build.py rooms/event-hall"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from assemble import *

a = args()
R = Room("event-hall", -4.8, 4.8, -4.8, 4.8)
P, W, D = ("wall-plain", 1.2), ("wall-window", 2.4), ("wall-door", 1.2)
R.wall("back", [P] * 8, skirting=range(8), cornice=False)
R.wall("left", [P, W, W, P, P, P], skirting=range(8), cornice=False)
R.wall("right", [P] * 8, skirting=range(8), cornice=False)
R.wall("front", [P] * 4 + [D] + [P] * 3, skirting=(0, 1, 2, 3, 5, 6, 7), cornice=False)
R.tiles("floor-lobby", 0, (2.4, 2.4), "floor")
R.tiles("ceiling-grid-led", R.h, (2.4, 2.4), "ceiling")
for y in (-2.4, 0): R.on("left", "window", y, .6205, out=-.066); R.on("left", "curtains", y)
R.door("front", "room-door", .6, inside=True)
for lo, hi in ((0, .071), (1.129, 1.2)): R.strip("front", "skirting", lo, hi)       # beside the door
R.patch("floor-lobby", (2.4, 2.4), .13, 1.07, -4.92, -4.8 - UNDER, "floor_entrance")   # floor under it
for x, y in ((-1.5, -1.5), (2.1, -1.5)): R.put("cassette-ac", x, y, R.h, group="ceiling")
# the stage end
SY, SH = 3.555, .400
R.put("stage", 0, SY)
R.put("stage-steps", .37, SY - 1.222)
R.on("back", "projector-screen", 0, .935)
R.put("head-table", -1.10, SY - .45, SH)
for x in (-1.60, -.60): R.put("banquet-chair", x, SY + .02, SH)
for x in (-1.60, -.60): R.put("water-bottle", x + .28, SY - .42, SH + .7495)
R.put("lectern", 1.25, SY - .55, SH)
R.put("flip-chart", -3.65, 3.30, 0, 28)
R.put("planter", 4.25, 4.25)
# four round tables, six chairs each, with the side to the stage left free
for tx, ty in ((-2.25, .30), (2.25, .30), (-2.25, -2.90), (2.25, -2.90)):
    R.put("banquet-table", tx, ty)
    for k in range(6):
        t = math.radians(90 + 50 + k * 52); c, s = math.cos(t), math.sin(t)
        R.put("banquet-chair", tx + 1.04 * c, ty + 1.04 * s, 0, math.degrees(t) - 90)
        R.put("notepad", tx + .53 * c, ty + .53 * s, .7495, math.degrees(t) + 90)
        u = t + .33; R.put("water-bottle", tx + .55 * math.cos(u), ty + .55 * math.sin(u), .7495, 40 * k)
R.on("right", "canvas-art", -.6, 1.45); R.on("right", "wall-clock", 3.0, 1.90)
CUT = ("ceiling", "wall_front", "wall_left")
finish_room(a, R, {
    "01_overview": dict(eye=(-11.4, -13.6, 11.2), look=(0, .1, .4), lens=38, hide=CUT),
    "02_from_the_door": dict(eye=(.6, -4.3, 1.65), look=(-.4, 1.9, .95), lens=19),
    "03_stage": dict(eye=(.2, -1.0, 1.60), look=(0, 4.8, 1.25), lens=22),
    "04_table": dict(eye=(.1, -4.3, 1.55), look=(-2.7, -2.0, .65), lens=24),
    "05_top_down": dict(eye=(0, -.01, 17.5), look=(0, 0, 0), lens=42, hide=("ceiling",)),
}, lamps=[dict(loc=(x, y, 2.62), size=(2.6, 2.6), power=80) for x in (-2.4, 2.4) for y in (-2.4, .2)] + [dict(loc=(0, 2.4, 2.62), size=(4, 1.2), power=80)], exposure=.1, sky=1.2)
