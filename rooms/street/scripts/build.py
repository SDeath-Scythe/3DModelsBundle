"""The street in front of the hotel and the town around it: a two-lane road with a crossing, brick pavements, a bus stop, shops and neighbours, a car park behind the hotel, more streets with houses on every side and hills on the horizon.
Everything stands where it belongs around `hotel-building`: the front of the hotel is on y = -8.9 and its pavers end at y = -23.3. So both can be opened together.
Run from the repo root: python3 rooms/street/scripts/build.py rooms/street"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from assemble import *

a = args()
A = -23.3                                         # where the hotel's pavers end
ROAD, FAR = A - 2.70 - 3.80, A - 2.70 - 7.60      # the middle of the road and the edge of the other pavement
R = Room("street", -60, 60, FAR - 24, A, groups=("road", "pavement", "things", "neighbours", "town_road", "town_pavement", "town", "hills"))

# ---- road
CROSS = -6.0                                      # the crossing is a few steps left of the entrance
R.put("road-crossing", CROSS, ROAD, 0, 0, "road")
P0 = .12                                          # the top of the pavements
J = 63.5                                          # a crossroads on each side, where the town's other streets begin
for i in range(5):
    for x in (3 + 12 * i, -15 - 12 * i): abs(x) < 57 and R.put("road-straight", x, ROAD, 0, 0, "road")
for i in range(-3, 4):
    for s in (-1, 1): R.put("drain-grate", 1.2 + 14.4 * i, ROAD + s * 3.64, .012, 0, "road")

# ---- pavements, with a kerb on both sides
N, GATE = 23, 7.2
for i in range(-N, N + 1):
    x = 2.4 * i
    if abs(x - GATE) > 3: R.put("pavement", x, A - 1.35, .12, 0, "pavement"); R.put("kerb", x, A - 2.55, 0, 0, "pavement"); R.put("kerb", x, A - .15 + (2.4 if abs(x) > 18 else 0), 0, 180, "pavement")
    if abs(x) > 18: R.put("pavement", x, A + 1.05, .12, 0, "pavement")                      # wider beside the hotel, up to the neighbours
    R.put("pavement", x, FAR - 1.35, .12, 0, "pavement"); R.put("kerb", x, FAR - .15, 0, 180, "pavement"); R.put("pavement", x, FAR - 3.75, .12, 0, "pavement")
R.put("driveway-ramp", GATE, A, 0, 0, "pavement")
def tile(key, x, y, z, turn, along, group="town_pavement"):                                 # a piece cut short: along says how much of its length is left
    o = R.put(key, x, y, z, turn, group); o.scale = (along, 1, 1); return o
for s in (-1, 1):                                                                           # the last bit before the crossroads
    x = s * 56.7
    for y in (A - 1.35, A + 1.05, FAR - 1.35, FAR - 3.75): tile("pavement", x, y, P0, 0, .25, "pavement")
    for y, t in ((A - 2.55, 0), (A + 2.25, 180), (FAR - .15, 180)): tile("kerb", x, y, 0, t, .25, "pavement")

# ---- things on the pavements
P = .12
R.put("bus-shelter", -19.8, A - .55, P, 0, "things"); R.put("litter-bin", -17.0, A - .60, P, 0, "things")
R.put("bus-shelter", 5.2, FAR - 2.15, P, 180, "things"); R.put("litter-bin", 8.2, FAR - 2.05, P, 180, "things"); R.put("litter-bin", -22.0, FAR - 2.05, P, 180, "things")
R.put("taxi-sign", 14.6, A - 2.15, P, 90, "things")
R.put("crossing-sign", CROSS + 3.2, A - 2.25, P, 90, "things"); R.put("crossing-sign", CROSS - 3.2, FAR - .45, P, -90, "things")
for x in (GATE - 4.0, GATE + 4.0, CROSS - 2.0, CROSS + 2.0): R.put("street-bollard", x, A - 2.30, P, 0, "things")
for x in (CROSS - 2.0, CROSS + 2.0): R.put("street-bollard", x, FAR - .40, P, 0, "things")
for i in range(5): R.put("street-bollard", -2.4 + 1.2 * i, A + .45, 0, 0, "things")          # keeps cars off the way to the entrance
R.put("hotel-totem", 13.6, A + .75, 0, 0, "things")
for i, t in enumerate((0, 7, -9)): R.put("flagpole", -15.0 + 2.2 * i, A + .75, 0, t, "things")
for i, x in enumerate((-40, -28, 24, 40)): R.put("street-lamp", x, A - 1.1, P, 0, "things")
for x in (-32, -16, 1.0, 16, 32): R.put("street-lamp", x, FAR - 1.7, P, 180, "things")

# ---- houses. Each one stands on a slab of concrete that reaches from the pavement to its back wall
SIZE = {"flat-house": (11.6, 10.8), "flat-house-b": (11.6, 10.8), "house-terrace": (18.4, 9.6), "corner-flats": (18.4, 16.4), "arched-house": (12.6, 11.0), "shop-row": (14.7, 10.4), "flats-block": (16.4, 13.0), "office-block": (18.6, 16.0), "mosque": (17.0, 16.6)}
TANK = {"flat-house": (-3.6, 2.6, 6.6), "flat-house-b": (-2.6, 3.2, 9.9), "house-terrace": (-4.0, 3.0, 6.6)}
count = [0, 0]
def slab(x, y, w, d, z=0, turn=0): count[1] += 1; o = R.put("yard-slab", x, y, z, turn, "town_pavement"); o.scale = (w, d, 1); return o
def house(key, x, y, turn, group="town", gap=1.2):                # x, y: the middle of the line where the pavement ends for it
    if key == "flat-house": count[0] += 1; key = ("flat-house", "flat-house-b")[count[0] % 2]                   # two kinds in turn, so that a street doesn't repeat one house
    r = math.radians(turn); at = lambda u, v: (x + u * math.cos(r) - v * math.sin(r), y + u * math.sin(r) + v * math.cos(r)); w, d = SIZE[key]; back = 1.8 if key.startswith("flat-house") else 0
    R.put(key, *at(0, back), P, turn, group); slab(*at(0, (d - .75) / 2), w + gap, d + 1.35, P - .005 - .001 * (count[1] % 3), turn)
    if key in TANK: u, v, h = TANK[key]; R.put("water-tank", *at(u, v + back), P + h, turn, "town")

# ---- neighbours: they look at the street
B = FAR - 3.60
for key, x in (("office-block", -41.5), ("arched-house", -23.5), ("shop-row", -7.0), ("flats-block", 11.5), ("arched-house", 28.5), ("office-block", 44.5)): house(key, x, B, 180, "neighbours", 0)
for key, x in (("arched-house", -49.9), ("flats-block", -35.4), ("office-block", 36.0), ("flat-house", 51.2)): house(key, x, A + (.8 if key == "flat-house" else 1.6), 0, "neighbours", 0)
R.put("city-bus", -18.0, ROAD + 2.25, 0, -90, "things"); R.put("box-truck", 27.0, ROAD - 2.45, 0, 90, "things")

# ---- the hotel's own car park, beside it and behind it
for s in (-1, 1):
    for i in range(3): R.put("car-park-lane", s * 21.8, -5.3 + 12 * i, -.004, 90, "town_road")
    R.put("parking-bays", s * 15.6, -3.2, -.004, 90 * s, "town_road").scale = (1, .89, 1); slab(s * 15.6, 4.3, 4.8, 7.5)        # behind the parking places it stays free for the staff's door and the deliveries
    R.put("driveway-ramp", s * 21.8, 24.7, 0, 180, "town_pavement")
    for i in range(4):
        for j in range(4): R.put("pavement", s * (18.0 + 2.4 * i), A + 3.45 + 2.4 * j, .12, 0, "town_pavement")
    slab(s * 15.6, -9.2, 4.8, 4.5); slab(s * 15.6, 8.55, 4.8, 1.0); slab(s * 16.5, 21.9, 3.0, 5.4); R.put("litter-bin", s * 16.6, 23.6, 0, 0, "things")
    y0 = -7.4 if s < 0 else -4.4
    for i in range(int((25.0 - y0) / 2.4) + 1): R.put("pavement", s * 26.8, y0 + 2.4 * i, .12, 90, "town_pavement") if y0 + 2.4 * i < 24 else 0
for s in (-1, 1):                                                                       # the hotel's courtyard stands in the middle, from x = -6.5 to 6.7 and up to y = 21.9
    R.put("car-park-lane", 12 * s, 15.3, -.004, 0, "town_road"); R.put("parking-bays", 11.25 * s, 21.9, -.004, 0, "town_road"); slab(s * 6.95, 20.55, 1.1, 2.7)
    for i in range(5): R.put("pavement", s * (7.2 + 2.4 * i), 10.25, .12, 0, "town_pavement")
    for x in (1.7, 4.9): R.put("planter", .1 + s * x, 22.6, 0, 0, "things")
slab(0, 23.25, 15, 2.7)
R.put("box-truck", 21.9 - 1.8, 9.0, 0, 0, "things")

# ---- the other streets: one behind the hotel, one two blocks down, and one on each side
NORTH, SOUTH = 31.2, ROAD - 61.0
def straight(x0, x1, y0, y1):                      # a street between two points, along x or along y
    up = x0 == x1; n = round(((y1 - y0) if up else (x1 - x0)) / 12)
    for i in range(n):
        R.put("road-straight", x0 if up else x0 + 6 + 12 * i, y0 + 6 + 12 * i if up else y0, 0, 90 if up else 0, "town_road")
        for q in (-1, 1):
            for k in range(5):
                t = 1.2 + 12 * i + 2.4 * k; x, y = (x0 + q * 5.0, y0 + t) if up else (x0 + t, y0 + q * 5.0)
                if y0 == NORTH and q < 0 and abs(abs(x) - 21.8) < 4: continue                        # the way in to the car park
                if abs(x + 17.4) < .1 and y0 == NORTH and q < 0: tile("pavement", -17.2, y, P0, 0, .833); continue
                R.put("pavement", x, y, .12, 0, "town_pavement")
for s in (-1, 1):
    for y in (ROAD, NORTH, SOUTH):
        R.put("road-junction", s * J, y, 0, 0, "town_road")
        for qx, qy, t in ((1, 1, 0), (-1, 1, 90), (-1, -1, 180), (1, -1, 270)): R.put("pavement-corner", s * J + qx * 5.15, y + qy * 5.15, .12, t, "town_pavement")
        a0 = J + 6.5; straight(*((a0, a0 + 36) if s > 0 else (-a0 - 36, -a0)), y, y)
    for y0, n in ((SOUTH + 6.5, 4), (ROAD + 6.5, 4), (NORTH + 6.5, 3)): straight(s * J, s * J, y0, y0 + 12 * n)
for y in (NORTH, SOUTH): straight(-57, 51, y, y)
for y in (NORTH, SOUTH):                                                                    # the last 6 m are a crossing
    R.put("road-crossing", 54.0, y, 0, 0, "town_road")
    for q in (-1, 1): [R.put("pavement", x, y + q * 5.0, .12, 0, "town_pavement") for x in (52.2, 54.6)]; tile("pavement", 56.4, y + q * 5.0, P0, 0, .5)
for x, w in ((-25.6, .4), (17.8, .8), (26.2, 1.6)): tile("pavement", x, NORTH - 5.0, P0, 0, w / 2.4)
R.put("city-bus", -J - 2.2, -4, 0, 0, "things")
for x in (-40, -8, 8, 40): R.put("street-lamp", x, NORTH + 4.6, P, 180, "town")
for s in (-1, 1):
    for y in (-10, 12): R.put("street-lamp", s * (J - 4.6), y, P, 90 * s, "town")

# ---- houses along them. row() stands them side by side with their fronts on a line
def row(names, start, line, turn, gap=1.2):         # turn 0 faces -y, 180 faces +y, 90 faces +x, -90 faces -x. They follow each other along the line towards plus
    t = start
    for n in names.split():
        key = {"f": "flat-house", "t": "house-terrace", "c": "corner-flats", "a": "arched-house", "s": "shop-row", "b": "flats-block", "o": "office-block"}[n]
        w = SIZE[key][0]; m = t + w / 2; house(key, *((m, line) if turn in (0, 180) else (line, m)), turn, gap=gap); t += w + gap
house("mosque", 12.0, NORTH + 11.4, 0); slab(12.0, NORTH + 8.8, 18.2, 5.4, P - .009)
row("f a", -57.0, NORTH - 7.2, 180); row("f c", 26.9, NORTH - 7.2, 180, .3)                    # behind the hotel, on its own block
row("t", -8.4, -56.3, -90); row("a", -6.0, -28.6, 90); row("t", -11.5, 56.3, 90); row("f", -5.0, 28.6, -90)              # beside it, back to back
slab(-43.2, .8, 7.4, 21.6, P - .010); slab(42.9, -.2, 7.8, 14.6, P - .010)                      # the yards between them
row("c t f", -56.6, NORTH + 7.2, 0); row("s t", 22.5, NORTH + 7.2, 0)                          # across the street behind it
row("t f f t f f t", -56, 64, 0, 1.5); row("f t a f t f", -50, 84, 0, 6.0)                                 # further back
row("t f f t f f t", -56, SOUTH + 7.2, 0, 1.5); row("f t f a t f", -50, SOUTH - 7.2, 180, 4.0)     # two blocks down
row("t f a t f f", -54, ROAD - 34.0, 0, 4.0)
for s, t in ((1, -90), (-1, 90)):
    row("f t", ROAD + 8.0, s * (J + 7.2), t); row("t f", NORTH + 8.0, s * (J + 7.2), t); row("t f", ROAD - 40, s * (J + 7.2), t)
    row("f t f", ROAD + 8.0, s * (J + 28), t, 2.0); row("t f f", ROAD - 53.4, s * (J + 28), t, 2.0); row("f f", NORTH + 14, s * (J + 27), t, 5.0)

# ---- hills all round, far away
for i in range(8):
    t = math.radians(45 * i + 22.5); o = R.put("hill-range", 132 * math.sin(t), ROAD + 132 * math.cos(t), -.05, -math.degrees(t), "hills"); o.scale = ((-1) ** (i // 3) * 1.08, 1, (1.15, .75, 1.0, .62, .8, .55, .9, 1.25)[i])

finish_room(a, R, {
    "01_from_the_hotel": dict(eye=(-19, -17.5, 5.2), look=(2.5, -33.5, 2.2), lens=26),
    "02_crossing": dict(eye=(-10.6, -34.6, 1.8), look=(-1.5, -25.5, 1.3), lens=24),
    "03_shops": dict(eye=(1.5, -25.0, 1.8), look=(-8.2, -37, 2.9), lens=26),
    "04_bus_stop": dict(eye=(-12.2, -23.9, 1.74), look=(-20.0, -25.2, 1.75), lens=24),
    "05_sign_and_drive": dict(eye=(5.0, -29.5, 1.8), look=(12.2, -22.6, 2.1), lens=26),
    "06_from_above": dict(eye=(-38, 12, 34), look=(1, -32, 0), lens=30),
    "08_the_town": dict(eye=(62, -100, 58), look=(4, 2, 6), lens=30),
    "09_car_park": dict(eye=(-30, 36, 15), look=(2, 6, 1), lens=26),
    "07_along_the_road": dict(eye=(27, -28.0, 1.8), look=(-20, -30.3, 3.6), lens=28),
}, lamps=[], exposure=-.12, sky=.85, outside=True, max_mb=40)
