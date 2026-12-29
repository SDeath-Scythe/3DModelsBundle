"""Ground floor of the hotel: the entrance, the reception with its lounge and bar, the restaurant, the public toilets, the lifts and the stairs.
Put together only from light copies of the items in this repo. Its plan is in _shared/hotel.py, so it lines up with the floors above and with the building.
Run from the repo root: node _shared/tools/light_items.mjs, then python3 rooms/ground-floor/scripts/build.py rooms/ground-floor"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from layouts import *

a = args()
BAR = 1.0803                                                                # top of the bar
XL, XR, YF, XP = UNITS["U1"][0], UNITS["U4"][1], -6.44, 2.70                # ends of the building, inside of the glass front, end of the lobby
R = Room("ground-floor", XL, XR, YF, CW, light=True)


def ground(R):
    lobby(R, "G", up=GROUND_RISE, y0=CW + T / 2)
    # ---- reception and lounge
    with R.at("reception", 0, 0, 0, XL, XP, YF, CW):
        u1, u2 = UNITS["U1"], UNITS["U2"]
        R.zone(XL, UNITS["C"][0], YF, CW)
        dm = (DN, 1.2, 1.17)
        R.fit("back", [(W, 1.2, .585), dm, (W, 1.2, .585), (W, 1.2, .12), (W, 1.2, .585), dm, (W, 1.2, .585), (O, 1.2, 1.32), (M, 2.4, 2.4), (O, 1.2, 1.32)],
              half=True, skirting=range(7), ends=(True, False))
        R.piece("back", "skirting", XP * -1 - .014, -XP)
        for x, k in ((-11.37, "men"), (-8.91, "women")):
            R.door("back", "bathroom-door", x, inside=False); R.on("back", "sign-" + k, x + .78, 1.62)
        R.zone(XL, XP, YF, CW)
        R.fit("left", [*span(O, YF * -1 + CW)], ends=(False, True))
        R.fit("right", [*span(O, 2.44), (None, 0, 2.6), *span(O, 2.30)], half=True, ends=(False, False))
        for y, t in ((YF + 2.44, 180), (YF + 5.04, 0)): lining(R, XP + T / 2, y, t)
        R.cover("floor-lobby", (2.4, 2.4), "floor"); R.cover("ceiling-tray", (3.6, 3.6), "ceiling", R.h)
        for i in range(4): R.put("air-diffuser", XL + 3.81 * (i + .5), (YF + CW) / 2, R.h, 0, "ceiling")
        # the desk, in front of the marble between two walnut panels
        X = -5.22
        R.put("reception-desk", X, -.62)
        for i, x in enumerate((-.60, 0, .60)): R.on("back", "wall-clock", X + x, 1.95, pose={"hand_hour": (0, 90 * i, 0)})
        R.put("planter", X - 2.12, .42)
        R.put("telephone", X + .62, -.44, .7603, 180); R.put("notepad", X + .28, -.42, .7603, 168)
        R.put("office-chair", X + .05, .22, 0, 180, pose={"swivel": (0, 0, 14)})
        # lounge
        R.put("rug", -7.15, -3.55); R.put("sofa", -7.15, -2.45, 0, 0); R.put("sofa", -7.15, -4.65, 0, 180); R.put("coffee-table", -7.15, -3.55)
        R.put("open-book", -7.40, -3.52, .4203, 20); R.put("bud-vase", -6.85, -3.60, .4203, 0)
        for x, t in ((-5.25, -90), (-9.05, 90)): R.put("tub-armchair", x, -3.55, 0, t)
        for x in (-4.6, -11.4): lounge_group(R, x, -5.55, 180)
        R.put("planter", -2.75, -5.95); R.put("planter", XL + .45, .42)
        R.put("newspaper-rack", -6.60, -5.9, 0, 180)
        # bar along the left wall
        R.put("bar-counter", XL + 1.25, -2.60, 0, 90)
        for y in (-3.35, -2.60, -1.85): R.put("bar-stool", XL + 2.0, y, 0, -90)
        R.on("left", "canvas-art", -2.60, 1.45)
        R.put("coffee-machine", XL + 1.27, -1.72, BAR, 90)
        for i in range(4): R.put("cup-and-saucer", XL + 1.18 + .17 * (i % 2), -2.10 - .17 * (i // 2), BAR, 90 + 35 * i)
        # the middle of the hall
        R.put("rug", 0, -2.35); R.put("round-table", 0, -2.35, .014); R.put("bud-vase", 0, -2.35, .735)
        R.put("tea-trolley", XL + .45, -4.35, 0, 90)
        # entrance
        R.put("luggage-cart", 2.05, -4.95, 0, 90)
        R.put("floor-bin", 1.45, -6.05)
        R.put("water-cooler", 2.46, -.55, 0, -90)
    # ---- restaurant
    with R.at("restaurant", 0, 0, 0, XP + T, XR, YF, CW):
        R.fit("left", [*span(W, 2.44), (None, 0, 2.6), *span(W, 2.30)], half=True, skirting=(0, 1, 3, 4), ends=(False, True))
        n = XR - XP - T
        R.fit("back", [*span(W, n - 1.2 - .6), (DN, 1.2, 1.2), (W, 1.2, .6)], half=True, skirting=True, ends=(False, True))
        R.door("back", "bathroom-door", XR - 1.2)          # to the kitchen, for the staff
        R.patch("floor-lobby", (2.4, 2.4), XR - 1.2 - .39, XR - 1.2 + .39, CW + UNDER, CW + T, "floor_staff_door")
        R.fit("right", span(O, CW - YF), ends=(False, True))
        R.cover("floor-lobby", (2.4, 2.4), "floor"); R.cover("ceiling-tray", (3.6, 3.6), "ceiling", R.h)
        R.patch("floor-lobby", (2.4, 2.4), XP + UNDER, XP + T - UNDER, YF + 2.44, YF + 5.04, "floor_way_in")
        for i in range(3): R.put("air-diffuser", R.x0 + n / 3 * (i + .5), (YF + CW) / 2, R.h, 0, "ceiling")
        for x in (4.55, 6.97): R.put("buffet-counter", x, -.25)
        for x in (4.55, 6.97): R.on("back", "canvas-art", x, 1.62)
        R.put("planter", 9.15, .42); R.put("planter", XR - .45, YF + .55)
        k = 0
        for x in (4.35, 6.70, 9.05, 11.40):
            for y in (-4.94, -2.42):
                if (x, y) == (11.40, -2.42): continue
                laid_table(R, x, y, k); k += 1
        R.put("drinks-station", XR - .305, -1.75, 0, -90)
        R.put("coffee-machine", XR - .32, -1.34, .9003, -90); R.put("juice-dispenser", XR - .30, -2.00, .9003, -90)
    # ---- public toilets
    yb = 5.80
    for cell, x0, x1, men in (("toilet_men", XL, -10.20, True), ("toilet_women", -10.08, UNITS["U1"][1], False)):
        with R.at(cell, 0, 0, 0, x0, x1, Y_IN, yb):
            R.fit("front", [(TL, 1.2, .585), (TD, 1.2, 1.17), (TL, 1.2, .585)], half=True)
            for s in ("left", "right"): R.fit(s, span(TL, yb - Y_IN), half=True if (s == "right") == men else False)
            R.fit("back", span(TL, x1 - x0))
            R.cover("floor-lobby", (2.4, 2.4), "floor"); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h)
            R.patch("floor-lobby", (2.4, 2.4), (x0 + x1) / 2 - .39, (x0 + x1) / 2 + .39, CW + UNDER, Y_IN - UNDER, "floor_door")
            toilets(R, men)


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
    ground(R); glass_front(R); see_through(R)
    C = ("ceiling", "wall_front")
    finish_room(a, R, {
        "01_overview": dict(eye=(-13, -19, 17), look=(-.3, -.6, 0), lens=33, hide=C),
        "02_reception": dict(eye=(.9, -5.6, 1.6), look=(-5.4, .3, 1.15), lens=20),
        "03_lounge": dict(eye=(-2.2, -1.9, 1.6), look=(-10.5, -4.2, .8), lens=20),
        "04_restaurant": dict(eye=(3.3, -1.3, 1.6), look=(9.6, -4.4, .8), lens=19),
        "05_to_the_lifts": dict(eye=(-.6, -5.9, 1.6), look=(.1, 3.3, 1.2), lens=22),
        "06_toilets": dict(eye=(-11.37, 1.35, 1.6), look=(-11.3, 5.6, 1.0), lens=15),
        "07_top_down": dict(eye=(0, .9, 34), look=(0, .91, 0), lens=42, hide=("ceiling",)),
        "08_entrance": dict(eye=(2.2, -15.5, 1.8), look=(-1.2, 0, 1.6), lens=24),
        "09_toilets_women": dict(eye=(-8.75, 4.1, 1.6), look=(-8.3, 1.0, 1.0), lens=15),
    }, lamps=[dict(loc=(XL + 3.81 * (i + .5), y, 2.62), size=(2.4, 1.4), power=70) for i in range(4) for y in (-4.6, -1.2)]
        + [dict(loc=(4.44 + 3.24 * i, y, 2.62), size=(2.2, 1.4), power=62) for i in range(3) for y in (-4.6, -1.2)]
        + [dict(loc=(x, 3.2, 2.62), size=(1.2, 3), power=45) for x in (-11.37, -8.91)] + [dict(loc=(x, 2.1, 2.60), size=(1.4, 1.2), power=26) for x in (-1.35, 1.35)]
        + [dict(loc=(1.8, 4.6, 3.8), size=(.8, 1.2), power=40), dict(loc=(1.8, 7.09, 3.8), size=(1.0, 1.4), power=60)] + [dict(loc=(x, 4.2, 2.20), size=(.8, .8), power=9) for x in LIFTS],
        exposure=.05, sky=1.0)
