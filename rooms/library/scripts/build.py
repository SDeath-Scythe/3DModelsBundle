"""Hotel library, 7.2 x 4.8 m inside, put together only from the items in this repo.
Run from the repo root: python3 rooms/library/scripts/build.py rooms/library"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from assemble import *

a = args()
R = Room("library", -3.6, 3.6, -2.4, 2.4)
P, W, D = ("wall-plain", 1.2), ("wall-window", 2.4), ("wall-door", 1.2)
R.wall("back", [P] * 6, skirting=(), cornice=True)
R.wall("left", [P, W, P], skirting=range(4), cornice=True)
R.wall("right", [P] * 4, skirting=(), cornice=True)
R.wall("front", [P, P, P, P, P, D], skirting=range(5), cornice=True)
R.tiles("floor-wood", 0, (2.4, 2.4), "floor")
R.tiles("ceiling-room", R.h, (2.4, 2.4), "ceiling")
R.on("left", "window", 0, .6205, out=-.066); R.on("left", "curtains", 0)
R.door("front", "room-door", 3.0, inside=True)
for lo, hi in ((2.4, 2.471), (3.529, 3.6)): R.strip("front", "skirting", lo, hi)       # beside the door
R.patch("floor-wood", (2.4, 2.4), 2.53, 3.47, -2.52, -2.4 - UNDER, "floor_entrance")   # floor under it
# five bookcases on the back wall, two on the right wall, and the ladder on their rail
B = 1.283
ROWS, LEVEL = ("1234", "3142", "2413", "4321", "1432", "3214", "4123"), (.810, 1.170, 1.525, 1.880)
def bookcase(i, *at):
    """Every case holds the same four rows of books, each in its own order, and every second case has them mirrored."""
    for c in R.on(at[0], "bookcase", at[1]).children_recursive:
        n = c.name.split("/")[-1]
        if not n.startswith("books_") or n == "books_cupboard": continue
        k = "2" if n == "books_lying" else n[-1]
        c.location.z += LEVEL[ROWS[i].index(k)] - LEVEL[int(k) - 1]
        if i % 2: c.location.x *= -1; c.scale.x = -1
for i in range(5): bookcase(i, "back", (i - 2) * B)
for i in (0, 1): bookcase(5 + i, "right", .62 - i * B)
for i in range(4): R.on("back", "bookcase-filler", (i - 1.5) * B)
R.on("right", "bookcase-filler", .62 - .5 * B)
for lo, hi in ((-3.6, -2 * B - .600), (2 * B + .600, 3.6)): R.strip("back", "skirting", lo, hi)
for lo, hi in ((-2.4, .62 - B - .600), (.62 + .600, 2.4)): R.strip("right", "skirting", lo, hi)
R.put("library-ladder", -1.55, 2.4 - .422)
# seats round the low table
SX, SY = .71, -.20
R.put("rug", SX, SY)
R.put("coffee-table", SX, SY, .013, 90)
R.put("leather-armchair", SX - 1.10, SY, 0, 84); R.put("leather-armchair", SX + 1.10, SY, 0, -84)
R.put("book-stack", SX + .08, SY - .30, .4335, 12); R.put("open-book", SX - .10, SY + .15, .4335, 82)
# the table by the window
for y in (-.55, .2502): R.put("dining-table", -2.62, y)
for y in (-.55, .25): R.put("dining-chair", -2.02, y, 0, -90)
R.put("open-book", -2.50, .30, .7503, 90); R.put("book-stack", -2.78, -.20, .7503, 40)
R.put("globe", -2.95, 1.05, 0, 25)
R.put("newspaper-rack", 1.35, -2.10, 0, 180)
R.put("planter", -3.1, -1.9)
R.on("front", "canvas-art", -.60, 1.45)
R.on("front", "wall-clock", 1.35, 1.80)
CUT = ("ceiling", "wall_front", "wall_left")
finish_room(a, R, {
    "01_overview": dict(eye=(-8.0, -9.6, 7.6), look=(0, .1, .6), lens=40, hide=CUT),
    "02_from_the_door": dict(eye=(2.9, -2.0, 1.65), look=(-1.0, .4, .90), lens=19),
    "03_ladder": dict(eye=(.55, -.9, 1.60), look=(-1.5, 2.2, 1.10), lens=22),
    "04_reading_table": dict(eye=(.2, 1.3, 1.55), look=(-2.9, -.2, .75), lens=22),
    "05_top_down": dict(eye=(0, -.01, 12.0), look=(0, 0, 0), lens=42, hide=("ceiling",)),
}, lamps=[dict(loc=(x, y, 2.60), size=(2.4, 2.0), power=70) for x in (-1.8, 1.8) for y in (-1.0, 1.0)], exposure=.1, sky=1.2)
