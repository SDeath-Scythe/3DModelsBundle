"""Moroccan courtyard, 12.6 x 12.6 m inside, put together only from the items in this repo: an open court of 9 x 9 m with a fountain,
and a covered gallery round it behind horseshoe arches. Every side is five arches of 1.80 m, so it can be made longer by the arch.
Run from the repo root: python3 rooms/courtyard/scripts/build.py rooms/courtyard"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from assemble import *

a = args()
W, C, B, N = 6.30, 4.65, 1.80, 5                  # inside of the outer walls, middle line of the arches, one bay, arches on a side
SPRING, TOP, EAVE = 2.10, 3.60, 3.96              # foot of the arches, foot of the frieze and the ceiling, foot of the eave
R = Room("courtyard", -W, W, -W, W, groups=("floor", "arcade", "eave", "wall_back", "wall_left", "wall_right", "wall_front", "ceiling", "furniture"))
SIDES = (("back", 0), ("left", 90), ("front", 180), ("right", -90))


def side(key, s, d, z, turn, group, **k):
    """Put an item on one side of the square: s runs along the side, d is how far out it stands."""
    t = math.radians(turn); return R.put(key, s * math.cos(t) - d * math.sin(t), s * math.sin(t) + d * math.cos(t), z, turn, group, **k)


bays = [(i - (N - 1) / 2) * B for i in range(N)]
half = N * B / 2                                  # 4.50, the edge of the court
for name, turn in SIDES:
    for s in bays: side("horseshoe-arch", s, C, SPRING, turn, "arcade")
    for s in bays[:-1]: side("arch-column", s + B / 2, C, 0, turn, "arcade")
    for s in bays: side("plaster-frieze", s, C, TOP, turn, "arcade")
    for s in bays[:-1]: side("tiled-eave", s + B / 2, half, EAVE, turn, "eave")
    side("corner-pier", C, C, 0, turn, "arcade"); side("tiled-eave-corner", half, half, EAVE, turn, "eave")
    for i in range(N + 2):                                                             # the outer wall, with the door in the middle of the back
        s = (i - (N + 1) / 2) * B; door = name == "back" and i == (N + 1) // 2
        end = .06 * (1 if s > 0 else -1) if name in ("back", "front") and i in (0, N + 1) else 0     # two walls run on round the corners
        side("courtyard-wall-door" if door else "courtyard-wall", s + end, W, 0, turn, "wall_" + name).scale.x = 1.92 / 1.80 if end else 1
        if not door: side("zellige-dado", s, W, 0, turn, "wall_" + name)
    for s in (-2 * B, 2 * B) if name == "back" else (-B, B): side("lattice-screen", s, W, 1.27, turn, "wall_" + name)
    deep = W - half - .04 + .11                                                            # the ceiling starts just behind the face of the frieze
    for s in bays: o = side("beam-ceiling", s * (half + .04) / half, half + .04 + deep / 2, TOP, turn, "ceiling"); o.scale = ((half + .04) / half, deep / B, 1)
    o = side("beam-ceiling", half + .04 + deep / 2, half + .04 + deep / 2, TOP, turn, "ceiling"); o.scale = (deep / B, deep / B, 1)
R.door("back", "studded-door", 0)
n = round(2 * W / .9)
for i in range(n):
    for j in range(n):
        x, y = -W + .9 * (i + .5), -W + .9 * (j + .5)
        inner = abs(x) < half and abs(y) < half
        R.put("zellige-floor" if inner else "terracotta-floor", x, y, 0, 0, "floor")
for x in (-.45, .45): R.put("terracotta-floor", x, W + .45, 0, 0, "floor")                        # under the open door and just behind it
R.put("courtyard-fountain", 0, 0)
for x in (-3.55, 3.55):
    for y in (-3.55, 3.55): R.put("planter", x, y)
for sx in (-1, 1):                                                                     # two seats and a table under the gallery on either side
    side_ = 90 if sx < 0 else -90
    for y in (-.62, .62): R.put("tub-armchair", sx * 5.80, y, 0, side_ + (6 if (y > 0) == (sx > 0) else -6))
    R.put("side-table", sx * 5.84, 0)
CUT = ("ceiling", "wall_front", "wall_left")
finish_room(a, R, {
    "01_overview": dict(eye=(-10.5, -14, 24), look=(0, 0, .4), lens=35, hide=CUT),
    "02_under_the_arches": dict(eye=(-1.8, -6.05, 1.60), look=(-.2, 3, 2.0), lens=20),
    "03_fountain_and_door": dict(eye=(.0, -4.35, 1.60), look=(0, 3, 1.85), lens=20),
    "04_gallery": dict(eye=(5.62, -4.1, 1.60), look=(5.1, 3, 1.85), lens=20),
    "05_eave": dict(eye=(-2.6, -1.2, 1.6), look=(4.2, 4.2, 3.7), lens=24),
    "06_top_down": dict(eye=(0, -.01, 32), look=(0, 0, 0), lens=46, hide=("ceiling",)),
}, lamps=[dict(loc=(s * 5.45, y, 3.5), size=(.8, 2.4), power=26) for s in (-1, 1) for y in (-3, 0, 3)], exposure=.15, sky=1.1, outside=True)
