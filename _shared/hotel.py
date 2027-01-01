"""The plan that every floor of the hotel shares, so that floors, lifts and stairs line up inside the building.

Seen from above: x runs along the building, the front of the hotel is on the low side of y. A corridor 1.80 m wide runs down the middle.
There are four units of rooms on each side, 4.80 m wide and 7.32 m deep, and a middle part C of 5.40 m. At the back, C holds the lift lobby, two lifts and the stairs,
and U1 holds the staff core: the staff stairs, a service room and the service lift. The blueprint in walkthrough/blueprint says what stands in every unit.

      staff core | U2 back |  lifts and stairs  | U3 back | U4 back
        ------------------- corridor --------------------------------
        U1 front | U2 front |      C front     | U3 front | U4 front
"""
from assemble import *
from courtyard import WAY_X, WAY_W, WALL_IN

CW, T = .90, .12                                               # half the width of the corridor, thickness of a wall
UNITS = {"U1": (-12.54, -7.74), "U2": (-7.62, -2.82), "C": (-2.70, 2.70), "U3": (2.82, 7.62), "U4": (7.74, 12.54)}
Y_IN, Y_OUT = CW + T, 8.34                                     # rooms run from here to here on both sides
RISE, GROUND_RISE = 3.20, 4.20                                 # from a floor to the next one, and from the ground floor to the first
LOBBY, STAIR_Y = 3.30, 5.84                                    # back wall of the lobby, front of the stair room
LIFTS, FIRE_X = (-1.80, 0.0), 1.50


def plain(w): return [("wall-plain", 1.2, w / n) for n in [max(1, round(w / 1.2))] for _ in range(n)]


DOOR, SMALL, DOUBLE = ("wall-door", 1.2, 1.2), ("wall-door-narrow", 1.2, 1.2), ("wall-door-double", 2.4, 2.4)
STAFF = dict(stairs=(-12.54, -10.04), room=(-9.92, -7.74), lift_y=6.42, door=2.45)        # the staff core: its two rooms along x, the wall before the lift, the door between them
STAFF_X = {k: sum(STAFF[k]) / 2 for k in ("stairs", "room")}
SIDE_DOOR, HALL_DOOR, LAUNDRY_DOOR = 2.48, 1.82, 4.70                              # y of the staff's door to the outside, and of the door from the lobby to the toilets


def doors_in(a, b, doors, key="wall-plain"):
    """Wall sections from a to b with a door section round each of `doors` = [(its middle, section), ...]."""
    out = []
    for m, d in sorted(doors):
        w = m - d[2] / 2 - a
        if w > 1e-6: out += [(key, 1.2, w / n) for n in [max(1, round(w / 1.2))] for _ in range(n)]
        out.append(d); a = m + d[2] / 2
    return out + [(key, 1.2, (b - a) / n) for n in [max(1, round((b - a) / 1.2))] for _ in range(n) if b - a > 1e-6]


def lobby(R, number, up=RISE, down=None, y0=CW, side=None):
    """The lift lobby with its lifts, the way to the stairs and the stair room. number = what the plate says; up and down = metres to the next floor
    (down=None: the floor is closed, there is nothing below; up=None: this is the highest floor); y0 = where its side walls start; side = "left" or "right" if a door there leads to the toilets.
    Its nodes are named core."""
    x0, x1 = UNITS["C"]
    with R.at("lobby", 0, 0, 0, x0, x1, CW, LOBBY):
        R.zone(x0, x1, y0, LOBBY)
        for s in ("left", "right"): R.fit(s, doors_in(y0, LOBBY, [(HALL_DOOR, SMALL)] if s == side else []), half=True, skirting=True, cornice=True, ends=(False, True))
        R.zone(x0, x1, CW, LOBBY)
        R.fit("back", [("wall-plain", 1.2, .3), DOOR, ("wall-plain", 1.2, .6), DOOR, ("wall-plain", 1.2, .3), DOOR, ("wall-plain", 1.2, .6)], skirting=(0, 2, 4, 5, 6), cornice=True)
        way = dict(open=dict(front=.0005 - UNDER))             # the corridor's floor and ceiling run on that far
        R.cover("floor-lobby", (2.4, 2.4), "floor", **way); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h, **way)
        for i, x in enumerate(LIFTS):
            R.on("back", "lift-doors", x, .001, name=f"lift_doors_{i+1}"); R.on("back", "lift-cabin", x, out=-.115, name=f"lift_cabin_{i+1}")
        R.on("back", "lift-buttons", -.90, 1.02)
        R.on("back", "floor-number-plate", -.90, 1.78); R.number("back", number, -.90, 1.83, .0184, .15)
        R.on("back", "fire-door", FIRE_X, out=-.06, name="fire_door")
        if down is not None: R.on("right", "exit-sign", 2.95, 2.24)          # on the ground floor the way out is the front door
        R.patch("floor-lobby", (2.4, 2.4), FIRE_X - .47, FIRE_X + .47, LOBBY + UNDER, LOBBY + T - UNDER, "floor_fire_door")
        R.on("back", "fire-extinguisher", 2.42, .60)
        if down is None: R.on("back", "sign-courtyard", 2.24, 1.55)          # the courtyard is reached through the stairs' room
        for x in (-1.35, 1.35): R.put("ceiling-light", x, 2.10, R.h + .072, 0, "ceiling")
        free = "right" if side == "left" else "left"           # the wall without a door carries the list of floors
        R.on(free, "lift-directory", 2.10, 1.55); R.put("planter", (x0 + .42) if free == "left" else (x1 - .42), CW + .55)
        if side is None: R.art("right", "art-arches", 2.10, 1.65); R.put("tub-armchair", 2.26, 2.10, 0, -90)
        else:
            R.door(side, "bathroom-door", HALL_DOOR); e = 1 if side == "right" else -1
            R.patch("floor-lobby", (2.4, 2.4), *sorted((e * (x1 + UNDER), e * (x1 + T - UNDER))), HALL_DOOR - .39, HALL_DOOR + .39, "floor_hall_door")
            for i, k in enumerate(("women", "men")): R.on(side, "sign-" + k, 2.42 + .24 * i, 1.62)
    stairs_room(R, number, up, down)


def flights(R, up, down, skirt=True):
    """The stairs in a room 2.50 m deep: the half landing is at the low end of x, the flight up starts in the front half and the flight down arrives in the back half.
    Gives back where the first step and the arrival are."""
    x0, x1, y0, y1 = R.x0, R.x1, R.y0, R.y1; ym = (y0 + y1) / 2
    if up is None: return top_of_stairs(R, down, skirt)
    top = up - .20                                             # the ceiling here is the underside of the next floor
    size = lambda rise: ("stairs-ground", 4.002) if rise > RISE else ("stairs-upper", 3.44)
    key, run = size(up); front = x0 + .01 + run                # where the first step stands
    arrive = None if down is None else x0 + .01 + size(down)[1]
    s = R.put(key, (x0 + .01 + front) / 2, ym, 0, 90, name="stairs_up" + ("" if R.cell == "stairs" else "_2")); s.scale.x = 1.033       # from wall to wall
    if down is None:
        # under the upper flight a low wall stops you before you bump your head
        bpy.context.view_layer.update(); x = front - .2; to = R.top("floor").matrix_world
        while x > x0 + .3:
            hit, at, *_ = bpy.context.scene.ray_cast(bpy.context.evaluated_depsgraph_get(), to @ Vector((x, y1 - .5, .3)), Vector((0, 0, 1)))
            if hit and at.z < 2.02: break
            x -= .02
        w = R.put("wall-plain", x, (ym + y1) / 2 + .03, 0, 90, "wall_back", name="wall_under_" + R.cell); w.scale = ((y1 - ym - .06) / 1.2, .5, (at.z + .02) / 2.70)
        if skirt:
            for lo, hi in ((x, WAY_X - .45 * WAY_W), (WAY_X + .45 * WAY_W, x1)): R.piece("back", "skirting", lo, hi)
        R.patch("floor-lobby", (2.4, 2.4), front + .06, x1 + UNDER, y0, y1 + UNDER, "floor_" + R.cell)
        R.patch("floor-lobby", (2.4, 2.4), x0 - UNDER, front + .06, y0, y1 + UNDER, "floor_under_" + R.cell)
        arrive = x
    else:
        if skirt: R.piece("back", "skirting", arrive + .10, x1)
        R.patch("floor-lobby", (2.4, 2.4), front - .03, x1 + UNDER, y0, ym, "floor_foot_" + R.cell); R.patch("floor-lobby", (2.4, 2.4), arrive + .098, x1 + UNDER, ym, y1 + UNDER, "floor_arrival_" + R.cell)
        s = R.put(size(down)[0], (x0 + .01 + arrive) / 2, ym, -down, 90, name="stairs_down" + ("" if R.cell == "stairs" else "_2")); s.scale.x = 1.033
        arrive += .10
    R.patch("ceiling-room", (2.4, 2.4), front + .098, x1 + UNDER, y0, y1 + UNDER, "ceiling_" + R.cell, top, "ceiling")
    R.put("ceiling-light", (front + .1 + x1) / 2, ym, top + .072, 0, "ceiling")
    return front, arrive


def top_of_stairs(R, down, skirt=True):
    """The stairs on the highest floor: only the flight down, with a low wall where the next flight would begin."""
    x0, x1, y0, y1 = R.x0, R.x1, R.y0, R.y1; ym = (y0 + y1) / 2; tail = "" if R.cell == "stairs" else "_2"
    s = R.put("stairs-upper", x0 + .01 + 1.72, ym, -down, 90, name="stairs_down" + tail); s.scale.x = 1.033; arrive = x0 + .01 + 3.44
    R.patch("floor-lobby", (2.4, 2.4), arrive - .03, x1 + UNDER, y0, ym, "floor_foot_" + R.cell); R.patch("floor-lobby", (2.4, 2.4), arrive + .098, x1 + UNDER, ym, y1 + UNDER, "floor_arrival_" + R.cell)
    w = R.put("wall-plain", arrive + .03, (y0 + ym) / 2 - .01, 0, -90, "wall_back", name="wall_guard" + tail); w.scale = ((ym - y0 - .02) / 1.2, .5, 1.05 / 2.70)
    c = R.put("wall-wood", arrive, (y0 + ym) / 2 - .01, 1.05, 90, "wall_back", name="wall_guard_top" + tail); c.scale = ((ym - y0 - .02) / 1.2, .75, .03 / 2.70)
    if skirt: R.piece("back", "skirting", arrive + .10, x1)
    R.patch("ceiling-room", (2.4, 2.4), x0 - UNDER, x1 + UNDER, y0, y1 + UNDER, "ceiling_" + R.cell, R.h, "ceiling")
    for x in (x0 + 1.2, (arrive + x1) / 2): R.put("ceiling-light", x, ym, R.h + .072, 0, "ceiling")
    return arrive + .10, arrive + .10


def way_out(R, up):
    """The back wall of the stairs on the ground floor, with the way to the courtyard: a door section, and behind it one as deep as the way through to the courtyard's wall."""
    lo, hi = WAY_X - WAY_W / 2, WAY_X + WAY_W / 2
    R.fit("back", [*plain(lo - R.x0), (None, 0, WAY_W), *plain(R.x1 - hi)], height=up)
    w = R.on("back", "wall-door", WAY_X, name="wall_way_out"); w.scale = (WAY_W / 1.2, 1, 1)
    w = R.on("back", "wall-door", WAY_X, name="wall_way_deep"); w.location.y += .004; w.scale = (WAY_W / 1.2 * .999, (WALL_IN - .124 - Y_OUT) / .12, .9996)      # one lining for the whole way, a hair inside the opening, lit as the way and not as the landing
    w = R.on("back", "wall-plain", WAY_X, 2.70, name="wall_over_way_out"); w.scale = (WAY_W / 1.2, 1, (up - 2.70) / 2.70)
    R.patch("floor-lobby", (2.4, 2.4), WAY_X - WAY_W / 2 + .02, WAY_X + WAY_W / 2 - .02, Y_OUT + UNDER, WALL_IN - .115, "floor_way_out")


def stairs_room(R, number, up=RISE, down=None):
    x0, x1 = UNITS["C"]; last = up is None; top = R.h if last else up - .20
    tall = R.h if last else up                                 # how high its walls are: on the highest floor they end at the ceiling
    with R.at("stairs", 0, 0, 0, x0, x1, STAIR_Y, Y_OUT):
        R.fit("left", plain(2.50), half=True, height=tall, ends=(True, True))
        if down is None: way_out(R, up)
        else: R.fit("back", plain(x1 - x0), height=tall)
        R.on("right", "floor-number-plate", 7.55, 1.62); R.number("right", number, 7.55, 1.67, .0184, .15)
        flights(R, up, down)
    # the way in from the fire door
    with R.at("stairs_way", 0, 0, 0, .90, x1, LOBBY + T, STAIR_Y):
        R.zone(.90, x1, LOBBY + T, Y_OUT); R.fit("right", plain(Y_OUT - LOBBY - T), half=True, height=tall, skirting=True)
        R.zone(.90, x1, LOBBY + T, STAIR_Y); R.fit("left", plain(STAIR_Y - LOBBY - T), half=True, height=tall, skirting=True, ends=(True, False))
        R.cover("floor-lobby", (2.4, 2.4), "floor", open=dict(back=.0005)); R.patch("ceiling-room", (2.4, 2.4), .90 - UNDER, x1 + UNDER, LOBBY + T - UNDER, STAIR_Y + .001, "ceiling_way", top, "ceiling")
        R.put("ceiling-light", 1.80, 4.60, top + .072, 0, "ceiling")
        w = R.on("front", "wall-door", FIRE_X, 0, out=.001); w.scale.y = .02
        for lo, hi in ((.90, FIRE_X - .529), (FIRE_X + .529, x1)): R.piece("front", "skirting", lo, hi)
        if not last: w = R.on("front", "wall-plain", 1.80, 2.70, out=.001); w.scale = (1.5, .02, (up - 2.70) / 2.70)
        w = R.on("front", "wall-plain", 2.40, 0, out=.001); w.scale = (.5, .02, 1)
    with R.at("stairs", 0, 0, 0, x0, .90, STAIR_Y, Y_OUT):     # the wall between the stairs and the lift shaft; it faces the stairs
        R.fit("front", plain(3.60), height=tall, ends=(True, False))


def staff_core(R, number, cell, furnish, up=RISE, down=None, laundry=False):
    """The staff's side of the hotel, in the same place on every floor: their stairs, the service lift, and between them a room that is a hall, a staff room or a linen room.
    cell = the name of that room, furnish = the function that fills it, laundry = whether a door leads on to the laundry. The doors to the corridor belong to the corridor."""
    outside = down is None                                     # on the ground floor the stairs also have a door to the outside
    def tall(side, pieces, w, **k):
        R.fit(side, pieces, **k)
        if up is not None: R.fit(side, plain(w), z=2.70, height=up - 2.70, **k)      # on the highest floor the walls end at the ceiling
    yc = (Y_IN + Y_OUT) / 2; L = Y_OUT - Y_IN
    with R.at("staff_stairs", STAFF_X["stairs"], yc, -90, -L / 2, L / 2, -1.25, 1.25):                 # x runs from the back of the hotel to the corridor, y to the service room
        dx, ox = yc - STAFF["door"], yc - SIDE_DOOR
        R.fit("left", plain(2.50), height=up or R.h)
        tall("back", doors_in(R.x0, R.x1, [(dx, DOOR)]), L, half=True); tall("front", doors_in(R.x0, R.x1, [(ox, DOOR)] if outside else []), L)
        tall("right", doors_in(-1.25, 1.25, [(0, DOOR)]), 2.5, half=True)
        front, arrive = flights(R, up, down, skirt=False)
        for side, a, ds in (("back", arrive, [dx]), ("front", front + .02, [ox] if outside else []), ("right", -1.25, [0])):
            for m in ds + [None]:
                lo, hi = a, (R.x1 if side != "right" else 1.25) if m is None else m - .529
                if hi - lo > .004: R.piece(side, "skirting", lo, hi)
                a = None if m is None else m + .529
        if outside: R.door("front", "fire-door", ox, inside=True, name="staff_entrance"); R.on("front", "exit-sign-door", ox, 2.24)      # it opens in, the steel door outside opens out
        R.on("right", "floor-number-plate", .92, 1.62); R.number("right", number, .92, 1.67, .0184, .15)
    x0, x1 = STAFF["room"]; y1 = STAFF["lift_y"]
    with R.at(cell, 0, 0, 0, x0, x1, Y_IN, y1):
        X = STAFF_X["room"]
        R.fit("front", doors_in(x0, x1, [(X, DOOR)]), half=True, skirting=True); R.fit("back", doors_in(x0, x1, [(X, DOOR)]))
        R.fit("left", doors_in(Y_IN, y1, [(STAFF["door"], DOOR)]), half=True, skirting=True); R.fit("right", doors_in(Y_IN, y1, [(LAUNDRY_DOOR, DOOR)] if laundry else []), half=True, skirting=True)
        R.cover("floor-lobby", (2.4, 2.4), "floor"); R.cover("ceiling-grid-led", (2.4, 2.4), "ceiling", R.h)
        R.on("back", "lift-doors", X, .001, name="lift_doors_3"); R.on("back", "lift-cabin", X, out=-.115, name="lift_cabin_3")
        R.on("back", "lift-buttons", x1 - .06, 1.02)
        R.door("left", "fire-door", STAFF["door"])
        R.patch("floor-lobby", (2.4, 2.4), x0 - T + UNDER, x0 - UNDER, STAFF["door"] - .47, STAFF["door"] + .47, "floor_staff_way")
        if laundry:
            R.door("right", "swing-door", LAUNDRY_DOOR); R.patch("floor-lobby", (2.4, 2.4), x1 + UNDER, x1 + T - UNDER, LAUNDRY_DOOR - .47, LAUNDRY_DOOR + .47, "floor_laundry_door")
        furnish(R)
HIGH = ("glass_top", "head", "rail_upper", "jamb_left", "jamb_right")           # the part of the sliding entrance above its panel, left out where the wall is lower
