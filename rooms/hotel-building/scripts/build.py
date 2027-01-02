"""Hotel building, 26.4 m wide, 17.8 m deep and nine floors high, put together only from the items in this repo.
Its sections repeat, so a building can be made wider, deeper or higher. The front looks towards -Y and the ground is z = 0.
Run from the repo root: python3 rooms/hotel-building/scripts/build.py rooms/hotel-building"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from assemble import *
from courtyard import behind_the_hotel, outside
from rooftop import X1, Y0, machines, pavilion, tiles

a = args()
FL, N = 3.20, 8                                   # height of a floor, floors above the ground floor
X, Y = 13.2, 8.9                                  # half the width and half the depth
P, G = .80, 5.00                                  # height of the platform, top of the ground floor
TOP = G + N * FL
BACK = -Y + 2.40                                  # wall behind the covered walk; the ground floor starts here (see _shared/hotel.py)
R = Room("hotel-building", -X, X, -Y, Y, groups=("ground", "entrance", "front", "side_left", "side_right", "back", "roof", "car_park", "courtyard", "floor", "furniture", "pavilion", "pavilion_glass", "pavilion_top", "cameras", *OUT))
f = lambda n: G + (n - 1) * FL                    # the foot of floor n


def sec(key, x, y, z, turn, group, w, fit=1, flip=False, **k):
    """A wall section. Each one laps half a millimetre over the next, so no hairline shows between them. fit makes a row a little shorter."""
    o = R.put(key, x, y, z, turn, group, **k)
    o.scale.x = (fit + .001 / w) * (-1 if flip else 1)
    return o


def foot(x, y, turn, group, fit):
    """The stone foot of a wall. It goes down to the underside of the pavers, so the building does not float."""
    sec("granite-beam", x, y, -.061, turn, group, 2.4, fit).scale.z = .858 / .8


# ---- front: middle, then the same on both sides
sec("facade-sign-band", 0, -Y, f(1), 0, "front", 6.4)
for n in range(2, N + 1):
    sec("glass-curtain-wall", 0, -Y, f(n), 0, "front", 3.2)
    for s in (-1, 1): sec("facade-pilaster", s * 2.4, -Y, f(n), 0, "front", 1.6)
for s in (-1, 1):
    wing, bay, slim = s * 10.8, s * 5.2, s * 7.8
    sec("facade-slits", wing, -Y, f(1), 0, "front", 4.8)
    for n in range(3, 7): sec("facade-three-windows", wing, -Y, f(n), 0, "front", 4.8)
    sec("facade-slits-round", wing, -Y, f(7), 0, "front", 4.8)
    for n in (1, 2): sec("facade-window", bay, -Y, f(n), 0, "front", 4.0)
    sec("facade-strip", bay, -Y, f(3), 0, "front", 4.0)
    sec("facade-two-windows", bay, -Y, f(7), 0, "front", 4.0)
    for n in (2, 3, 7): sec("facade-canopy", bay, -Y, f(n) - .32, 0, "front", 4.0, .97, flip=s < 0)
    for n in range(1, N + 1):
        sec("facade-plain" if 4 <= n <= 6 else "facade-louvre", slim, -Y, f(n), 0, "front", 1.2)
        if 4 <= n <= 6: R.put("facade-lattice", slim, -Y, f(n), 0, "front")
    for n in range(3, 7): sec("facade-corner", s * (X - .005), -Y, f(n), 0, "front", 1, flip=s < 0)
    for n in range(3, 8):
        for x in (8.55, 11.25): sec("facade-ledge", s * x, -Y, f(n) - .24, 0, "front", 3.0, .9)
        sec("facade-ledge-corner", s * (X - .01), -Y, f(n) - .24, 0, "front", 1, flip=s < 0)

# ---- sides and back
SX, SN, SF = X - .01, 7, (2 * Y - .02) / 16.8     # the sides sit a centimetre in from the ends of the front; they are SN sections long
for n in range(1, N + 1):
    for i in range(SN):
        y = (-7.2 + 2.4 * i) * SF
        sec("facade-one-window", -SX, y, f(n), -90, "side_left", 2.4, SF); sec("facade-one-window", SX, y, f(n), 90, "side_right", 2.4, SF)
    x = X - .02                                   # the back wall from the left to the right as you look at it: [piece, how much of the wall it fills]
    side = [("facade-plain-narrow", .7347), ("facade-plain-shifted", 1.1053)], [("facade-plain", 1.26), ("facade-plain-shifted", 1.26)], [("facade-plain", 1.14), ("facade-plain-shifted", 1.14), ("facade-plain", 1.14)]
    win = [("facade-one-window", 2.40)]           # every bedroom has its window; the lifts and stairs in the middle have none
    row = side[0] + win + side[1] + win + side[2] + [("facade-louvre", 1.20)] + [("facade-plain-shifted", 1.14), ("facade-plain", 1.14), ("facade-plain-shifted", 1.14)] + win + side[1] + win + [("facade-plain", 1.1053), ("facade-plain-narrow", .7347)]
    for i, (key, w) in enumerate(row):
        own = {"facade-one-window": 2.4, "facade-plain-narrow": .8}.get(key, 1.2); sec(key, x - w / 2, Y, f(n), 180, "back", own, w / own); x -= w
    for s in (-1, 1): sec("facade-corner", s * (X - .005), Y, f(n), 180, "back", 1, flip=s > 0)
# lines that run round the building: they turn the corners with their own corner pieces
E = 8.60                                          # the straight part of a side goes from -E to E
for z in (f(1) - .24, f(3) - .06, f(7) - .06):
    for s, group in ((-1, "side_left"), (1, "side_right")):
        for i in range(SN): sec("facade-band", s * SX, (i - 3) * 2 * E / SN, z, 90 * s, group, 2.4, 2 * E / SN / 2.4)
        sec("facade-band-corner", s * SX, Y, z, 180, "back", 1, flip=s > 0)
        if z < f(2):                              # above the ground floor it runs on along the front; higher up it ends against the ledges
            sec("facade-band-corner", s * SX, -Y, z, 0, "front", 1, flip=s < 0)
            for i in range(4): sec("facade-band", s * (3.2 + (SX - 3.5) / 4 * (i + .5)), -Y, z, 0, "front", 2.4, (SX - 3.5) / 9.6)
    for i in range(11): sec("facade-band", (i - 5) * (2 * SX - .6) / 11, Y, z, 180, "back", 2.4, (2 * SX - .6) / 26.4)
z, F0 = TOP - .12, -Y + .84                       # the cornice stops with an end piece behind the corner towers of the front
for s, group in ((-1, "side_left"), (1, "side_right")):
    for i in range(SN): w = (E - F0) / SN; sec("facade-cornice", s * SX, F0 + w * (i + .5), z, 90 * s, group, 2.4, w / 2.4)
    sec("facade-cornice-corner", s * SX, Y, z, 180, "back", 1, flip=s > 0); sec("facade-cornice-end", s * SX, F0 - .30, z, 90 * s, group, 1, flip=s > 0)
for i in range(11): sec("facade-cornice", (i - 5) * (2 * SX - .6) / 11, Y, z, 180, "back", 2.4, (2 * SX - .6) / 26.4)
Z0, H = f(3) + .24, (f(7) - .06 - f(3) - .24) / 4  # upright things between two bands: four sections from the top of one to the foot of the other
for n in range(4):
    for s, group in ((-1, "side_left"), (1, "side_right")):
        for i in range(SN - 1): R.put("facade-fin", s * SX, (-6 + 2.4 * i) * SF, Z0 + H * n, 90 * s, group).scale.z = H / FL
        sec("facade-lattice", s * 2.31, Y, Z0 + H * n, 180, "back", 1.2, .95).scale.z = H / FL
D0, D1 = BACK + .01, Y - .01                      # the closed part of the ground floor, front to back
for s, group in ((-1, "side_left"), (1, "side_right")):
    q = (D1 - D0) / 14.4
    for i in range(6):
        y = D0 + 2.4 * q * (i + .5)
        foot(s * SX, y, 90 * s, group, q); sec("granite-beam", s * SX, y, 4.2, 90 * s, group, 2.4, q)
        if i in (1, 4): sec("shopfront-glass", s * SX, y, P, 90 * s, group, 2.4, q)
        elif i == (3 if s < 0 else 5):                # the doors for the people who work here: the staff's on the left, deliveries on the right
            sec("service-entrance", s * SX, y, P, 90 * s, group, 1.2, q, name="staff_entrance" if s < 0 else "supply_door")
            for e in (-1, 1): sec("granite-wall", s * SX, y + e * .9 * q, P, 90 * s, group, 1.2, q / 2)
            sec("service-steps", s * (SX + .06), y, 0, 90 * s, group, 2.66, flip=s > 0)
        else:
            for e in (-1, 1): sec("granite-wall", s * SX, y + e * .6 * q, P, 90 * s, group, 1.2, q)
    sec("granite-beam", s * SX, (D0 - Y + .04) / 2, 4.2, 90 * s, group, 2.4, (D0 + Y - .04) / 2.4)            # over the open end of the covered walk
    foot(s * SX, (D0 - Y + .04) / 2, 90 * s, group, (D0 + Y - .04) / 2.4)
for i in range(11):
    x = (-12 + 2.4 * i) * .9985
    foot(x, Y, 180, "back", .9985); sec("granite-beam", x, Y, 4.2, 180, "back", 2.4, .9985)
    if i % 2: sec("shopfront-glass", x, Y, P, 180, "back", 2.4, .9985)
    elif i != 6:                                  # there the way to the courtyard goes through
        for e in (-.6, .6): sec("granite-wall", x + e, Y, P, 180, "back", 1.2, .9985)
outside(R, P, Y)                                  # the courtyard behind the hotel

# ---- entrance: platform, columns, the wall behind them, steps
for i in range(11):
    x = (-12 + 2.4 * i) * .9985
    sec("granite-platform", x, -Y, 0, 0, "entrance", 2.4, .9985); sec("granite-beam", x, -Y, 4.2, 0, "entrance", 2.4, .9985)
    sec("arcade-soffit", (-12 + 2.4 * i) * 24.39 / 26.4, (BACK - Y + 1) / 2, 4.2, 0, "entrance", 2.4, 24.39 / 26.4)
for x in (-12.7, -7.7, -2.2, 2.2, 7.7, 12.7):
    R.put("granite-column", x, -Y + .5, P, 0, "entrance"); R.put("wall-lantern", x, -Y, P + 2.0, 0, "entrance")
R.put("sliding-entrance", 0, BACK, P, 0, "entrance", name="entrance_doors")
for s in (-1, 1):
    for x in (1.8, 7.8): sec("granite-wall", s * x, BACK, P, 0, "entrance", 1.2)
    for x in (3.6, 6.0, 9.6): sec("shopfront-glass", s * x, BACK - .05, P, 0, "entrance", 2.4)
    sec("shopfront-glass", s * 11.99, BACK - .05, P, 0, "entrance", 2.4, 2.38 / 2.4)
    for i in range(3): sec("entrance-steps", s * (1.2 + 2.4 * i), -Y, 0, 0, "entrance", 2.4)
    R.put("stone-ball-plinth", s * 7.55, -Y - .60, 0, 0, "entrance")
    R.put("planter", s * 1.95, BACK - .38, P, 0, "entrance")
    for x in (9.2, 11.2):
        if s * x != -9.2: sec("terrace-railing", s * x, -Y + .12, P, 0, "entrance", 2.4, 2 / 2.4)
    sec("terrace-railing", s * (X - .12), (BACK - Y + 1) / 2, P, 90, "entrance", 2.4, 1.36 / 2.4)
# the ramp, 1 in 12, for wheelchairs, prams and suitcases: up along the front to the left, round the landing and back to the platform beside the steps
T0, T1, W = -9.60, -8.10, 1.32; E = T0 - 4.80                      # the landing at the top runs from T0 to T1, both runs from T0 to E
R.put("granite-platform", (T0 + T1) / 2, -Y - W, 0, 0, "entrance").scale = (1.5 / 2.4, W / 2.4, 1)
R.put("ramp-run-high", E, -Y - W / 2, 0, -90, "entrance"); R.put("ramp-run", T0, -Y - 1.5 * W, 0, 90, "entrance"); R.put("ramp-landing", E, -Y - W, 0, 90, "entrance")
for y in (-Y - .03, -Y - W + .03): R.put("ramp-rail", E, y, .40, -90, "entrance")
for y in (-Y - W - .03, -Y - 2 * W + .03): R.put("ramp-rail", T0, y, 0, 90, "entrance")
R.put("ramp-rail-corner", E - 1.47, -Y - 2 * W + .03, .46, 0, "entrance")
R.put("ramp-rail-corner", E - 1.47, -Y - .03, .46, -90, "entrance").scale = (W / 1.5, 1.5 / W, 1)
sec("terrace-railing", (T0 + T1) / 2, -Y - W + .05, P, 0, "entrance", 2.4, 1.5 / 2.4); sec("terrace-railing", T1 - .05, -Y - W / 2, P, 90, "entrance", 2.4, 1.2 / 2.4)
sec("terrace-railing", T0 - .30, -Y + .12, P, 0, "entrance", 2.4, .6 / 2.4)
R.put("sign-access", -8.45, -Y - W, .46, 0, "entrance")
# a small lobby, so there is something to see through the glass doors
LB = BACK + .16
for x in (-1.2, 1.2):
    for y in (1.2, 3.6): R.put("floor-lobby", x, LB + y, P, 0, "entrance"); R.put("ceiling-room", x, LB + y, P + 2.7, 0, "entrance")
for x in (-1.8, -.6, .6, 1.8): R.put("wall-wood", x, LB + 4.8, P, 0, "entrance")
for s in (-1, 1):
    for y in (.6, 1.8, 3.0, 4.2): R.put("wall-wood", s * 2.4, LB + y, P, 90 * -s, "entrance")
R.put("reception-desk", 0, LB + 3.2, P, 0, "entrance")
R.light = True; behind_the_hotel(R, P); R.light = False       # the inside of the courtyard

# ---- roof
tiles(R, -13, 13, -8.7, Y0 - .002, TOP, "roof"); tiles(R, -1.6, 1.6, Y0 - .002, Y0 + .25, TOP, "roof")      # the sill under the terrace door
tiles(R, X1 + .002, 13, Y0 + .001, 8.7, TOP, "roof")      # not under the rooms of the roof floor: they have a floor of their own
pavilion(R, TOP); machines(R, TOP)
for i in range(SN):
    y = (-7.2 + 2.4 * i) * SF
    sec("roof-parapet", -SX, y, TOP, -90, "roof", 2.4, SF); sec("roof-parapet", SX, y, TOP, 90, "roof", 2.4, SF)
for i in range(11): sec("roof-parapet", (-12 + 2.4 * i) * .9985, Y, TOP, 180, "roof", 2.4, .9985)
for i in range(7): sec("roof-parapet", -7.2 + 2.4 * i, -Y, TOP, 0, "roof", 2.4)
R.put("facade-crown", 0, -Y, TOP - .62, 0, "roof")      # level with the parapet, so the terrace behind it keeps its view
for s in (-1, 1):
    for x in (9.2, 12.4): R.put("roof-floodlight", s * x, -Y + .13, f(7) + 8.1, 0, "roof")

# ---- ground
for i in range(14):
    for j in range(6): R.put("pavers", -15.6 + 2.4 * i, -Y - 1.2 - 2.4 * j, 0, 0, "ground")

# ---- power: behind the hotel, next to the courtyard, on a block of stone
for x in (-11.0, -8.3): R.put("granite-platform", x, Y + .27, -.65, 0, "ground").scale = (2.7 / 2.4, 1.5 / 2.4, 1)
R.put("generator", -10.72, Y + 1.02, .15, 180, "ground"); R.put("fuel-tank", -7.95, Y + 1.02, .15, 180, "ground")

# ---- cameras on the corners and by the doors
for s in (-1, 1):
    R.put("bullet-camera", s * 12.6, -Y, 4.35, 0, "cameras"); R.put("bullet-camera", s * X, Y - .9, 4.35, 90 * s, "cameras"); R.put("bullet-camera", s * 8.6, Y, 4.35, 180, "cameras")

# ---- car park: the shuttle waits with its door towards the hotel, and two parking places are on the other side
R.put("shuttle-van", 10.6, -Y - 5.4, 0, -90, "car_park")
for x in (-14.2, -11.5): R.put("wheel-stop", x, -Y - 3.9, 0, 0, "car_park")
R.put("parking-sign", -12.85, -Y - 3.0, 0, 0, "car_park")
for x in (-15.8, 15.8): R.put("street-lamp", x, -Y - 8.0, 0, 0, "car_park")
R.put("barrier-gate", 7.2, -Y - 13.4, 0, 0, "car_park")

finish_room(a, R, {
    "01_front_corner": dict(eye=(-34, -59, 9), look=(.4, -2, 16.4), lens=32),
    "02_front": dict(eye=(0, -73.7, 13.0), look=(0, 0, 16.6), lens=38),
    "03_entrance": dict(eye=(-6.5, -21.2, 2.0), look=(.4, -6.7, 3.6), lens=24),
    "04_covered_walk": dict(eye=(-11.6, -7.3, 2.45), look=(4, -7.4, 2.2), lens=20),
    "05_entrance_doors": dict(eye=(-1.3, -12.3, 1.9), look=(.1, -6.5, 2.2), lens=24),
    "06_top_floors": dict(eye=(-19, -30.7, 27), look=(-1.5, -6.7, 28.5), lens=44),
    "07_roof": dict(eye=(-25, -34, 53), look=(0, 0, 27), lens=34),
    "08_back_corner": dict(eye=(35, 57, 13), look=(0, 0, 16.2), lens=32),
    "09_other_side": dict(eye=(34, -58, 5), look=(-.4, -2, 16.6), lens=32),
    "10_car_park": dict(eye=(-3.5, -28.2, 3.4), look=(4.6, -12.2, 1.9), lens=24),
    "12_courtyard": dict(eye=(17, 41, 21), look=(.3, 14.5, 1.5), lens=34),
    "11_side_door": dict(eye=(-23.5, -4.5, 2.6), look=(-13.2, 3.2, 1.9), lens=28),
    "13_generator": dict(eye=(-15.5, 17.5, 2.6), look=(-9.3, 9.6, 1.1), lens=28),
    "14_roof_terrace": dict(eye=(-17, -22, 38), look=(-.5, -3.6, 28.6), lens=36),
    "16_ramp": dict(eye=(-5.6, -17.6, 3.3), look=(-11.9, -9.6, .7), lens=27),
    "15_machines_on_the_roof": dict(eye=(20, 17, 37.5), look=(8.2, 1.2, 31), lens=34),
}, lamps=[dict(loc=(0, LB + 2.0, P + 2.60), size=(3, 3), power=320)], exposure=-.42, sky=.85, outside=True, max_mb=40)
