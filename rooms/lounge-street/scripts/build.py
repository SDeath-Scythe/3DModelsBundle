"""The street in front of the restaurant and the town around it: a two-lane road with a crossing and parking places, pavements, neighbours on both sides in one line with the restaurant, shops across the road, a street behind and hills on the horizon.
Everything stands where it belongs around `lounge-building`, so both can be opened together. The road is z = 0.
Run from the repo root: node _shared/tools/light_items.mjs, then python3 rooms/lounge-street/scripts/build.py rooms/lounge-street"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from lounge import *

a = args()
A = -9.90                                         # the edge of the restaurant's pavement: it is 5.1 m deep in front of the terrace
BAY = 2.70                                        # parking places along the kerb
ROAD, FAR = A - BAY - 3.80, A - BAY - 7.60     # the middle of the road and the edge of the other pavement
R = Room("lounge-street", -60, 60, FAR - 24, 50, groups=("road", "pavement", "things", "neighbours", "town_road", "town_pavement", "town", "hills"))
J = 63.5                                          # a crossroads on each side, where the town's other streets begin
CROSS = 15.0


def tile(key, x, y, z, turn, along, group="town_pavement", deep=1):      # a piece cut short: along says how much of its length is left
    o = R.put(key, x, y, z, turn, group); o.scale = (along, deep, 1); return o


# ---- road, with parking places in front of the restaurant
R.put("road-crossing", CROSS, ROAD, 0, 0, "road")
for i in range(5):
    for x in (CROSS + 9 + 12 * i, CROSS - 9 - 12 * i): abs(x) < 57 and R.put("road-straight", x, ROAD, 0, 0, "road")
for x in (-51, 54): abs(x) < 57 and R.put("road-crossing", x, ROAD, -.002, 0, "road")
for i in range(-3, 4):
    for s in (-1, 1): R.put("drain-grate", 1.2 + 14.4 * i, ROAD + s * 3.64, .012, 0, "road")
B0, B1 = -12.75, 3.75                             # three places of 5.50 m lie between these
R.put("parking-bays", (B0 + B1) / 2, A - BAY / 2, -.002, 0, "road").scale = ((B1 - B0) / 7.5, BAY / 5.4, 1)

# ---- pavements, with a kerb on both sides. Beside the parking places the pavement is wider
def strip(x0, x1, y0, y1, group="pavement", key="pavement", z=PAVE):
    n, m = max(1, round((x1 - x0) / 2.4)), max(1, round((y1 - y0) / 2.4))
    for i in range(n):
        for j in range(m): R.put(key, x0 + (x1 - x0) * (i + .5) / n, y0 + (y1 - y0) * (j + .5) / m, z, 0, group).scale = ((x1 - x0) / n / 2.4, (y1 - y0) / m / 2.4, 1)
def kerbs(x0, x1, y, turn, group="pavement"):
    n = round((x1 - x0) / 2.4)
    for i in range(n): tile("kerb", x0 + (x1 - x0) * (i + .5) / n, y, 0, turn, (x1 - x0) / n / 2.4, group)
strip(-57, 57, A, -4.8 - .012); strip(-57, B0, A - BAY + .15, A); strip(B1, 57, A - BAY + .15, A)
kerbs(-57, B0, A - BAY + .15, 0); kerbs(B1, 57, A - BAY + .15, 0); kerbs(B0, B1, A, 0)
for x, t in ((B0, 90), (B1, -90)): tile("kerb", x, A - BAY / 2, 0, t, BAY / 2.4, "pavement")
strip(-57, 57, FAR - 4.95, FAR - .15); kerbs(-57, 57, FAR - .15, 180)
strip(-57, X0 - SKIN, -4.8, 0); strip(X1 + SKIN, 57, -4.8, 0)

# ---- things on the pavements
K = A - BAY + .15                                 # the line of the kerb towards the road
R.put("bus-shelter", -24.0, A - .2, PAVE, 0, "things"); R.put("litter-bin", -21.0, A - .2, PAVE, 0, "things"); R.put("litter-bin", 10.2, -6.0, PAVE, 0, "things")
R.put("bus-shelter", 5.2, FAR - 2.15, PAVE, 180, "things"); R.put("litter-bin", 8.2, FAR - 2.05, PAVE, 180, "things"); R.put("litter-bin", -22.0, FAR - 2.05, PAVE, 180, "things")
R.put("parking-sign", -13.3, A + .5, PAVE, 0, "things"); R.put("taxi-sign", 24.0, K + .5, PAVE, 90, "things")
R.put("crossing-sign", CROSS + 3.2, K + .4, PAVE, 90, "things"); R.put("crossing-sign", CROSS - 3.2, FAR - .45, PAVE, -90, "things")
for x in (CROSS - 2.0, CROSS + 2.0): R.put("street-bollard", x, K + .35, PAVE, 0, "things"); R.put("street-bollard", x, FAR - .40, PAVE, 0, "things")
for x in (-40, -28, -14.5, 8.8, 24, 40): R.put("street-lamp", x, K + 1.0 if not B0 - 1 < x < B1 + 1 else A + .7, PAVE, 0, "things")
for x in (-32, -16, 1.0, 16, 32): R.put("street-lamp", x, FAR - 1.7, PAVE, 180, "things")
for x in (-9.6, -3.2, 2.4): R.put("planter", x, A + .75, PAVE, 0, "things")
R.put("box-truck", 32.0, ROAD - 2.45, 0, 90, "things"); R.put("city-bus", -30.0, ROAD + 2.25, 0, -90, "things"); R.put("shuttle-van", -10.0, A - 1.33, 0, -90, "things")

# ---- houses. Each one stands on a slab of concrete that reaches from the pavement to its back wall
SIZE = {"flat-house": (11.6, 10.8), "flat-house-b": (11.6, 10.8), "house-terrace": (18.4, 9.6), "corner-flats": (18.4, 16.4), "arched-house": (12.6, 11.0), "shop-row": (14.7, 10.4), "flats-block": (16.4, 13.0), "office-block": (18.6, 16.0), "mosque": (17.0, 16.6)}
TANK = {"flat-house": (-3.6, 2.6, 6.6), "flat-house-b": (-2.6, 3.2, 9.9), "house-terrace": (-4.0, 3.0, 6.6)}
count = [0, 0]
def slab(x, y, w, d, z=0, turn=0): count[1] += 1; o = R.put("yard-slab", x, y, z, turn, "town_pavement"); o.scale = (w, d, 1); return o
def house(key, x, y, turn, group="town", gap=1.2):                # x, y: the middle of the line where the pavement ends for it
    if key == "flat-house": count[0] += 1; key = ("flat-house", "flat-house-b")[count[0] % 2]
    r = math.radians(turn); at = lambda u, v: (x + u * math.cos(r) - v * math.sin(r), y + u * math.sin(r) + v * math.cos(r)); w, d = SIZE[key]; back = 1.8 if key.startswith("flat-house") else 0
    R.put(key, *at(0, back), PAVE, turn, group); slab(*at(0, (d - .75) / 2), w + gap, d + 1.35, PAVE - .005 - .001 * (count[1] % 3), turn)
    if key in TANK: u, v, h = TANK[key]; R.put("water-tank", *at(u, v + back), PAVE + h, turn, "town")
def row(names, start, line, turn, gap=1.2):         # turn 0 faces -y, 180 faces +y, 90 faces +x, -90 faces -x. They follow each other along the line towards plus
    t = start
    for n in names.split():
        key = {"f": "flat-house", "t": "house-terrace", "c": "corner-flats", "a": "arched-house", "s": "shop-row", "b": "flats-block", "o": "office-block"}[n]
        w = SIZE[key][0]; m = t + w / 2; house(key, *((m, line) if turn in (0, 180) else (line, m)), turn, gap=gap); t += w + gap


# ---- neighbours: beside the restaurant, in one line with its glass front, and across the road
for key, x in (("arched-house", 18.9), ("flats-block", 34.2), ("shop-row", 50.4), ("shop-row", -20.0), ("office-block", -37.5), ("flat-house", -53.4)): house(key, x, 0, 0, "neighbours", 0)
slab(10.66, 9.3, 3.8, 18.5, PAVE - .03); slab(-10.66, 9.3, 3.8, 18.5, PAVE - .03)                       # alleys on both sides; the right one goes to the supply door
B = FAR - 4.95
for key, x in (("flats-block", -44.0), ("arched-house", -28.0), ("shop-row", -13.0), ("corner-flats", 5.0), ("arched-house", 22.0), ("office-block", 39.0)): house(key, x, B, 180, "neighbours", 0)
R.put("fuel-tank", 11.4, 16.9, PAVE, 180, "things"); R.put("litter-bin", 10.0, 11.6, PAVE, 90, "things")
NORTH, SOUTH = 42.0, ROAD - 61.0
slab(0, (19.5 + NORTH - 19.0) / 2, 22, NORTH - 19.0 - 19.5, PAVE - .02)

# ---- the other streets: one behind, one two blocks down, and one on each side
def straight(x0, x1, y0, y1):                      # a street between two points, along x or along y
    up = x0 == x1; n = round(((y1 - y0) if up else (x1 - x0)) / 12)
    for i in range(n):
        R.put("road-straight", x0 if up else x0 + 6 + 12 * i, y0 + 6 + 12 * i if up else y0, 0, 90 if up else 0, "town_road")
        for q in (-1, 1):
            for k in range(5): t = 1.2 + 12 * i + 2.4 * k; R.put("pavement", *((x0 + q * 5.0, y0 + t) if up else (x0 + t, y0 + q * 5.0)), PAVE, 0, "town_pavement")
for s in (-1, 1):
    for y in (ROAD, NORTH, SOUTH):
        R.put("road-junction", s * J, y, 0, 0, "town_road")
        for qx, qy, t in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)): R.put("pavement-corner", s * J + qx * 5.15, y + qy * 5.15, PAVE, t, "town_pavement")
        a0 = J + 6.5; straight(*((a0, a0 + 36) if s > 0 else (-a0 - 36, -a0)), y, y)
    for y0, y1 in ((SOUTH + 6.5, ROAD - 6.5), (ROAD + 6.5, NORTH - 6.5)): straight(s * J, s * J, y0, y1)
    straight(s * J, s * J, NORTH + 6.5, NORTH + 30.5)
for y in (NORTH, SOUTH):
    straight(-57, 51, y, y); R.put("road-crossing", 54.0, y, 0, 0, "town_road")
    for q in (-1, 1): [R.put("pavement", x, y + q * 5.0, PAVE, 0, "town_pavement") for x in (52.2, 54.6)]; tile("pavement", 56.4, y + q * 5.0, PAVE, 0, .5)
for s in (-1, 1):
    for y in (-2, 22): R.put("street-lamp", s * (J - 4.6), y, PAVE, 90 * s, "town")
for x in (-40, -8, 8, 40): R.put("street-lamp", x, NORTH + 4.6, PAVE, 180, "town")

# ---- houses along them
house("mosque", 12.0, NORTH + 11.4, 0); slab(12.0, NORTH + 8.8, 18.2, 5.4, PAVE - .009)
row("t f f a", -55.0, NORTH - 7.2, 180); row("f t", 6.0, NORTH - 7.2, 180, .6); row("f", 42.0, NORTH - 7.2, 180)      # the block behind the restaurant
row("t", 10.5, -56.3, -90); row("f", 12.0, 56.3, 90)
slab(-37.0, 18.3, 30.0, 9.0, PAVE - .012); slab(36.0, 18.0, 30.0, 9.0, PAVE - .012)
row("c t f", -56.6, NORTH + 7.2, 0); row("s t", 22.5, NORTH + 7.2, 0)
row("t f f t f f t", -56, 73, 0, 1.5); row("t f f t f f t", -56, SOUTH + 7.2, 0, 1.5); row("f t f a t f", -50, SOUTH - 7.2, 180, 4.0); row("t f a t f f", -54, ROAD - 34.0, 0, 4.0)
for s, t in ((1, -90), (-1, 90)):
    row("f t", ROAD + 8.0, s * (J + 7.2), t); row("t f", NORTH + 8.0, s * (J + 7.2), t); row("t f", ROAD - 40, s * (J + 7.2), t)
    row("f t f", ROAD + 8.0, s * (J + 28), t, 2.0); row("t f f", ROAD - 53.4, s * (J + 28), t, 2.0)

# ---- hills all round, far away
for i in range(8):
    t = math.radians(45 * i + 22.5); o = R.put("hill-range", 132 * math.sin(t), ROAD + 132 * math.cos(t), -.05, -math.degrees(t), "hills"); o.scale = ((-1) ** (i // 3) * 1.08, 1, (1.15, .75, 1.0, .62, .8, .55, .9, 1.25)[i])

if __name__ == "__main__":
    finish_room(a, R, {
        "01_from_the_restaurant": dict(eye=(-12, -3.5, 9.5), look=(4, -24, 1.0), lens=26),
        "02_along_the_road": dict(eye=(27, ROAD + 1.0, 1.8), look=(-20, ROAD - .5, 3.6), lens=28),
        "03_neighbours": dict(eye=(-3, FAR - 2.0, 1.8), look=(3, 0, 3.4), lens=18),
        "04_from_above": dict(eye=(-42, -52, 36), look=(1, -3, 0), lens=30),
        "05_the_town": dict(eye=(66, -90, 62), look=(2, 4, 4), lens=30),
        "06_alley": dict(eye=(11.0, -3.4, 1.8), look=(10.4, 14, 1.9), lens=22),
    }, lamps=[], exposure=-.12, sky=.85, outside=True, max_mb=40)
