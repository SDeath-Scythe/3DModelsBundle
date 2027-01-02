"""The restaurant, put together by its blueprint (restaurant/blueprint/plan.py): the ground floor with its terrace, hall and courtyard, the upper floor and the roof deck.
Each function places one floor into a Room, every room in a cell of its own. The room scripts and the walkthrough both use these, so they always agree."""
import os, random, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "restaurant", "blueprint"))
from assemble import *
from plan import *

H, LOW = WALL, 2.70                                                 # height of the rooms, and of the kitchen, the toilets and the stair house
LIME, RIB, NICHE, WIN, DOOR, WAY, PORT, GARDEN = ("limewash-wall", "ribbed-wall", "niche-wall", "arched-window-wall", "arched-door-wall", "open-doorway-wall", "porthole-wall", "garden-wall")
O = None
FACE = dict(l=90, r=-90, t=0, b=180)                               # a seat on the left, right, top or bottom side of a table looks at the table
STEP_AT = (FRONT + (-4.80), 6.0)                                   # the steps come up to the terrace at x = 6.0


# the light of every room is worked out in its own box: (x0, x1, y0, y1, height, under the open sky)
ZONES = {
    "ground": dict(terrace=(-8.4, 8.4, -4.8, 0, H, True), lounge=(X0, X1, .25, MID, H, False), hall=(HALL[0], HALL[1], 8.52, BACK, H, False), courtyard=(COURT[0], COURT[1], 8.52, BACK, 4.2, True),
                   stairs=(3.0, 8.4, 8.52, 11.02, RISE, False), kitchen=(3.0, 8.4, 11.14, 14.90, LOW, False), wash=(3.0, 8.4, 15.02, 16.38, LOW, False), wc1=(3.0, 5.64, 16.50, BACK, LOW, False), wc2=(5.76, 8.4, 16.50, BACK, LOW, False)),
    "upper": dict(upper_lounge=(X0, X1, -2.20, MID, H, False), private_room=(X0, -3.60, 3.06, MID, H, False), stairs=(3.0, 8.4, 8.52, 11.02, RISE, False)),
    "roof": dict(roof_deck=(X0, X1, OVER, MID, 3.0, True), stairs=(3.0, 8.4, 8.52, 11.02, LOW, False)),
}


def run(key, w, own=2.40):
    """Sections of about their own width over a length of wall."""
    n = max(1, round(w / own)); return [(key, own, w / n)] * n


def mixed(R, side, pieces, **k):
    """A wall that two rooms share. Plain sections are half a wall thick and the next room has the other half. Sections with a door, a window or a
    passage stand in the wall as a whole, from one side only, so their doors can turn: write those as (key, own, width, "whole")."""
    R.fit(side, [(O, 0, p[2]) if len(p) > 3 else p for p in pieces], half=True, **k)
    R.fit(side, [p[:3] if len(p) > 3 else (O, 0, p[2]) for p in pieces], **k)


def backing(R, side, a, b):
    """Plaster behind the round windows of a wall that has the street side of the building behind it."""
    for k in range(round((b - a) / 2.4)):
        o = R.on(side, LIME, a + 2.4 * (k + .5), out=-.175); o.scale.y = .1


def low(h, own=WALL):
    """What fit() wants as height for sections that are not 2.70 m themselves."""
    return 2.70 * h / own


# ---- tables
def near(x, y, turn, u, v):
    """A point u to the right of and v behind (x, y) for somebody whose front is turned by `turn`."""
    a = math.radians(turn); return x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)


FOOD = ("french-toast", "turkish-eggs", "chocolate-fondant", "corn-ribs", "pasta-dish", "loaded-fries", "eggs-benedict")
DRINK = ("orange-juice", "latte", "iced-coffee")
TOPS = {"three-post-table": .742, "ribbed-drum-table": .742, "plank-table": .742, "slatted-table": .740}      # the other tables are .745 high
on_top = lambda key: TOPS.get(key, .745) + .0005


def cover_for(R, x, y, z, turn, rnd, in_=.19, kind="eat"):
    """What stands in front of one guest: (x, y) is the edge of the table at the seat, turn the way the guest looks."""
    at = lambda u, v: near(x, y, turn, u, -v)                       # v = metres in from the edge
    if kind == "eat":
        R.put(rnd.choice(FOOD), *at(0, in_), z, turn + rnd.choice((-20, 0, 25))); R.put("napkin-cutlery", *at(-.21, in_ - .02), z, turn + 90)
        R.put(rnd.choice(DRINK), *at(.19, in_ + .13), z, rnd.uniform(0, 360))
    elif kind == "guest":                                            # somebody sits here, with the hands on the table
        R.put("ribbed-glass", *at(.22, in_ + .14), z, 0)
    elif kind == "drink":
        R.put(rnd.choice(DRINK), *at(.06, in_ + .02), z, rnd.uniform(0, 360))
    elif kind == "laid":
        R.put("speckled-plate", *at(0, in_), z, 0); R.put("napkin-cutlery", *at(-.20, in_ - .02), z, turn + 90); R.put("ribbed-glass", *at(.17, in_ + .13), z, 0)


def table(R, key, x, y, chair, seats="lr", half=.40, turn=0, gap=.30, kind="laid", middle="bud-vase", seed=0, guests=(), skip=()):
    """A table with its chairs and what stands on it. seats: letters l r t b, or (side, offset along the edge) pairs; half = from the middle to the edge, or (x, y).
    kind: what stands there, one for all seats or one for each. guests = the seats that are taken."""
    rnd = random.Random(seed or int(abs(x * 131 + y * 17) * 10)); hx, hy = half if isinstance(half, tuple) else (half, half)
    R.put(key, x, y, 0, turn); z = on_top(key)
    for i, s in enumerate(seats):
        side, off = s if isinstance(s, tuple) else (s, 0)
        ex, ey = {"l": (x - hx, y + off), "r": (x + hx, y + off), "t": (x + off, y + hy), "b": (x + off, y - hy)}[side]; t = FACE[side]
        cx, cy = near(ex, ey, t, 0, gap)
        if chair and i not in skip: R.put(chair, cx, cy, 0, t + (rnd.uniform(-5, 5) if i not in guests else 0))
        if kind: cover_for(R, ex, ey, z, t, rnd, kind="guest" if i in guests else kind[i] if isinstance(kind, tuple) else kind)
    if middle: R.put(middle, x, y, z, rnd.uniform(0, 90) if middle != "qr-stand" else 0)


# ---- the ground floor
def terrace(R):
    with R.at("terrace", 0, 0, 0, TERRACE[0], TERRACE[2], TERRACE[1], TERRACE[3]):
        x0, x1, y0 = TERRACE[0], TERRACE[2], TERRACE[1]
        R.cover("terrace-tiles", (2.4, 2.4), "floor")
        # a low white wall round it, open at the steps
        terrace_walls(R)
        for i in range(4): R.put("grass-trough", -6.72 + 3.08 * i, y0 + .70)
        for x in (-7.2, -4.2, -1.2, 1.8):
            R.put("rattan-sofa", x, -.95); R.put("slatted-table", x, -1.95); R.put("rattan-lounge-chair", x, -2.92, 0, 180)
            R.put("cordless-lamp" if x in (-7.2, -1.2) else "napkin-holder", x, -1.95, .7405, 20)
        for i, x in enumerate((-5.7, -2.7, .3)): table(R, "white-leg-table", x, -2.35, "rope-chair", "tb", kind=("drink", "eat") if i == 1 else "drink", middle="napkin-holder", guests=(0,) if i == 1 else ())
        table(R, "white-leg-table", 3.55, -1.3, "rope-chair", "tb", kind="drink", middle="cordless-lamp")
        R.put("person-guest-coffee", -2.7, -2.35 + .40 + .28, 0, 0)
        R.put("menu-lectern", 7.75, -3.9, 0, 0); R.put("monstera-pot", 7.75, -.75, 0, 40)
        for x in (4.55, 7.45): R.put("ground-uplight", x, -.35, .0)
        R.put("person-guest-dishdasha", 7.15, -2.6, 0, 60)


def steps(R):
    """Four steps from the pavement to the terrace. The pavement is at z = -.60."""
    for i in range(4):
        for j in range(i + 1):                                        # each step stands on blocks of the same kind, so the sides are closed
            for k in range(2): R.put("terrace-step", 5.4 + 1.2 * k, TERRACE[1] - .30 * (3 - i), R.lift + STREET + .15 * j, 0, "floor")


def terrace_walls(R, z=0):
    """The low walls round the terrace, open where the three steps come up. In the walkthrough they belong to the outside."""
    x0, y0, x1, _ = TERRACE
    for a, b in ((x0, 4.8), (7.2, x1)):
        n = round((b - a) / 1.2)
        for i in range(n): R.put("terrace-wall", a + 1.2 * (i + .5), y0, z, 0, "wall_front")
    for x, t, g in ((x0, -90, "wall_left"), (x1, 90, "wall_right")):
        for i in range(4): R.put("terrace-wall", x, y0 + 1.2 * (i + .5), z, t, g).scale.x = 1.001


def doorway(R, way, mid, wall, width, name):
    """The bit of floor in a doorway, from the floor of one room to the floor of the next. way: "x" for a wall that runs along x. wall: where it starts."""
    a, b = mid - width / 2, mid + width / 2; c, d = wall + UNDER, wall + T - UNDER
    R.patch("concrete-floor", (4.2, 4.2), *((a, b, c, d) if way == "x" else (c, d, a, b)), "floor_way_" + name)


def ground_front(R):
    """The glass front of the lounge. The street is at negative y."""
    with R.at("front", 0, 0, 0, X0, X1, 0, .25):
        W = "wall_front"
        R.put("diamond-panel", -7.8, 0, 0, 0, W); R.put("shop-window-dark", -6.0, 0, 0, 0, W)
        for i in range(3): R.put("folding-glass", -3.2 + 3.2 * i, 0, 0, 0, W)
        R.put("entrance-pull-doors", 6.0, 0, 0, 0, W, name="entrance"); R.put("diamond-panel", 7.8, 0, 0, 0, W)


def counter(R):
    """The counter with the cakes, and the shelves behind it on the ribbed wall."""
    y, top = 6.00, 1.0505; R.put("order-counter-end", 5.46, y + .35); R.put("order-counter", 6.06, y); R.put("cake-case", 7.26, y)
    o = R.put("order-counter", 8.13, y); o.scale.x = .45
    R.put("order-counter", 5.09, y + .65, 0, -90).scale.x = .5                          # short, so that the staff can walk in behind it
    R.put("bar-till", 5.98, y + .05, top, 180); R.put("card-reader", 5.66, y - .18, top, 0); R.put("qr-stand", 6.36, y - .20, top, 8); R.put("bill-tray", 6.25, y + .10, top, 20); R.put("drink-menu", 5.20, y - .05, top, -35)
    R.put("dried-stems-vase", 5.05, y + .68, top, 30)
    w = lambda k, s, z, out=.19, t=0: R.put(k, s, MID - out, z, t)
    R.on("back", "back-bar", 6.90); R.on("back", "bottle-fridge", 5.34)
    R.put("coffee-machine", 8.13, y + .03, top, 180)                  # the tall machines need the space over them: not under the shelf
    R.on("right", "bottle-fridge", 7.28); R.put("blender", 8.14, 7.14, .8405, -75); R.put("citrus-press", 8.14, 7.42, .8405, -90)
    for s, k in ((6.05, "cup-stack"), (6.62, "stoneware-jug"), (7.05, "cup-stack"), (7.50, "glass-teapot")): w(k, s, .9203, .20)
    for i, k in enumerate(("syrup-bottles", "cup-stack", "syrup-bottles", "stoneware-jug", "syrup-bottles")): w(k, 5.98 + .46 * i, 1.3203, .16)
    for i in range(5): w("tumbler-glass", 5.90 + .12 * i, 1.7203, .15)
    for i, k in enumerate(("glass-teapot", "stoneware-jug", "glass-teapot")): w(k, 6.80 + .34 * i, 1.7203, .16, 20 * i)
    for i in range(2): w("speckled-cup", 7.85, .9203, .12 + .09 * i)
    w("juice-dispenser", 5.34, .8405, .27)
    R.put("person-guest-abaya", 6.02, y - .78, 0, 180)


def ducts(R, y, x0, x1, outlets):
    n = round((x1 - x0) / 2.4)
    for i in range(n): o = R.put("round-duct", x0 + (x1 - x0) * (i + .5) / n, y, R.h, 0, "ceiling"); o.scale.x = (x1 - x0) / n / 2.4
    for x, y1 in outlets: R.put("duct-outlet", x, y1, R.h, 0, "ceiling")


def lounge(R):
    with R.at("lounge", 0, 0, 0, X0, X1, FRONT, MID):
        # walls: the niches with their bench on the left, the counter in the corner on the right
        R.zone(X0, X1, .25, MID)
        R.fit("left", [(LIME, 2.4, .35), *run(NICHE, 7.2), (LIME, 2.4, .60)], ends=(False, True))
        R.fit("right", [*run(LIME, 4.55), *run(PORT, 2.4), (LIME, 2.4, 1.20)], ends=(False, True)); backing(R, "right", 4.80, 7.20)
        mixed(R, "back", [(LIME, 2.4, 1.2), (WAY, 2.4, 2.4, 1), (LIME, 2.4, 1.3), (WIN, 2.4, 2.0, 1), (DOOR, 2.4, 2.4, 1), (LIME, 2.4, 1.65), (WAY, 2.4, 2.4, 1), *run(RIB, 3.45)])
        R.zone(X0, X1, 0, MID)
        R.cover("concrete-floor", (4.2, 4.2), "floor")
        doorway(R, "x", -6.0, MID, 1.26, "hall"); doorway(R, "x", -.30, MID, 2.0, "courtyard"); doorway(R, "x", 3.75, MID, 1.26, "stairs")
        R.zone(X0, X1, .25, MID); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h)
        ducts(R, 4.95, X0, X1, [(-3.25, 3.86), (.2, 3.86)])
        for x in (-2.9, 2.9): R.put("plaster-column", x, 3.0, 0, 0, "wall_back")
        # the bench in the niches with five small tables
        for i in range(5): R.on("left", "niche-bench", 1.80 + 1.20 * i, out=.0)
        R.on("left", "niche-bench-end", 7.20); R.on("left", "niche-bench-end", 1.20).scale.x = -1
        for i, y in enumerate((1.25, 2.70, 4.15, 5.60, 7.0)):
            table(R, "pedestal-table", -7.30, y, "doughnut-chair", "r", half=.35, kind="eat" if i in (1, 3) else "laid", middle="bud-vase" if i % 2 else "cordless-lamp")
            cover_for(R, -7.65, y, on_top("pedestal-table"), 90, random.Random(i), kind="guest" if i == 1 else "eat" if i == 3 else "drink")
        R.put("person-guest-phone", -7.95, 2.70, 0, 90)
        for i, y in enumerate((1.6, 4.1, 6.5)): table(R, ("ribbed-drum-table", "three-post-table", "ribbed-drum-table")[i], -4.6, y, ("low-back-chair", "curved-oak-chair", "low-back-chair")[i], "lrtb", half=(.45, .50, .45)[i], kind=("laid", "eat", "laid")[i], middle=("dried-stems-vase", "bud-vase", "cordless-lamp")[i])
        for i, x in enumerate((-1.55, 1.0, 4.0)): table(R, "acrylic-table", x, 1.55, "roll-back-chair", "lr", gap=.36, kind=("drink", "laid", "eat")[i], middle="napkin-holder")
        table(R, "cloud-table", -1.9, 4.15, "curved-oak-chair", [("b", -.38), ("b", .38), ("t", -.38), ("t", .38)], half=(.78, .46), kind="eat", middle="dried-stems-vase")
        R.put("round-rug", 1.35, 4.15); R.put("pedestal-table", 1.35, 4.15, .012); R.put("bud-vase", 1.35, 4.15, .7575); R.put("latte", 1.18, 4.28, .7575); R.put("latte", 1.52, 4.0, .7575, 190)
        for x, t in ((.42, 90), (2.28, -90)): R.put("bubble-chair", x, 4.15, .012, t)
        R.put("high-chair", -3.35, 1.0, 0, -140)
        counter(R)
        for y in (1.25, 4.15, 7.0): R.put("marble-globe-lamp", -7.30, y, R.h, 0, "ceiling")
        for y in (1.6, 4.1, 6.5): R.put("dome-lamp", -4.6, y, R.h, 0, "ceiling") if y != 4.1 else R.put("leaf-lamp", -4.6, y - .55, R.h, 90, "ceiling")
        R.put("paper-lantern", -1.9, 3.75, R.h, 0, "ceiling"); R.put("paper-lantern", 1.35, 3.75, R.h, 0, "ceiling")
        for x in (5.5, 6.4, 7.3): R.put("dome-lamp", x, 5.95, R.h, 0, "ceiling")
        R.put("monstera-pot", 1.75, 7.72, 0, 20); R.on("right", "arch-floor-mirror", 2.55); R.put("monstera-pot", 7.72, .95, 0, 70)
        R.put("person-waiter", -.35, 6.4, 0, -65)
        for x in (-4.15, 1.75): R.on("back", "wall-speaker", x, 3.1)
        R.on("front", "exit-sign-door", 6.0, 3.06, .25); R.on("back", "light-switch", 2.38, 1.10); R.on("right", "fire-extinguisher", 3.55, .55); R.on("right", "wall-grille", 1.3, 3.3); R.on("right", "wall-grille", 3.7, 3.3)
        for x in (-6.0, 1.2): R.put("smoke-detector", x, 2.55, R.h, 0, "ceiling")
        R.put("dome-camera", 8.0, .75, R.h, 0, "ceiling")


def hall(R):
    with R.at("hall", 0, 0, 0, HALL[0], HALL[1], 8.52, BACK):
        R.fit("left", [*run(RIB, 2.4), *run(PORT, 4.8), *run(RIB, 2.4)]); R.fit("back", run(LIME, 4.8)); backing(R, "left", 10.92, 15.72)
        mixed(R, "front", [(LIME, 2.4, 1.2), (O, 0, 2.4), (LIME, 2.4, 1.2)])
        mixed(R, "right", [(LIME, 2.4, 2.34), (WIN, 2.4, 2.34, 1), (DOOR, 2.4, 2.4, 1), (WIN, 2.4, 2.52, 1)])
        R.cover("concrete-floor", (4.2, 4.2), "floor"); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h)
        doorway(R, "y", 14.40, HALL[1], 2.0, "hall_side")
        # the long table in the middle: two, and a third top a millimetre lower that fills the round ends between them
        r = random.Random(3); z = on_top("long-table"); first = 12.15
        R.put("long-table", -6.35, 13.95, -.001, 90, leave=[f"{a}_{n}_{b}" for a in ("drum", "drum_foot") for n in (1, 2, 3) for b in ("back", "front")])
        for i, y in enumerate((first, first + 3.60)):
            R.put("long-table", -6.35, y, 0, 90)
            for j in range(4):
                for side in "lr":
                    ex = -6.35 + (-.50 if side == "l" else .50); cy = y - 1.26 + .84 * j; cx, _ = near(ex, cy, FACE[side], 0, .27); guest = (i, j, side) == (0, 1, "l")
                    R.put("wishbone-chair", cx, cy, 0, FACE[side] + (0 if guest else r.uniform(-4, 4))); cover_for(R, ex, cy, z, FACE[side], r, kind="guest" if guest else "eat" if (i, side) == (0, "l") or j == 2 else "laid")
            for d, k in ((-.84, "stoneware-jug"), (0, "dried-stems-vase"), (.42, "chip-pail"), (.84, "serving-board")): R.put(k, -6.35, y + d, z, 30)
            for d in (-1.0, 1.0): R.put("paper-lantern", -6.35, y + d, R.h, 0, "ceiling")
        R.put("person-guest-coffee", -6.35 - .50 - .20, first - 1.26 + .84, 0, 90)
        R.on("left", "service-station", 9.75)
        y = 9.75; R.on("right", "wall-table", y)                      # a small table against the courtyard's wall, and one for two at the end
        for s, t in ((-.72, 180), (.72, 0)): R.put("roll-back-chair", HALL[1] - .45, y + s, 0, t)
        R.put("bud-vase", HALL[1] - .25, y, on_top("wall-table")); R.put("latte", HALL[1] - .55, y + .16, on_top("wall-table"))
        table(R, "acrylic-table", -4.25, 16.55, "roll-back-chair", "tb", gap=.34, kind="drink")
        R.put("monstera-pot", -7.75, 17.45, 0, 200)
        R.on("back", "arch-floor-mirror", -4.5); R.on("back", "wall-speaker", -6.0, 3.1); R.on("back", "fire-extinguisher", -6.9, .55)
        R.on("front", "exit-sign-door", -6.0, 2.64); R.on("left", "wall-grille", 11.4, 3.4); R.on("left", "wall-grille", 15.0, 3.4)
        R.put("smoke-detector", -4.7, 13.6, R.h, 0, "ceiling")


def gap_in(R, side, pieces, lintel, **k):
    """Garden wall with openings: pieces as for fit(), None for an opening, over which a piece of wall lies from `lintel` up to the top."""
    R.fit(side, pieces, **k); a = {"left": R.y0, "right": R.y0, "front": R.x0, "back": R.x0}[side]
    for key, own, w in pieces:
        if key is None and own:
            o = R.on(side, GARDEN, a + w / 2, lintel); o.scale = ((w + .002) / 2.4, k.get("half", 1), (4.6126 - lintel) / 4.6126)
        a += w


def courtyard(R):
    with R.at("courtyard", 0, 0, 0, COURT[0], COURT[1], 8.52, BACK):
        G = lambda w: (GARDEN, 2.4, w); thin = .25
        R.fit("front", [(O, 0, 1.98), (O, 0, 2.40), G(1.98)], half=thin, height=low(4.05, 4.6126), ends=(False, True))
        R.fit("left", [G(2.34), (O, 0, 2.34), (O, 0, 2.40), (O, 0, 2.52)], half=thin)
        for a, w in ((10.86, 2.34), (13.20, 2.40), (15.60, 2.52)):     # over the windows and the door of the hall
            o = R.on("left", GARDEN, a + w / 2, H); o.scale = ((w + .002) / 2.4, thin, (4.6126 - H) / 4.6126)
        gap_in(R, "right", [G(1.68), G(1.68), (O, 1, 1.04), G(1.34), G(.99), (O, 1, .90), G(1.97)], 2.14, half=thin)
        R.fit("back", run(GARDEN, 6.36))
        R.cover("concrete-floor", (4.2, 4.2), "floor")
        R.put("lit-tree", -.30, 12.9); R.put("stacked-fountain", -2.55, 9.45)
        R.put("round-stage", -.30, BACK - .03, 0, 0); R.put("arch-light", -.30, BACK - .62, .3005, 0); R.put("microphone-stand", -.55, BACK - 1.35, .3005, 0)
        for x in (-2.55, 1.95): R.put("party-speaker", x, BACK - .55, 0, 0)
        for i, (x, y, k, s) in enumerate(((1.75, 9.75, "three-post-table", "ltb"), (-2.45, 11.55, "acrylic-table", "tb"), (-2.45, 14.4, None, ""), (1.75, 13.75, "acrylic-table", "tb"), (-2.55, 16.3, None, ""))):
            if k: table(R, k, x, y, "rope-chair", s, half=.50 if k == "three-post-table" else .40, kind=("eat", "drink", "", "laid", "")[i], middle=("cordless-lamp", "napkin-holder", "", "cordless-lamp", "")[i], gap=.28)
        for x, y, t in ((-2.35, 15.95, 50),): R.put("bubble-chair", x, y, 0, t); R.put("round-stool", x + .85, y - .55)
        R.put("monstera-pot", 2.15, 11.15, 0, 10)
        # the folding roof over the stage, stars and ivy
        R.put("folding-roof", -.30, 15.62, 4.05, 0, "ceiling")
        for i, (x, y) in enumerate(((-2.3, 14.0), (-1.1, 16.4), (.5, 16.4), (1.7, 14.0), (-1.9, 15.4), (1.3, 15.4))): R.put("star-lamp", x, y, 3.84, 30 * i, "ceiling")
        for s in (9.7, 17.0): R.on("left", "hanging-ivy", s, 3.86)
        for s in (9.5, 13.95, 17.1): R.on("right", "hanging-ivy", s, 3.86)
        R.on("front", "hanging-ivy", 1.9, 3.80)
        R.on("front", "exit-sign-door", -.30, 2.90)                   # the way out goes through the lounge
        for s, k in ((15.05, "sign-women"), (14.86, "sign-men")): R.on("right", k, s, 1.55)      # the toilets are behind the next door
        for x, y in ((-1.35, 11.9), (.75, 11.9), (-1.35, 13.95), (.75, 13.95)): R.put("ground-uplight", x, y)
        R.put("person-child", -1.55, 9.65, 0, -95)


def stair_walls(R, door=True, h=H, band=True, top=False):
    """The walls round the stairs. The lounge's wall with the passage is in front."""
    k = {} if h == H else dict(height=low(h))
    R.fit("front", [(O, 0, 1.95), *run(LIME, 3.45)], half=True, **k); R.fit("back", run(LIME, 5.4), half=not top or 1, **k)
    R.fit("left", run(LIME, 2.5), half=not top or 1, **k); R.fit("right", run(LIME, 2.5), **k)
    if band:                                                          # the edge of the floor above
        for side, w in (("front", 5.4), ("back", 5.4), ("left", 2.5), ("right", 2.5)): R.fit(side, run(LIME, w), z=H, height=low(RISE - H), half=side != "right")


def flight(R): R.put("stairs-ground", 6.38, 9.77, 0, -90, name="stairs")


def stairs_ground(R):
    with R.at("stairs", 0, 0, 0, 3.0, 8.4, 8.52, 11.02):
        stair_walls(R); R.cover("concrete-floor", (4.2, 4.2), "floor"); flight(R)
        R.patch("ceiling-room", (2.4, 2.4), 3.0 - UNDER, 4.28, 8.52 - UNDER, 11.02 + UNDER, "ceiling_stairs", H, "ceiling")
        R.on("left", "fire-extinguisher", 10.65, .55); R.on("left", "light-switch", 9.0, 1.1); R.put("monstera-pot", 7.55, 9.10, 0, 120).scale = (.8, .8, .8)


TILE, TILE_DOOR, TILE_WIDE = "wall-tiled", ("wall-tiled-door", 1.2, 1.2), ("wall-tiled-door-wide", 1.2, 1.2)


def kitchen(R):
    with R.at("kitchen", 0, 0, 0, 3.0, 8.4, 11.14, 14.90):
        T_ = lambda w: run(TILE, w, 1.2)
        R.fit("front", T_(5.4), half=True); R.fit("back", T_(5.4), half=True)
        R.fit("left", [*T_(.66), TILE_WIDE, *T_(1.90)], half=True); R.fit("right", [*T_(2.46), TILE_WIDE, *T_(.10)])
        R.cover("concrete-floor", (4.2, 4.2), "floor"); R.cover("ceiling-grid-led", (2.4, 2.4), "ceiling", LOW)
        R.door("left", "swing-door", 12.40, name="kitchen_door"); doorway(R, "y", 12.40, 2.88, .94, "kitchen"); R.door("right", "fire-door", 14.20, inside=True, name="supply_door"); R.on("right", "exit-sign-door", 14.20, 2.24)
        # stores and cooking on the front side, washing up at the back, the pass in the middle
        R.on("front", "steel-fridge", 7.68); R.on("front", "gas-range", 6.30); R.on("front", "extractor-hood", 6.30, 1.98); R.on("front", "steel-table", 4.95); R.on("front", "utensil-rail", 4.95, 1.36)
        o = R.put("wall-plain", 6.30, 11.14 + .52, 2.40, 180, "wall_front", name="hood_duct"); o.scale = (1.6 / 1.2, .52 / .12, .30 / 2.70)
        for dx, dy, k, t in ((-.39, .26, "stock-pot", 30), (.39, .60, "frying-pan", 200), (.02, .26, "stock-pot", 80)): R.put(k, 6.30 + dx, 11.14 + dy, .8348, t)
        R.put("chopping-board", 4.85, 11.14 + .37, .9005, 180); R.put("gold-pan", 5.45, 11.14 + .36, .9005, 20)
        R.on("back", "pot-sink", 3.72); R.on("back", "pass-dishwasher", 4.82); R.on("back", "steel-table", 5.92); R.on("back", "wire-shelf", 7.24)
        for i in range(3): R.put("black-plate", 5.67, 14.90 - .36, .9005 + .018 * i)
        R.put("pasta-bowl", 6.22, 14.90 - .36, .9005)
        R.put("serving-pass", 5.55, 13.05, 0, 0)
        for dx, k in ((-.45, "pasta-dish"), (0, "eggs-benedict"), (.45, "loaded-fries")): R.put(k, 5.55 + dx, 13.05, .9003, 20 * dx)
        R.on("right", "fire-extinguisher", 13.35, .55)


def toilets(R):
    T_ = lambda w: run(TILE, w, 1.2)
    with R.at("wash", 0, 0, 0, 3.0, 8.4, 15.02, 16.38):
        R.fit("front", T_(5.4), half=True); R.fit("left", [(TILE, 1.2, .08), TILE_DOOR, (TILE, 1.2, .08)], half=True); R.fit("right", T_(1.36))
        R.fit("back", [*T_(1.30), TILE_DOOR, *T_(.40), TILE_DOOR, *T_(1.30)], half=True)
        R.cover("concrete-floor", (4.2, 4.2), "floor"); R.cover("ceiling-room", (2.4, 2.4), "ceiling", LOW)
        R.door("left", "bathroom-door", 15.70, inside=True, name="wash_door"); doorway(R, "y", 15.70, 2.88, .78, "wash")
        for i, s in enumerate((6.55, 7.55)):
            R.on("front", "basin-wide", s); R.on("front", "mirror-tilt", s, 1.55)
        R.on("front", "hand-dryer", 5.65, 1.25)
        R.put("floor-bin", 5.65, 15.25)
        for s, k in ((4.90 - .62, "sign-women"), (6.50 + .62, "sign-men")): R.on("back", k, s, 1.55)
    for cell, x0, x1, d, side in (("wc1", 3.0, 5.64, 4.90, "left"), ("wc2", 5.76, 8.4, 6.50, "right")):
        with R.at(cell, 0, 0, 0, x0, x1, 16.50, BACK):
            R.fit("front", [*T_(d - .6 - x0), TILE_DOOR, *T_(x1 - d - .6)], half=True); R.fit("back", T_(x1 - x0))
            R.fit(side, T_(1.62)); R.fit("right" if side == "left" else "left", T_(1.62), half=True)
            R.cover("concrete-floor", (4.2, 4.2), "floor"); R.cover("ceiling-room", (2.4, 2.4), "ceiling", LOW)
            R.door("front", "bathroom-door", d, name=f"{cell}_door"); doorway(R, "x", d, 16.38, .78, cell)
            s = 1 if side == "left" else -1; w = x0 if s > 0 else x1
            R.on(side, "toilet", 17.36); R.on(side, "toilet-brush", 17.85, 0, .12); R.on("back", "grab-rail", w + s * .55, .75); R.on(side, "toilet-roll-holder", 16.93, .70)
            R.put("pedal-bin", w + s * .20, 16.72); R.on("back", "basin-wide", w + s * 1.95); R.on("back", "mirror-tilt", w + s * 1.95, 1.55)


def ground(R):
    terrace(R); steps(R); lounge(R); hall(R); courtyard(R); stairs_ground(R); kitchen(R); toilets(R)


# ---- the upper floor
UP_TOP, UP_BAND = 3.40, .76                                         # the big panes are 3.40 high, the white frame over them is made a little lower


def upper_front(R):
    """The big glass over the street in its white frame, as on the outside. Its glass stands on y = -2.40."""
    with R.at("front" if not R.lift else "front_above", 0, 0, 0, X0, X1, OVER, OVER + .2):
        W = "wall_front"; n = 10; w = (X1 - X0) / n
        for i in range(n): R.put("front-glass", X0 + w * (i + .5), OVER, 0, 0, W).scale.x = (w + .001) / 1.6


def upper_lounge(R):
    with R.at("upper_lounge", 0, 0, 0, X0, X1, OVER, MID):
        px, py = -3.48, 2.94                                          # the corner of the private room
        R.zone(X0, X1, OVER + .2, py); R.fit("left", run(LIME, 5.14), ends=(False, False))
        R.zone(X0, X1, OVER + .2, MID); R.fit("right", [*run(LIME, 5.4), *run(RIB, 4.8), (LIME, 2.4, .40)], ends=(False, True))
        R.zone(px, X1, py, MID); mixed(R, "back", [(LIME, 2.4, .58), (WIN, 2.4, 2.4, 1), (WIN, 2.4, 2.4, 1), (LIME, 2.4, .65), (WAY, 2.4, 2.4, 1), *run(LIME, 3.45)], ends=(False, True))
        R.fit("left", [(LIME, 2.4, 2.76), (O, 0, 2.4), (LIME, 2.4, .30)], half=True, ends=(False, True))
        o = R.put(LIME, -3.54, py, 0, 0, "wall_back"); o.scale = (.12 / 2.4, .5, 1)
        R.zone(X0, X1, OVER + .2, py)
        o1 = R.h
        R.cover("concrete-floor", (4.2, 4.2), "floor", open=dict(back=0)); R.cover("ceiling-room", (2.4, 2.4), "ceiling", o1, open=dict(back=0))
        R.zone(px, X1, py, MID); R.cover("concrete-floor", (4.2, 4.2), "floor", open=dict(front=0)); R.cover("ceiling-room", (2.4, 2.4), "ceiling", o1, open=dict(front=0))
        doorway(R, "x", 3.75, MID, 1.26, "stairs")
        R.zone(X0, X1, OVER, MID)
        ducts(R, 2.15, X0, X1, [(-5.2, 1.06), (.4, 1.06), (5.0, 1.06)])
        for x in (-2.9, 2.9): R.put("plaster-column", x, 3.0, 0, 0, "wall_back")
        for i in range(7):                                            # tables at the window
            x = -7.3 + 2.4 * i; table(R, ("acrylic-table", "white-leg-table")[i % 2], x, -1.45, ("roll-back-chair", "low-back-chair")[i % 2], "lr", gap=(.36, .30)[i % 2], kind=("laid", "eat", "drink")[i % 3], middle=("cordless-lamp", "bud-vase")[i % 2], guests=(1,) if i == 4 else ())
        R.put("person-guest-phone", 2.3 + .40 + .33, -1.45, 0, -90)
        for i, (x, y) in enumerate(((-6.1, 1.0), (-2.9, 1.0), (1.1, 1.0), (5.1, 1.0))):
            table(R, ("three-post-table", "ribbed-drum-table")[i % 2], x, y, ("curved-oak-chair", "doughnut-chair")[i % 2], "lrtb", half=(.50, .45)[i % 2], kind=("laid", ("eat", "eat", "drink", "drink"))[i % 2], middle=("dried-stems-vase", "bud-vase")[i % 2])
            R.put(("leaf-lamp", "dome-lamp")[i % 2], x, y - .30, R.h, 0, "ceiling")
        for i, (x, y) in enumerate(((-1.7, 4.3), (1.1, 4.3))): table(R, "acrylic-table", x, y, "roll-back-chair", "lr", gap=.36, kind=("drink", "laid")[i], middle="napkin-holder")
        for i, y in enumerate((3.9, 6.3)):                            # sofas against the right wall
            R.put("booth-sofa", 7.95, y - .61, 0, -90); R.put("booth-sofa", 7.95, y + .61, 0, -90)
            for s in (-.61, .61): R.put("pedestal-table", 7.10, y + s); R.put("bubble-chair", 6.22, y + s * 1.25, 0, 90); R.put("latte", 7.02, y + s, .7455, 30); R.put("bud-vase", 7.2, y + s + .1, .7455) if s > 0 else R.put("speckled-plate", 7.20, y + s + .1, .7455)
            R.put("marble-globe-lamp", 7.10, y, R.h, 0, "ceiling")
        table(R, "plank-table", 4.2, 4.9, "wishbone-chair", "lrtb", half=.55, kind="laid", middle="bulb-vase")
        R.put("service-station", -2.55, 7.62 + .66, 0, 0)
        R.put("monstera-pot", 2.05, 7.72, 0, 10); R.put("monstera-pot", -7.75, 2.3, 0, 100); R.on("right", "arch-floor-mirror", 1.55)
        R.on("back", "exit-sign-door", 3.75, 2.64); R.on("back", "light-switch", 2.38, 1.10); R.on("back", "fire-extinguisher", 5.3, .55); R.on("back", "wall-speaker", 2.0, 3.1)
        for z, row in ((1.35, ("stoneware-jug", "cup-stack", "glass-teapot")), (1.80, ("bulb-vase", "stoneware-jug", "dried-stems-vase"))):      # two shelves beside the sofas
            R.on("back", "open-shelf", 6.75, z)
            for i, k in enumerate(row): R.put(k, 6.35 + .40 * i, MID - .13, z + .0005, 0 if k == "cup-stack" else 25 * i)
        for x in (-5.0, 2.9): R.put("smoke-detector", x, .0, R.h, 0, "ceiling")
        R.put("person-waiter", -.35, 5.6, 0, 200)


def private_room(R):
    with R.at("private_room", 0, 0, 0, X0, -3.60, 3.06, MID):
        R.fit("front", run(WIN, 4.8), ends=(True, False)); R.fit("left", [(LIME, 2.4, .27), *run(NICHE, 4.8), (LIME, 2.4, .27)]); mixed(R, "back", run(RIB, 4.8))
        mixed(R, "right", [(LIME, 2.4, 2.64), (DOOR, 2.4, 2.4, 1), (LIME, 2.4, .30)])
        R.cover("concrete-floor", (4.2, 4.2), "floor"); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h)
        doorway(R, "y", 6.90, -3.60, 2.0, "private_room")
        x, y = -6.05, 5.72; table(R, "oval-table", x, y, "low-back-chair", [("t", -.80), ("t", 0), ("t", .80), ("b", -.80), ("b", 0), ("b", .80), "l", "r"], half=(1.30, .52), kind="laid", middle="dried-stems-vase")
        for d in (-.7, .7): R.put("leaf-lamp", x + d, y - .1, R.h, 90, "ceiling")
        R.put("round-rug", x, y).scale = (1.9, 1.25, 1)
        for s in (X0 + .40, -4.00): R.on("front", "sheer-curtain", s, out=.09).scale.x = .30      # drawn to the sides of the two windows
        R.put("monstera-pot", -7.72, 7.72, 0, 60); R.on("right", "light-switch", 5.5, 1.1); R.put("smoke-detector", -4.6, 7.4, R.h, 0, "ceiling")


def stairs_upper(R):
    with R.at("stairs", 0, 0, 0, 3.0, 8.4, 8.52, 11.02):
        stair_walls(R); flight(R)
        R.patch("concrete-floor", (4.2, 4.2), 3.0 - UNDER, 4.28, 8.52 - UNDER, 11.02 + UNDER, "floor_stairs")
        R.patch("ceiling-room", (2.4, 2.4), 3.0 - UNDER, 4.28, 8.52 - UNDER, 11.02 + UNDER, "ceiling_stairs", H, "ceiling")
        R.on("left", "fire-extinguisher", 10.65, .55)


def upper(R): upper_lounge(R); private_room(R); stairs_upper(R)


# ---- the roof deck
def roof_deck(R):
    with R.at("roof_deck", 0, 0, 0, X0, X1, OVER, MID):
        R.cover("roof-deck", (2.4, 1.8), "floor")
        P = "white-parapet"
        n = 7
        for i in range(n): R.put(P, X0 + 2.4 * (i + .5), OVER - .24, 0, 0, "wall_front")
        for x, t, g in ((X0 - .36, -90, "wall_left"), (X1 + .36, 90, "wall_right")):
            for i in range(5): o = R.put(P, x, OVER - .24 + 2.28 * (i + .5), 0, t, g); o.scale.x = .951
        for a, b in ((X0 - .36, 3.0 - .12),):                         # towards the courtyard; the stair house stands beside it
            for i in range(5): o = R.put(P, a + (b - a) * (i + .5) / 5, MID + .36, 0, 180, "wall_back"); o.scale.x = (b - a) / 5 / 2.4 + .0005
        rnd = random.Random(5)
        for i, (x, y, big) in enumerate(((-6.9, -.9, 0), (-3.6, -.9, 0), (-.3, -.9, 0), (3.0, -.9, 0), (6.6, -.9, 0), (-6.9, 2.6, 1), (-3.6, 2.6, 0), (-.3, 2.6, 1), (3.0, 2.6, 0), (6.6, 2.6, 0), (-6.9, 6.0, 0), (-3.6, 6.0, 1), (-.3, 6.0, 0))):
            if big: table(R, "plank-table", x, y, "rope-chair", "lrtb", half=.55, kind="eat" if i == 7 else "laid", middle="cordless-lamp")
            else: table(R, "slatted-table", x, y, "rope-chair", "lr", half=.38, kind=("drink", "laid", "eat")[i % 3], middle=("cordless-lamp", "napkin-holder")[i % 2], guests=(1,) if i == 1 else ())
        for i in range(5): R.put("slatted-screen", -7.25 + 1.88 * i, 8.05)
        for i in range(2): R.put("slatted-screen", 8.10, 5.6 + 1.88 * i, 0, 90)
        for i in range(2): R.put("rattan-sofa", 6.9, 7.55 - 2.9 * i, 0, 180 * i) if i else R.put("rattan-sofa", 6.9, 7.45, 0, 0)
        R.put("slatted-table", 6.9, 6.1); R.put("cordless-lamp", 6.9, 6.1, .7405)
        for i in range(4): R.put("grass-trough", (-5.25, -1.95, 1.35, 4.8)[i], -1.98).scale = (.8, .8, .62)      # low grasses between the tables at the edge
        R.put("monstera-pot", -7.7, 7.2, 0, 30); R.put("monstera-pot", 2.1, 7.45, 0, 80)
        R.put("person-guest-dishdasha", 1.45, .75, 0, 20); R.put("person-guest-coffee", -3.6 + .38 + .28, -.9, 0, -90)


def stairs_roof(R):
    with R.at("stairs", 0, 0, 0, 3.0, 8.4, 8.52, 11.02):
        stair_walls(R, h=LOW, band=False, top=True)
        for x0, x1, z0 in ((3.0, 3.15, 0), (3.15, 4.35, 2.15), (4.35, 4.96, 0)):      # the doorway, 2.15 m high: the ready-made one would be too low in this low wall
            o = R.put(LIME, (x0 + x1) / 2, MID, z0, 0, "wall_back"); o.scale = ((x1 - x0) / 2.4, 1, (LOW - z0) / WALL)
        o = R.put(LIME, 6.69, MID + .0605, 0, 180, "wall_back"); o.scale = (3.48 / 2.4, .5, LOW / WALL)
        R.cover("ceiling-room", (2.4, 2.4), "ceiling", LOW)
        R.patch("concrete-floor", (4.2, 4.2), 3.0 - UNDER, 4.28, 8.40, 11.02 + UNDER, "floor_stairs")
        o = R.put("terrace-railing", 4.28, 10.40, 0, 90, name="stair_guard"); o.scale.x = 1.24 / 2.4
        R.on("left", "light-switch", 10.2, 1.1)


def roof(R): roof_deck(R); stairs_roof(R)


# ---- the outside. Heights count from the road: the pavement is at .12
PAVE, P = .12, .12 - STREET                                         # the pavement, and the floor of the terrace and the ground floor
UP, TOP = P + RISE, P + 2 * RISE                                     # the upper floor and the roof deck
SKIN = .36                                                          # from the inside of an outer wall to its outside


def skin(R, side, a, b, z0, z1, group=None, at=None):
    """Outside wall from a to b (x or y) and from z0 to z1, in sections of about 2.4 m. side says which way it looks."""
    line, turn = {"left": (X0 - SKIN, -90), "right": (X1 + SKIN, 90), "back": (BACK + SKIN, 180), "front": (0, 0)}[side]
    if at is not None: line = at
    a, b = a + .004, b - .004                                        # a hair shorter, so that the ends never lie in the face of the wall round the corner
    n = max(1, round((b - a) / 2.4)); w = (b - a) / n; m = max(1, round((z1 - z0) / 4.2)); h = (z1 - z0) / m
    for i in range(n):
        for j in range(m):
            c = a + w * (i + .5); xy = (line, c) if side in ("left", "right") else (c, line)
            R.put("outside-wall", *xy, z0 + h * j, turn, group or f"side_{side}").scale = ((w + (.001 if n > 1 else 0)) / 2.4, 1, (h + .0005) / 4.2)


def shell(R):
    """Everything of the building that is only seen from outside: its walls, the white frame round the upper window, roofs, sign and machines.
    The glass fronts, the terrace and the roof deck belong to their floors."""
    L, Q = X0 - SKIN, X1 + SKIN; rim = P + 4.6126                     # rim: as high as the courtyard's own wall
    back = MID + SKIN; U0 = UP - .34                                  # U0: underside of the upper floor where it stands out
    # ground floor
    skin(R, "left", 0, back, 0, UP); skin(R, "left", back, BACK + SKIN, 0, rim)
    skin(R, "right", 0, back, 0, UP); d0, d1 = 13.72, 14.68           # the supply door is between d0 and d1
    skin(R, "right", back, d0, 0, rim); skin(R, "right", d0, d1, P + 2.12, rim); skin(R, "right", d0, d1, 0, P); skin(R, "right", d1, BACK + SKIN, 0, rim)
    skin(R, "back", L, Q, 0, rim)
    for s in (-1, 1): skin(R, "front", *sorted((s * X1, s * Q)), 0, UP, "front", at=0)           # the ends of the side walls beside the glass
    # plinth of the terrace
    for a, b in ((X0, 4.8), (7.2, X1)): skin(R, "front", a, b, 0, P, "front", at=TERRACE[1])
    skin(R, "left", TERRACE[1], 0, 0, P, at=X0); skin(R, "right", TERRACE[1], 0, 0, P, at=X1)
    # upper floor
    for side in ("left", "right"): skin(R, side, OVER, 0, U0, TOP); skin(R, side, 0, back, UP, TOP)
    edge = UP - .18
    skin(R, "back", L, -2.90, edge, TOP, "back", at=back); skin(R, "back", 1.90, 2.64, edge, TOP, "back", at=back)
    skin(R, "back", -2.90, 1.90, edge, UP, "back", at=back); skin(R, "back", -2.90, 1.90, UP + H, TOP, "back", at=back)      # under and over the two windows
    # the white frame round the big window, the floor's edge under it and the sign on it
    n = 5; w = (X1 - X0) / n; fz = UP + 3.40; fs = .76
    for i in range(n): R.put("front-frame", X0 + w * (i + .5), OVER, fz, 0, "front").scale = (w / 3.2, 1, fs)
    for s in (-1, 1):
        R.put("front-frame-side", s * X1, OVER, UP, 0, "front").scale.x = -1 if s > 0 else 1
        R.put("front-frame-corner", s * X1, OVER, fz, 0, "front").scale = (-1 if s > 0 else 1, 1, fs)
    skin(R, "front", X0 - .64, X1 + .64, U0, UP, "front", at=OVER - .30)
    R.put("front-letters", 0, OVER - .55, fz + 2.30 * fs / 2, 0, "front")
    for i in range(7): R.put("soffit-panel", -7.5086 + 2.5029 * i, OVER / 2 - .14, U0, 0, "front").scale = (2.504 / 2.4, 1.13, 1)
    for x in (-7.2, -4.2, -1.2, 1.8): R.put("cage-pendant", x, -1.85, U0, 0, "front")      # over the sofas of the terrace
    for i in range(6): R.put("front-canopy", (i - 2.5) * 2.96, OVER - .30, U0 + .04, 0, "front").scale = (2.96 / 3.2, .62, 1)
    # the stairs' tower, up to the roof of the stair house
    x0, y1, h2 = STAIRS[0] - SKIN, STAIRS[3] + SKIN, TOP + LOW + .16
    skin(R, "left", back, y1, edge, h2, "tower", at=x0); skin(R, "right", back, y1, rim, h2, "tower"); skin(R, "back", x0, Q, edge, h2, "tower", at=y1)
    skin(R, "left", MID, back, TOP, h2, "tower", at=x0); skin(R, "right", MID, back, TOP, h2, "tower")
    skin(R, "front", x0, Q, TOP + LOW, h2, "tower", at=MID - .01)
    for i in range(3): o = R.put("flat-roof", x0 + 2.04 * (i + .5), (MID + y1) / 2, h2, 0, "tower"); o.scale = (2.04 / 2.4, (y1 - MID) / 4.8, 1)
    # the corners, a few millimetres proud of the walls
    e = .006
    for x, y, t, z0, z1 in ((Q, BACK + SKIN, 90, 0, rim), (L, BACK + SKIN, 180, 0, rim), (Q, 0, 0, 0, U0), (L, 0, -90, 0, U0), (Q, y1, 90, rim, h2), (x0, y1, 180, UP, h2)):
        dx, dy = (e if t in (0, 90) else -e), (e if t in (90, 180) else -e); R.put("outside-corner", x + dx, y + dy, z0, t, "side_back" if y > 1 else "front").scale.z = (z1 - z0) / 4.2
    # roofs of the hall and the kitchen
    for a, b, c, d in ((L + .03, COURT[0] + .1, back, BACK + SKIN - .03), (COURT[1] - .1, Q - .03, y1, BACK + SKIN - .03)):
        n, m = round((b - a) / 2.4), round((d - c) / 4.8)
        for i in range(n):
            for j in range(m): R.put("flat-roof", a + (b - a) * (i + .5) / n, c + (d - c) * (j + .5) / m, UP, 0, "roof").scale = ((b - a) / n / 2.4, (d - c) / m / 4.8, 1)
    for x, y in ((4.4, 13.4), (6.2, 13.4), (4.4, 15.4), (-6.0, 16.4), (-7.6, 16.4)): R.put("rooftop-cooler", x, y, UP, 0, "roof")
    for i in range(3): R.put("solar-panel", -6.2, 10.4 + 1.5 * i, UP, 0, "roof")
    R.put("antenna-mast", 7.9, 10.4, h2, 0, "roof")
    # the supply door, cameras, lanterns and plants along the plain sides
    o = R.put("service-steps", Q + .005, 14.2, 0, 90, "side_right"); o.scale.z = P / .80
    for s, t, g in ((-1, -90, "side_left"), (1, 90, "side_right")):
        for y in (2.6, 6.4, 10.6): R.put("wall-lantern", s * Q, y, 2.55, t, g)
        R.put("bullet-camera", s * Q, .8, 4.15, t, g)
        for i in range(5):                                            # a field of warm boards on the plain upper wall, the colour of the canopy, and the red pipes of the front
            for k in range(3): R.put("slatted-screen", s * (Q + .05), -1.26 + 1.88 * i, UP + .13 + 1.32 * k, t, g).scale.z = 1.19
        for z, h in ((0, UP), (UP, TOP - UP)): R.put("rain-pipe", s * Q, 7.9, z, t, g).scale.z = h / 4.2
        for i in range(5): R.put("hanging-ivy", s * (Q + .06), -1.4 + 2.35 * i, TOP + .72, t, g)
    for i in range(4): R.put("hanging-ivy", -6.9 + 4.5 * i, BACK + SKIN, rim - .02, 180, "side_back")
    R.put("bullet-camera", 7.6, BACK + SKIN, 4.15, 180, "side_back")
