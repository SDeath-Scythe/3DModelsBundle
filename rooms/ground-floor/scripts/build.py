"""Ground floor of the hotel: the entrance, the reception with its lounge and bar, the restaurant with its kitchen, the public toilets,
the front office, the laundry, the lifts, and the stairs and lift for the staff.
Put together only from light copies of the items in this repo. Its plan is in _shared/hotel.py, so it lines up with the floors above and with the building.
Run from the repo root: node _shared/tools/light_items.mjs, then python3 rooms/ground-floor/scripts/build.py rooms/ground-floor"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from layouts import *
from courtyard import behind_the_hotel, COURT_X, COURT_Y

a = args()
BAR = 1.0803                                                                # top of the bar
XL, XR, YF, XP = UNITS["U1"][0], UNITS["U4"][1], -6.44, 2.70                # ends of the building, inside of the glass front, end of the lobby
R = Room("ground-floor", XL, XR, YF, CW, light=True)


def ground(R):
    lobby(R, "G", up=GROUND_RISE, y0=CW + T / 2, side="right")
    staff_core(R, "G", "service_hall", service_hall, up=GROUND_RISE, laundry=True)
    # ---- reception and lounge
    with R.at("reception", 0, 0, 0, XL, XP, YF, CW):
        c0 = UNITS["C"][0]; X = (OFFICE_DOOR + .6 + c0) / 2; side = (c0 - OFFICE_DOOR - .6 - 2.4) / 2      # the desk stands between the office's door and the lifts
        R.zone(XL, c0, YF, CW)
        R.fit("back", doors_in(XL, OFFICE_DOOR + .6, [(STAFF_X["stairs"], DOOR), (STAFF_X["room"], DOOR), (OFFICE_DOOR, SMALL)]) + [(O, 1.2, side), (M, 2.4, 2.4), (O, 1.2, side)],
              half=True, skirting=range(6), ends=(True, False))
        R.piece("back", "skirting", c0 - .014, c0)
        staff_doors(R, "back"); R.door("back", "bathroom-door", OFFICE_DOOR); R.on("back", "sign-staff", OFFICE_DOOR + .62, 1.55)
        R.patch("floor-lobby", (2.4, 2.4), OFFICE_DOOR - .39, OFFICE_DOOR + .39, CW + UNDER, CW + T - UNDER, "floor_office_door")
        R.zone(XL, XP, YF, CW)
        R.fit("left", [*span(O, YF * -1 + CW)], ends=(False, True))
        R.fit("right", [*span(O, 2.44), (None, 0, 2.6), *span(O, 2.30)], half=True, ends=(False, False))
        for y, t in ((YF + 2.44, 180), (YF + 5.04, 0)): lining(R, XP + T / 2, y, t)
        R.cover("floor-lobby", (2.4, 2.4), "floor"); R.cover("ceiling-tray", (3.6, 3.6), "ceiling", R.h)
        for i in range(4): R.put("air-diffuser", XL + 3.81 * (i + .5), (YF + CW) / 2, R.h, 0, "ceiling")
        # the desk, in front of the marble between two walnut panels
        R.put("reception-desk", X, -.62)
        for i, x in enumerate((-.60, 0, .60)): R.on("back", "wall-clock", X + x, 1.95, pose={"hand_hour": (0, 90 * i, 0)})
        R.put("planter", (STAFF_X["stairs"] + STAFF_X["room"]) / 2, .45)
        R.on("back", "reception-sign", X, 2.24)
        reception_things(R, X, -.62)
        R.put("office-chair", X + .05, .22, 0, 0, pose={"swivel": (0, 0, 14)})
        # lounge
        R.put("rug", -7.15, -3.55); R.put("sofa", -7.15, -2.45, 0, 0); R.put("sofa", -7.15, -4.65, 0, 180); R.put("coffee-table", -7.15, -3.55)
        R.put("open-book", -7.40, -3.52, .4203, 20); R.put("bud-vase", -6.85, -3.60, .4203, 0)
        for x, t in ((-5.25, -90), (-9.05, 90)): R.put("tub-armchair", x, -3.55, 0, t)
        for x in (-4.6, -11.4): lounge_group(R, x, -5.55, 180)
        R.put("planter", -2.75, -5.95)
        R.put("newspaper-rack", -6.60, -5.9, 0, 180)
        # bar along the left wall
        bar(R, "left", XL, -2.60)
        # the middle of the hall
        R.put("rug", 0, -2.35); R.put("round-table", 0, -2.35, .014); R.put("bud-vase", 0, -2.35, .735)
        R.put("tea-trolley", XL + .45, -4.75, 0, 90)
        # people: a receptionist, a guest who has just arrived, one who waits and one with a phone
        R.put("person-receptionist", X - .48, .02); R.put("person-guest-arriving", X - .30, -1.62, 0, 172); R.put("suitcase", X - .66, -1.72, 0, 172)
        R.put("person-guest-dishdasha", 1.55, -1.75, 0, -52); R.put("person-guest-phone", -7.15 + .62, -2.45 - .105)
        # entrance
        R.put("luggage-cart", 2.05, -4.95, 0, 90)
        R.put("floor-bin", 1.45, -6.05)
        R.put("water-cooler", 2.46, -.55, 0, -90)
    # ---- restaurant
    with R.at("restaurant", 0, 0, 0, XP + T, XR, YF, CW):
        R.fit("left", [*span(W, 2.44), (None, 0, 2.6), *span(W, 2.30)], half=True, skirting=(0, 1, 3, 4), ends=(False, True))
        n = XR - XP - T
        R.fit("back", doors_in(XP + T, XR, [(KITCHEN_DOOR, DOOR)]), half=True, skirting=True, ends=(False, True))
        R.door("back", "swing-door", KITCHEN_DOOR); R.on("back", "sign-staff", KITCHEN_DOOR - .74, 1.55)
        R.patch("floor-lobby", (2.4, 2.4), KITCHEN_DOOR - .47, KITCHEN_DOOR + .47, CW + UNDER, CW + T - UNDER, "floor_kitchen_door")
        R.fit("right", span(O, CW - YF), ends=(False, True))
        R.cover("floor-lobby", (2.4, 2.4), "floor"); R.cover("ceiling-tray", (3.6, 3.6), "ceiling", R.h)
        R.patch("floor-lobby", (2.4, 2.4), XP + UNDER, XP + T - UNDER, YF + 2.44, YF + 5.04, "floor_way_in")
        for i in range(3): R.put("air-diffuser", R.x0 + n / 3 * (i + .5), (YF + CW) / 2, R.h, 0, "ceiling")
        buffet(R, 4.55, 6.97, -.25)
        for x, k in ((4.55, "art-dunes"), (6.97, "art-old-town")): R.art("back", k, x, 1.98)
        R.put("planter", 9.30, .42); R.put("planter", XR - .45, YF + .55)
        k = 0
        for x in (4.35, 6.70, 9.05, 11.40):
            for y in (-4.94, -2.42):
                if (x, y) == (11.40, -2.42): continue
                laid_table(R, x, y, k, k in (1, 2, 5)); k += 1
        R.put("person-waiter", 7.88, -1.42, 0, 12); R.put("person-guest-coffee", 6.70, -4.94 + .52)
        R.put("drinks-station", XR - .305, -1.75, 0, -90)
        R.put("coffee-machine", XR - .32, -1.34, .9003, -90); R.put("juice-dispenser", XR - .30, -2.00, .9003, -90)
    # ---- behind the back wall
    toilets_block(R, "U3", "left")
    for cell, f, u, y0, y1 in (("front_office", front_office, "U2", Y_IN, 3.60), ("laundry_room", laundry, "U2", 3.72, Y_OUT), ("kitchen", kitchen, "U4", Y_IN, Y_OUT)):
        with R.at(cell, 0, 0, 0, *UNITS[u], y0, y1): f(R)
    safety(R)


def glass_front(R, y=-6.44):
    """The glass of the ground floor, the same as on the building: the inside is on y."""
    with R.at("front", 0, 0, 0, -13.2, 13.2, y - .06, 0):
        R.put("sliding-entrance", 0, y - .06, 0, 0, "wall_front", name="entrance")
        for x in (-7.8, -1.8, 1.8, 7.8): R.put("granite-wall", x, y - .06, 0, 0, "wall_front")
        for x in (-11.99, -9.6, -6.0, -3.6, 3.6, 6.0, 9.6, 11.99): R.put("shopfront-glass", x, y - .06, 0, 0, "wall_front")
        # walnut boards where a wall stands behind the glass, and above the ceiling
        lining(R, XP + T / 2, y, 0, .18, group="wall_front")
        for x in (XL - .33, XR + .33): lining(R, x, y, 0, .66, group="wall_front")
        for i in range(12): lining(R, -13.2 + 2.2 * (i + .5), y, 0, 2.201, .70, 2.70, "wall_front")


if __name__ == "__main__":
    ground(R); behind_the_hotel(R); glass_front(R); see_through(R)
    C = ("ceiling", "wall_front")
    finish_room(a, R, {
        "01_overview": dict(eye=(-14, -21, 20), look=(-.2, .3, 0), lens=34, hide=C),
        "02_reception": dict(eye=(.9, -5.6, 1.6), look=(-4.9, .3, 1.15), lens=20),
        "03_lounge": dict(eye=(-2.2, -1.9, 1.6), look=(-10.5, -4.2, .8), lens=20),
        "04_restaurant": dict(eye=(3.3, -5.9, 1.6), look=(10.2, -.6, .9), lens=19),
        "05_to_the_lifts": dict(eye=(-.6, -5.9, 1.6), look=(.1, 3.3, 1.2), lens=22),
        "06_toilets_hall": dict(eye=(3.05, 1.3, 1.6), look=(7.4, 2.2, 1.1), lens=15),
        "07_front_office": dict(eye=(-3.05, 1.8, 1.6), look=(-7.0, 3.2, .8), lens=16),
        "08_laundry": dict(eye=(-7.35, 4.0, 1.6), look=(-3.9, 8.0, .8), lens=16),
        "09_service_hall": dict(eye=(-9.6, 1.3, 1.6), look=(-8.6, 6.4, 1.1), lens=16),
        "10_staff_stairs": dict(eye=(-10.3, 1.4, 1.6), look=(-11.8, 6.0, 1.3), lens=15),
        "11_kitchen": dict(eye=(12.2, 1.5, 1.6), look=(8.2, 8.0, 1.1), lens=16),
        "12_top_down": dict(eye=(0, 7.6, 52), look=(0, 7.61, 0), lens=42, hide=("ceiling",)),
        "14_way_to_the_courtyard": dict(eye=(2.35, 3.75, 1.6), look=(1.70, 9.0, 1.25), lens=20),
        "15_courtyard": dict(eye=(COURT_X + 3.6, COURT_Y - 4.45, 1.65), look=(COURT_X - 1.6, COURT_Y + 2.5, 1.35), lens=19),
        "13_entrance": dict(eye=(2.2, -15.5, 1.8), look=(-1.2, 0, 1.6), lens=24),
    }, lamps=[dict(loc=(XL + 3.81 * (i + .5), y, 2.62), size=(2.4, 1.4), power=70) for i in range(4) for y in (-4.6, -1.2)]
        + [dict(loc=(4.44 + 3.24 * i, y, 2.62), size=(2.2, 1.4), power=62) for i in range(3) for y in (-4.6, -1.2)]
        + [dict(loc=(x, y, 2.62), size=(w, d), power=p) for x, y, w, d, p in ((5.2, 1.8, 3.6, .8, 45), (3.99, 5.1, 1.2, 3, 45), (6.45, 5.1, 1.2, 3, 45), (-5.2, 2.3, 3, 1.2, 60), (-5.2, 5.9, 3, 2.4, 80),
                                                                               (-8.83, 3.7, 1.2, 3.6, 55), (10.1, 3.0, 3, 2, 80), (10.1, 6.3, 3, 2, 80))]
        + [dict(loc=(x, 2.1, 2.60), size=(1.4, 1.2), power=26) for x in (-1.35, 1.35)]
        + [dict(loc=(1.8, 4.6, 3.8), size=(.8, 1.2), power=40), dict(loc=(1.8, 7.09, 3.8), size=(1.0, 1.4), power=60), dict(loc=(-11.29, 2.6, 3.8), size=(1.6, 1.8), power=90)]
        + [dict(loc=(x, y, 2.20), size=(.8, .8), power=9) for x, y in [(x, 4.2) for x in LIFTS] + [(-8.83, 7.3)]]
        + [dict(loc=(COURT_X, COURT_Y, 9), size=(10, 10), power=2600)] + [dict(loc=(COURT_X + x, COURT_Y + y, 3.4), size=(a, b), power=60) for x, y, a, b in ((-5.4, 0, 1, 9), (5.4, 0, 1, 9), (0, -5.4, 9, 1), (0, 5.4, 9, 1))],
        exposure=.05, sky=1.0, max_mb=32)
