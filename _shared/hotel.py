"""The plan that every floor of the hotel shares, so that floors, lifts and stairs line up inside the building.

Seen from above: x runs along the building, the front of the hotel is on the low side of y. A corridor 1.80 m wide runs down the middle.
There are four units of rooms on each side, 4.80 m wide and 7.32 m deep, and a middle part C of 5.40 m. At the back, C holds the lift lobby, two lifts and the stairs.

        U1 back | U2 back |  lifts and stairs  | U3 back | U4 back
        ------------------- corridor --------------------------------
        U1 front | U2 front |      C front     | U3 front | U4 front
"""
from assemble import *

CW, T = .90, .12                                               # half the width of the corridor, thickness of a wall
UNITS = {"U1": (-12.54, -7.74), "U2": (-7.62, -2.82), "C": (-2.70, 2.70), "U3": (2.82, 7.62), "U4": (7.74, 12.54)}
Y_IN, Y_OUT = CW + T, 8.34                                     # rooms run from here to here on both sides
RISE, GROUND_RISE = 3.20, 4.20                                 # from a floor to the next one, and from the ground floor to the first
LOBBY, STAIR_Y = 3.30, 5.84                                    # back wall of the lobby, front of the stair room
LIFTS, FIRE_X = (-1.80, 0.0), 1.50


def plain(w): return [("wall-plain", 1.2, w / n) for n in [max(1, round(w / 1.2))] for _ in range(n)]


def lobby(R, number, up=RISE, down=None, y0=CW):
    """The lift lobby with its lifts, the way to the stairs and the stair room. number = what the plate says; up and down = metres to the next floor
    (down=None: the floor is closed, there is nothing below); y0 = where its side walls start. Its nodes are named core."""
    x0, x1 = UNITS["C"]
    with R.at("lobby", 0, 0, 0, x0, x1, CW, LOBBY):
        R.zone(x0, x1, y0, LOBBY); sides = plain(LOBBY - y0)
        for s in ("left", "right"): R.fit(s, sides, half=True, skirting=True, cornice=True, ends=(False, True))
        R.zone(x0, x1, CW, LOBBY)
        door = ("wall-door", 1.2, 1.2)
        R.fit("back", [("wall-plain", 1.2, .3), door, ("wall-plain", 1.2, .6), door, ("wall-plain", 1.2, .3), door, ("wall-plain", 1.2, .6)], skirting=(0, 2, 4, 5, 6), cornice=True)
        way = dict(open=dict(front=.0005 - UNDER))             # the corridor's floor and ceiling run on that far
        R.cover("floor-lobby", (2.4, 2.4), "floor", **way); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h, **way)
        for i, x in enumerate(LIFTS):
            R.on("back", "lift-doors", x, .001, name=f"lift_doors_{i+1}"); R.on("back", "lift-cabin", x, out=-.115, name=f"lift_cabin_{i+1}")
        R.on("back", "lift-buttons", -.90, 1.02)
        R.on("back", "floor-number-plate", -.90, 1.78); R.number("back", number, -.90, 1.83, .0184, .15)
        R.on("back", "fire-door", FIRE_X, out=-.06, name="fire_door"); R.on("right", "exit-sign", 2.95, 2.24)
        R.patch("floor-lobby", (2.4, 2.4), FIRE_X - .47, FIRE_X + .47, LOBBY + UNDER, LOBBY + T - UNDER, "floor_fire_door")
        R.on("left", "lift-directory", 2.10, 1.55)
        R.on("back", "fire-extinguisher", 2.42, .60)
        R.put("planter", x0 + .42, CW + .55)
        for x in (-1.35, 1.35): R.put("ceiling-light", x, 2.10, R.h + .072, 0, "ceiling")
        R.on("right", "canvas-art", 2.10, 1.45)
        R.put("tub-armchair", 2.26, 2.10, 0, -90)
    stairs_room(R, number, up, down)


def stairs_room(R, number, up=RISE, down=None):
    x0, x1 = UNITS["C"]; top = up - .20                        # the ceiling here is the underside of the next floor
    key = "stairs-ground" if up > RISE else "stairs-upper"
    front = x0 + .01 + (4.002 if up > RISE else 3.44)          # where the first step stands
    arrive = None if down is None else x0 + .01 + (4.002 if down > RISE else 3.44)
    with R.at("stairs", 0, 0, 0, x0, x1, STAIR_Y, Y_OUT):
        s = R.put(key, (x0 + .01 + front) / 2, (STAIR_Y + Y_OUT) / 2, 0, 90, name="stairs_up"); s.scale.x = 1.033       # from wall to wall
        H = dict(height=up)
        R.fit("left", plain(2.50), half=down is not None, ends=(True, True), **H); R.fit("back", plain(x1 - x0), **H)
        R.on("right", "floor-number-plate", 7.55, 1.62); R.number("right", number, 7.55, 1.67, .0184, .15)
        # floor on this level, and the ceiling over it
        ym = (STAIR_Y + Y_OUT) / 2
        if down is None:
            # under the upper flight a low wall stops you before you bump your head
            bpy.context.view_layer.update(); x = front - .2
            while x > x0 + .3:
                hit, at, *_ = bpy.context.scene.ray_cast(bpy.context.evaluated_depsgraph_get(), Vector((x, Y_OUT - .5, .3)), Vector((0, 0, 1)))
                if hit and at.z < 2.02: break
                x -= .02
            w = R.put("wall-plain", x, (ym + Y_OUT) / 2 + .03, 0, 90, "wall_back", name="wall_under_stairs"); w.scale = ((Y_OUT - ym - .06) / 1.2, .5, (at.z + .02) / 2.70)
            R.piece("back", "skirting", x, x1)
            R.patch("floor-lobby", (2.4, 2.4), front + .06, x1 + UNDER, STAIR_Y, Y_OUT + UNDER, "floor_stairs")
            R.patch("floor-lobby", (2.4, 2.4), x0 - UNDER, front + .06, STAIR_Y, Y_OUT + UNDER, "floor_under_stairs")
        else:
            R.piece("back", "skirting", arrive + .10, x1)
            R.patch("floor-lobby", (2.4, 2.4), front - .03, x1 + UNDER, STAIR_Y, ym, "floor_foot"); R.patch("floor-lobby", (2.4, 2.4), arrive + .098, x1 + UNDER, ym, Y_OUT + UNDER, "floor_arrival")
            s = R.put("stairs-ground" if down > RISE else "stairs-upper", (x0 + .01 + arrive) / 2, ym, -down, 90, name="stairs_down"); s.scale.x = 1.033
        R.patch("ceiling-room", (2.4, 2.4), front + .098, x1 + UNDER, STAIR_Y, Y_OUT + UNDER, "ceiling_stairs", top, "ceiling")
        R.put("ceiling-light", (front + .1 + x1) / 2, ym, top + .072, 0, "ceiling")
    # the way in from the fire door
    with R.at("stairs_way", 0, 0, 0, .90, x1, LOBBY + T, STAIR_Y):
        R.zone(.90, x1, LOBBY + T, Y_OUT); R.fit("right", plain(Y_OUT - LOBBY - T), half=True, height=up, skirting=True)
        R.zone(.90, x1, LOBBY + T, STAIR_Y); R.fit("left", plain(STAIR_Y - LOBBY - T), half=True, height=up, skirting=True, ends=(True, False))
        R.cover("floor-lobby", (2.4, 2.4), "floor", open=dict(back=.0005)); R.patch("ceiling-room", (2.4, 2.4), .90 - UNDER, x1 + UNDER, LOBBY + T - UNDER, STAIR_Y + .001, "ceiling_way", top, "ceiling")
        R.put("ceiling-light", 1.80, 4.60, top + .072, 0, "ceiling")
        w = R.on("front", "wall-door", FIRE_X, 0, out=.001); w.scale.y = .02
        for lo, hi in ((.90, FIRE_X - .529), (FIRE_X + .529, x1)): R.piece("front", "skirting", lo, hi)
        w = R.on("front", "wall-plain", 1.80, 2.70, out=.001); w.scale = (1.5, .02, (up - 2.70) / 2.70); w = R.on("front", "wall-plain", 2.40, 0, out=.001); w.scale = (.5, .02, 1)
    with R.at("stairs", 0, 0, 0, x0, .90, STAIR_Y, Y_OUT):     # the wall between the stairs and the lift shaft; it faces the stairs
        R.fit("front", plain(3.60), height=up, ends=(True, False))
