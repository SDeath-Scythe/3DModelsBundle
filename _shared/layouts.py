"""The furniture of the rooms, as functions, so that a whole floor can hold them. Each one is called inside `with R.at(...)`
and uses that room's own coordinates. The single rooms in rooms/ keep their own scripts."""
from hotel import *

W, D, DN, O, M, TL, TD = "wall-plain", "wall-door", "wall-door-narrow", "wall-wood", "wall-marble", "wall-tiled", "wall-tiled-door"


def span(key, w, own=1.2): n = max(1, round(w / own)); return [(key, own, w / n)] * n


def see_through(R):
    """The blue glass of the building is a mirror from the street. On a floor you stand inside, so there it lets you look out."""
    for m in {s.material for o in bpy.data.collections[R.key].objects if o.type == "MESH" for s in o.material_slots if s.material}:
        if m.name.startswith("glass_blue"):
            b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (.32, .52, .68, 1); b.inputs["Metallic"].default_value = 0; b.inputs["Alpha"].default_value = .30
            m.name = "glass_see_through"; m.use_backface_culling = False; m.surface_render_method = "BLENDED"


def lounge_group(R, x, y, turn=0):
    """Two lounge chairs with a side table between them, facing the way `turn` says."""
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    for k in (-1, 1): R.put("lounge-chair", x + k * .72 * c, y + k * .72 * s, 0, turn)
    R.put("side-table", x, y)


def laid_table(R, x, y, i=0):
    R.put("dining-table", x, y)
    for dx, dy, t in ((0, -.52, 180), (0, .52, 0), (-.52, 0, 90), (.52, 0, -90)): R.put("dining-chair", x + dx, y + dy, 0, t)
    for k, t in ((-1, 0), (1, 180)):
        R.put("plate-setting", x + k * .035, y + k * .228, .7503, t)
        R.put("water-goblet", x - k * .305, y + k * .115, .7503, t); R.put("cup-and-saucer", x - k * .300, y + k * .275, .7503, t - 35)
    R.put("cruet-set", x - .085, y, .7503, 0); R.put("bud-vase", x + .075, y, .7503, 40 * i)


def toilets(R, men):
    """A public toilet 2.34 m wide. The door is in the front wall, the cubicles stand at the back."""
    w, yb = R.x1 - R.x0, R.y1
    c = w / 2
    for i in range(2):
        o = R.put("toilet-cubicle", R.x0 + c * (i + .5), yb, 0, 0); o.scale.x = c / 1.2
        R.put("toilet", R.x0 + c * (i + .5) - .02, yb)
    side, sg = ("left", 1) if men else ("right", -1)
    s0 = R.y0 + 1.55
    for i in range(2):
        R.on(side, "basin", s0 + .80 * i); R.on(side, "mirror-shelf", s0 + .80 * i, 1.22)
    other = "right" if men else "left"
    if men:
        for i in range(2): R.on(other, "urinal", s0 - .1 + .80 * i); R.on(other, "urinal-screen", s0 - .47 + .80 * i, .20)
    R.on(other, "hand-dryer", R.y0 + .95 if not men else R.y0 + 2.95, 1.18)
    R.put("floor-bin", (R.x1 - .20) if men else (R.x0 + .20), R.y0 + (.55 if men else .30))
    for y in (R.y0 + .9, R.y0 + 2.4, yb - .75): R.put("ceiling-light", (R.x0 + R.x1) / 2, y, R.h + .072, 0, "ceiling")


def lining(R, x, y, turn, w=.12, h=2.70, z=0, group="furniture"):
    """A thin walnut board on the bare end of a wall. x, y = the middle of the bare end, turn = the way it faces (0 = to the front of the hotel)."""
    t = math.radians(turn); o = R.put("wall-wood", x + .014 * math.sin(t), y - .014 * math.cos(t), z, turn, group); o.scale = (w / 1.2, .1, h / 2.70)
    return o


# ---- the rooms of the middle floor. Each function builds walls, floor, ceiling and furniture of one room in the room's own coordinates;
# its box is set by `with R.at(...)`. The side to the corridor shares its wall with the corridor (each gets half).
WP, WW = "wall-plain", "wall-window"
DOOR = ("wall-door", 1.2, 1.2)


def window(R, side, s):
    """A window with curtains in a wall-window section."""
    R.on(side, "window", s, .6205, out=-.066); R.on(side, "curtains", s)


def with_windows(length, mids):
    """Wall sections from low to high with a window section round each of `mids`, measured from the low end."""
    out, a = [], 0
    for m in mids: out += span(WP, m - 1.2 - a) + [(WW, 2.4, 2.4)]; a = m + 1.2
    return out + span(WP, length - a)


def with_door(length, m, key=WP):
    return span(key, m - .6) + [DOOR] + span(key, length - m - .6)


def meeting(R):
    """4.80 x 7.32. The door is in the front wall, the window in the back wall. The screen hangs beside the door."""
    x0, x1, y0, y1 = R.x0, R.x1, R.y0, R.y1
    R.fit("back", with_windows(4.8, [2.4]), skirting=True, cornice=False); window(R, "back", 0)
    R.fit("front", with_door(4.8, 4.2), half=True, skirting=True, cornice=True)
    R.fit("left", plain(7.32), half=True, skirting=True, cornice=True); R.fit("right", plain(7.32), skirting=True, cornice=True)
    R.cover("floor-room", (2.4, 2.4), "floor"); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h)
    R.on("front", "tv", -.35, 1.10); R.on("left", "split-ac", 0, 2.18)
    R.on("right", "canvas-art", .2, 1.45)
    R.put("planter", -1.95, 3.0); R.put("flip-chart", -1.85, -2.75, 0, 208)

    def cut_skirt(o, *ends):                               # take the cloth off an end that meets another table
        for c in o.children:
            if "skirt" not in c.name: continue
            c.data = c.data.copy(); bm = bmesh.new(); bm.from_mesh(c.data)
            for e in ends: bmesh.ops.bisect_plane(bm, geom=[*bm.verts, *bm.edges, *bm.faces], plane_co=(e * .8995, 0, 0), plane_no=(e, 0, 0), clear_outer=True)
            bm.to_mesh(c.data); bm.free()
    U0, Y = -.12, .20
    for sx, t in ((1, -90), (-1, 90)):
        cut_skirt(R.put("meeting-table", U0 + .78 * sx, Y + .55, 0, t), sx)
        cut_skirt(R.put("meeting-table", U0 + .78 * sx, Y - 1.25, 0, t), -sx)
    R.put("meeting-table", U0, Y + 1.85)
    for i, y in enumerate((1.0, .10, -.80, -1.70)):
        R.put("office-chair", U0 + 1.35, Y + y, 0, -90, pose={"swivel": (0, 0, 7 if i < 2 else -5)}); R.put("office-chair", U0 - 1.35, Y + y, 0, 90, pose={"swivel": (0, 0, -6 if i < 2 else 8)})
        for s in (-1, 1): R.put("notepad", U0 + s * .80, Y + y, .7503, -90 * s)
        for s in (-1, 1): R.put("water-bottle", U0 + s * .68, Y + y + .20, .7503, 60 * i)
    for x in (-.45, .45): R.put("office-chair", U0 + x, Y + 2.42); R.put("notepad", U0 + x, Y + 1.88, .7503); R.put("water-bottle", U0 + x + .2, Y + 1.76, .7503)
    for y in (-2.2, 0, 2.2): R.put("ceiling-light", 0, y, R.h + .072, 0, "ceiling")


def gym(R):
    """7.32 x 4.80. The door is in the left wall, the window in the right one, mirrors on the back."""
    R.fit("back", span("mirror-wall", 7.32), half=True)
    R.leave_out("socket", keep=(1, 4))
    R.fit("left", with_door(4.8, 1.2), half=True, skirting=True, cornice=True)
    R.fit("right", with_windows(4.8, [2.4]), skirting=True); window(R, "right", 0)
    R.fit("front", plain(7.32), half=True, skirting=True, cornice=True)
    R.cover("floor-wood", (2.4, 2.4), "floor"); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h)
    R.on("front", "split-ac", 1.2, 2.18); R.on("front", "wall-clock", 2.7, 1.75); R.on("front", "canvas-art", -1.2, 1.45)
    for x in (2.60, 1.40): R.put("treadmill", x, 1.12)
    R.put("cross-trainer", .30, 1.12); R.put("exercise-bike", -.75, 1.40, 0, 180); R.put("weight-bench", -2.00, .75, 0, 180)
    R.put("dumbbell-rack", -3.25, 1.95); R.put("exercise-ball", -.50, -2.05); R.put("planter", 3.2, -1.95)
    R.put("water-cooler", -1.95, R.y0 + .22, 0, 180); R.put("towel-stack", 1.2, -1.94, .7503); R.put("dining-table", 1.2, -1.94)
    for x in (-2.44, 0, 2.44): R.put("ceiling-light", x, 0, R.h + .072, 0, "ceiling")


def bookcase(R, i, *at):
    """Every case holds the same four rows of books, each in its own order, and every second case has them mirrored."""
    rows, level = ("1234", "3142", "2413", "4321", "1432", "3214", "4123"), (.810, 1.170, 1.525, 1.880)
    for c in R.on(at[0], "bookcase", at[1]).children_recursive:
        n = c.name.split("/")[-1]
        if not n.startswith("books_") or n == "books_cupboard": continue
        k = "2" if n == "books_lying" else n[-1]
        c.location.z += level[rows[i].index(k)] - level[int(k) - 1]
        if i % 2: c.location.x *= -1; c.scale.x = -1


def library(R):
    """7.32 x 4.80. The window is in the left wall, the door in the right one. Bookcases on the back and the front."""
    B = 1.283
    R.fit("back", plain(7.32), half=True, cornice=True); R.fit("front", plain(7.32), skirting=(0, 1, 2), cornice=True)
    R.fit("left", with_windows(4.8, [2.4]), skirting=True); window(R, "left", 0)
    R.fit("right", with_door(4.8, 1.2), half=True, skirting=True, cornice=True)
    R.cover("floor-wood", (2.4, 2.4), "floor"); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h)
    for i in range(5): bookcase(R, i, "back", (i - 2) * B)
    for i in range(4): R.on("back", "bookcase-filler", (i - 1.5) * B)
    F = .75
    for i in (0, 1): bookcase(R, 5 + i, "front", F + (i - .5) * B)
    R.on("front", "bookcase-filler", F)
    for lo, hi in ((R.x0, -2 * B - .600), (2 * B + .600, R.x1)): R.piece("back", "skirting", lo, hi)
    R.put("library-ladder", -1.55, R.y1 - .422)
    SX, SY = .60, .10
    R.put("rug", SX, SY); R.put("coffee-table", SX, SY, .013, 90)
    R.put("leather-armchair", SX - 1.10, SY, 0, 84); R.put("leather-armchair", SX + 1.10, SY, 0, -84)
    R.put("book-stack", SX + .08, SY - .30, .4335, 12); R.put("open-book", SX - .10, SY + .15, .4335, 82)
    for y in (-.55, .2502): R.put("dining-table", -2.68, y)
    for y in (-.55, .25): R.put("dining-chair", -2.08, y, 0, -90)
    R.put("open-book", -2.56, .30, .7503, 90); R.put("book-stack", -2.84, -.20, .7503, 40)
    R.put("globe", -3.0, 1.05, 0, 25); R.put("newspaper-rack", -1.15, -2.10, 0, 180); R.put("planter", -3.15, -1.9)
    R.on("front", "canvas-art", -2.10, 1.45); R.on("right", "wall-clock", .60, 1.80); R.put("tub-armchair", 3.18, .75, 0, -90)
    for x in (-2.44, 0, 2.44): R.put("ceiling-light", x, 0, R.h + .072, 0, "ceiling")


def laundry(R):
    """4.80 x 7.32. The door is in the front wall, the machines stand on the tiled back wall. There is no window."""
    y0, y1 = R.y0, R.y1
    R.fit("back", span("wall-tiled", 4.8)); R.fit("front", with_door(4.8, 4.2), half=True, skirting=True)
    R.fit("left", plain(7.32), half=True, skirting=True); R.fit("right", plain(7.32), half=True, skirting=True)
    R.cover("floor-room", (2.4, 2.4), "floor"); R.cover("ceiling-grid-led", (2.4, 2.4), "ceiling", R.h)
    for i in range(3): R.put("washing-machine", -1.40 + .62 * i, y1 - .345); R.put("tumble-dryer", .46 + .62 * i, y1 - .345)
    for k, y in enumerate((y1 - 1.45, y1 - 2.70, y1 - 3.95)):
        s = R.put("laundry-shelf", -2.13, y, 0, 90)
        for c in s.children_recursive if k % 2 else ():              # every second shelf holds the same things in other places
            n = c.name.split("/")[-1]
            if c.parent != s: continue
            if n.startswith("sheets_"): c.location.z += .440
            elif n.startswith(("towels_", "jug_")): c.location.z -= .440
            elif n.startswith("basket_1"): c.location.x += .570
            elif n.startswith("basket_2"): c.location.x -= .570
    for i in range(3): R.put("dining-table", 1.98, 1.80 - .8002 * i)          # the folding table
    for i, y in enumerate((2.0, 1.45, .55)): R.put("towel-stack", 1.98, y, .7503, -90)
    R.put("ironing-board", -.10, -.70, 0, 4); R.put("laundry-cart", .05, 1.45, 0, 8); R.put("laundry-cart", 2.02, -.85, 0, 90)
    R.put("housekeeping-cart", -2.09, -1.95, 0, 90); R.put("housekeeping-cart", -.70, y0 + .30, 0, 0)
    R.on("right", "wall-clock", -1.8, 1.80); R.on("front", "fire-extinguisher", .85, .60)


def event_hall(R):
    """7.32 x 9.72. The windows are in the right wall, the doors in the left one, the stage at the back."""
    x0, x1, y0, y1 = R.x0, R.x1, R.y0, R.y1
    R.fit("back", plain(7.32), skirting=True); R.fit("front", plain(7.32), half=True, skirting=True)
    R.fit("right", with_windows(9.72, [2.4, 7.32]), skirting=True)
    for y in (-2.46, 2.46): window(R, "right", y)
    R.fit("left", with_door(9.72, 1.2), half=True, skirting=True)
    R.cover("floor-lobby", (2.4, 2.4), "floor"); R.cover("ceiling-grid-led", (2.4, 2.4), "ceiling", R.h)
    for y in (-2.6, .8): R.put("cassette-ac", 0, y, R.h, group="ceiling")
    SY, SH = y1 - 1.245, .400
    R.put("stage", 0, SY); R.put("stage-steps", .37, SY - 1.222); R.on("back", "projector-screen", 0, .935)
    R.put("head-table", -1.35, SY - .45, SH)
    for x in (-1.85, -.85): R.put("banquet-chair", x, SY + .02, SH); R.put("water-bottle", x + .28, SY - .42, SH + .7495)
    R.put("lectern", 1.75, SY - .55, SH); R.put("flip-chart", -3.02, 3.30, 0, 28); R.put("planter", x1 - .40, y1 - .40)
    for tx, ty in ((-1.90, .55), (1.90, .55), (1.90, -2.75)):
        R.put("banquet-table", tx, ty)
        for k in range(6):
            t = math.radians(90 + 50 + k * 52); c, s = math.cos(t), math.sin(t)
            R.put("banquet-chair", tx + 1.04 * c, ty + 1.04 * s, 0, math.degrees(t) - 90)
            R.put("notepad", tx + .53 * c, ty + .53 * s, .7495, math.degrees(t) + 90)
            u = t + .33; R.put("water-bottle", tx + .55 * math.cos(u), ty + .55 * math.sin(u), .7495, 40 * k)
    # by the door: a table with water and cups, and two covered chairs
    R.put("dining-table", -.90, y0 + .42); R.put("paper-cups", -.98, y0 + .45, .7503)
    for i in range(4): R.put("water-bottle", -.72 + .09 * (i % 2), y0 + .30 + .09 * (i // 2), .7503, 70 * i)
    R.put("water-cooler", -1.75, y0 + .22, 0, 180); R.put("planter", x0 + .40, y0 + .40)
    R.on("front", "wall-clock", 1.9, 1.90); R.on("front", "canvas-art", -.90, 1.45); R.on("left", "canvas-art", -1.4, 1.45)
    for y in (-1.75, -1.10): R.put("covered-chair", x0 + .38, y, 0, 90)


def billiards(R):
    """9.72 x 7.32. The door is in the front wall, the windows in the back one."""
    x0, x1, y0, y1 = R.x0, R.x1, R.y0, R.y1
    R.fit("back", with_windows(9.72, [2.4, 7.32]), skirting=True)
    for x in (-2.46, 2.46): window(R, "back", x)
    R.fit("front", with_door(9.72, 9.12), half=True, skirting=True)
    R.fit("left", plain(7.32), half=True, skirting=True); R.fit("right", plain(7.32), skirting=True)
    R.cover("floor-lobby", (2.4, 2.4), "floor"); R.cover("ceiling-grid", (2.4, 2.4), "ceiling", R.h)
    for x in (-3.0, 0.6): R.put("cassette-ac", x, .9, R.h, group="ceiling")
    for x in (-2.35, 1.55): R.put("pool-table", x, -1.40); R.put("billiard-lamp", x, -1.40, R.h, group="ceiling")
    R.on("left", "cue-rack", -1.40, .42); R.on("front", "cue-rack", -.65, .42)
    SX = -2.46
    R.put("rug", SX, 1.95); R.put("leather-sofa", SX, 2.95); R.put("coffee-table", SX, 1.85, .013)
    R.put("leather-armchair", SX - 1.62, 1.85, 0, 78); R.put("leather-armchair", SX + 1.62, 1.85, 0, -78)
    R.put("bar-counter", x1 - 1.25, 2.05, 0, -90)
    for y in (1.30, 2.05, 2.80): R.put("bar-stool", x1 - 2.0, y, 0, 90)
    R.put("coffee-machine", x1 - 1.27, 2.95, 1.0803, -90)
    for i in range(4): R.put("cup-and-saucer", x1 - 1.18 - .17 * (i % 2), 2.42 - .17 * (i // 2), 1.0803, 35 * i)
    R.on("right", "canvas-art", 2.05, 1.45); R.on("back", "canvas-art", 0, 1.45); R.on("front", "wall-clock", 2.6, 1.80); R.on("front", "canvas-art", -3.1, 1.45)
    R.put("planter", x0 + .42, y1 - .42); R.put("planter", .9, y1 - .42); R.put("round-table", x1 - .45, -1.2)


def corridor(R, front, back, arts=()):
    """The corridor from end to end, open to the lift lobby at the back and to the lounge at the front.
    front, back = [(x of the door, its number), ...]; arts = [(side, x), ...] for the pictures."""
    XL, XR = UNITS["U1"][0], UNITS["U4"][1]; c0, c1 = UNITS["C"]
    with R.at("corridor", 0, 0, 0, XL, XR, -CW, CW):
        for side, doors in (("front", front), ("back", back)):
            for x0, x1 in ((XL, c0), (c1, XR)):
                R.zone(x0, x1, -CW, CW); out, a = [], x0
                for x, _ in sorted(d for d in doors if x0 < d[0] < x1): out += span(WP, x - .6 - a) + [DOOR]; a = x + .6
                R.fit(side, out + span(WP, x1 - a), half=True, skirting=True, cornice=True, ends=(x0 < 0, x0 > 0))
                s = -1 if x0 < 0 else 1                       # skirting and cornice go round the corner of the opening
                for what, d, z in (("skirting", .014, 0), ("cornice", .12, R.h)): R.piece(side, what, *sorted((s * 2.7, s * (2.7 - d))), z)
            R.zone(XL, XR, -CW, CW)
            for x, num in doors:
                R.door(side, "room-door", x); sg = 1 if side == "back" else -1
                R.on(side, "room-number-plate", x - .74 * sg, 1.55); R.number(side, num, x - .74 * sg, 1.55, .0145)
                R.patch("floor-lobby", (2.4, 2.4), x - .47, x + .47, *sorted((sg * (CW + UNDER), sg * (CW + T - UNDER))), f"floor_door_{num}")
        for side in ("left", "right"): R.fit(side, [("wall-end", 1.8, 1.8)])
        n = 10; w = (XR - XL) / n
        for i in range(n):
            x = XL + w * (i + .5); o = R.put("floor-corridor", x, 0, 0, 90, "floor"); o.scale.y = w / 2.4 + .0005; o.scale.x = 1 + 2 * UNDER / 1.8 + .001
            o = R.put("ceiling-corridor", x, 0, R.h, 90, "ceiling"); o.scale.y = w / 2.4 + .0005; o.scale.x = 1 + 2 * UNDER / 1.8
            R.put("ceiling-light", x, 0, R.h + .072, 0, "ceiling")
        for side, x in arts: R.on(side, "wall-art-panel", x, 1.05)
        for x in (-2.98, 2.98): R.put("floor-bin", x, -.72)


def lounge(R):
    """The seats in front of the lifts, behind the tall glass of the building. Open to the corridor."""
    x0, x1 = UNITS["C"]
    with R.at("lounge", 0, 0, 0, x0, x1, -Y_OUT, -CW):
        n = Y_OUT - CW
        for s in ("left", "right"): R.fit(s, plain(n), half=True, skirting=True, cornice=True, ends=(True, False))
        R.fit("front", [(WP, 1.2, 1.1), (None, 0, 3.2), (WP, 1.2, 1.1)], skirting=True)
        o = R.put("glass-curtain-wall", 0, -Y_OUT - .06, 0, 0, "wall_front"); o.scale.z = R.h / 3.205
        way = dict(open=dict(back=.0005 - UNDER))
        R.cover("floor-lobby", (2.4, 2.4), "floor", **way); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h, **way)
        R.put("rug", 0, -4.75, 0, 90); R.put("sofa", -1.35, -4.75, 0, 90); R.put("sofa", 1.35, -4.75, 0, -90); R.put("coffee-table", 0, -4.75, .013, 90)
        R.put("open-book", .05, -4.95, .4333, 100); R.put("bud-vase", -.03, -4.45, .4333)
        lounge_group(R, 0, -7.35, 180); R.put("planter", x0 + .42, -7.85); R.put("planter", x1 - .42, -7.85)
        R.put("water-cooler", x1 - .22, -2.10, 0, -90); R.put("newspaper-rack", x0 + .26, -2.10, 0, 90)
        for s in ("left", "right"): R.on(s, "canvas-art", -4.75, 1.45)
        for y in (-2.4, -4.8, -7.0): R.put("ceiling-light", 0, y, R.h + .072, 0, "ceiling")


def middle_floor(R, number="1", up=RISE, down=GROUND_RISE):
    u = {k: sum(v) / 2 for k, v in UNITS.items()}; yc, half = (Y_IN + Y_OUT) / 2, (Y_OUT - Y_IN) / 2; big = (u["U3"] + u["U4"]) / 2
    lobby(R, number, up, down); lounge(R)
    corridor(R, [(-11.94, number + "01"), (-6.42, number + "02"), (4.02, number + "03")], [(-11.34, number + "06"), (-3.42, number + "05"), (11.94, number + "04")],
             [("front", -9.2), ("front", -4.4), ("front", 6.6), ("front", 9.6), ("back", -8.6), ("back", -5.6), ("back", 4.6), ("back", 8.0)])
    for cell, f, x, y, t, w, d in (("meeting_room", meeting, u["U1"], -yc, 180, 2.4, half), ("gym", gym, u["U2"], -yc, -90, half, 2.4), ("event_hall", event_hall, big, -yc, -90, half, 4.86),
                                   ("library", library, u["U1"], yc, -90, half, 2.4), ("laundry_room", laundry, u["U2"], yc, 0, 2.4, half), ("billiard_room", billiards, big, yc, 0, 4.86, half)):
        with R.at(cell, x, y, t, -w, w, -d, d): f(R)


# ---- the bedroom floors. A unit is 7.32 m deep and 4.80 m wide: x runs from the window (left) to the corridor (right).
BX, HALL = 1.20, -.06                                              # middle of the wall behind the bedroom, middle of the wall between bathroom and hall


def bathroom(R, x0, x1, y0, y1):
    """2.40 x 2.40. The door is in the front wall; basin on the left, toilet on the right, shower at the back."""
    R.zone(x0, x1, y0, y1); t = lambda n: [("wall-tiled", 1.2, 1.2)] * n
    R.fit("front", [("wall-tiled-door", 1.2, 1.2)] + t(1), half=True)
    for s in ("left", "right", "back"): R.fit(s, t(2), half=True)
    R.cover("floor-room", (2.4, 2.4), "floor"); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h)
    sx, sy = x1 - .4, y1 - .6
    R.put("shower-tray", sx, sy, 0, -90); R.put("shower-screen", sx - .3735, sy, .075, -90)
    R.put("shower-panel", x1 - .3775, sy - .589, .075, 180); R.on("back", "shower-set", sx)
    R.put("toilet", x1, y0 + .55, 0, -90)
    yb = y0 + 1.42
    R.on("left", "basin", yb); R.on("left", "mirror-shelf", yb, 1.22); R.on("left", "towel-ring", yb + .55, 1.30)
    R.on("back", "hairdryer", x0 + .28, 1.42); R.on("back", "wall-hook", x0 + .98, 1.78); R.on("back", "bathrobe", x0 + .98, 1.78)
    R.put("ceiling-light", (x0 + x1) / 2, (y0 + y1) / 2, R.h + .072, 0, "ceiling")


def bed_side(R, twin, bx):
    """The bedroom half of a unit: beds against the back wall, desk and screen on the front wall, seats at the window."""
    y1, HB = R.y1, .015; by = y1 - HB - 1.033
    if twin:
        for x in (bx - .85, bx + .85): R.on("back", "headboard-twin", x, out=HB); R.put("single-bed", x, by); R.on("back", "reading-lamp", x, 1.32)
        R.put("bedside-table", bx, y1 - HB - .315); R.put("telephone", bx, y1 - HB - .29, .5205); R.put("slippers", bx, 1.12)
    else:
        R.on("back", "headboard-double", bx, out=HB); R.put("double-bed", bx, by)
        for s in (-1, 1):
            R.put("bedside-table", bx + s * 1.235, y1 - HB - .29)
            R.on("back", "reading-lamp", bx + s * 1.02, 1.32, pose={"lamp_head": (0, 0, -28)} if s > 0 else None)
        R.put("telephone", bx + 1.235, y1 - HB - .27, .5205); R.put("slippers", bx - 1.24, .98, 0, -90)
    R.on("back", "canvas-art", bx, 1.50 if twin else 1.45); R.put("rug", bx, -.62)
    R.on("left", "window", 0, .6205, out=-.066); R.on("left", "curtains", 0)


def wardrobe(R, x, y, turn):
    """The wardrobe with towels, a safe and toiletries in its open shelves."""
    R.put("wardrobe", x, y, 0, turn); c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    for key, i, out in (("towel-stack", 1, 0), ("room-safe", 2, 0), ("toiletries", 3, .12)):
        lx, ly = .664, -out; R.put(key, x + c * lx - s * ly, y + s * lx + c * ly, .092 + .356 * i + .0115, turn)


def corner(R, x0, b0, x1, y, y1):
    """The wall between bedroom and bathroom. It runs on round the corner to the hall, where a wall 12 cm thick stands at y."""
    R.zone(x0, b0, y + HALL, y1); R.fit("right", plain(y1 - y - HALL), half=True, skirting=True, cornice=True, ends=(False, True))
    R.piece("right", "skirting", y + 2 * HALL - .014, y + HALL); R.piece("right", "cornice", y + 2 * HALL - .12, y + HALL, R.h)
    R.zone(b0 - .12, x1, y - 2, y + 2 * HALL); R.piece("back", "skirting", b0 - .014, b0); R.piece("back", "cornice", b0 - .12, b0, R.h)


def bedroom(R, twin=False, party_front=True, party_back=True):
    """A guest room with its hall and bathroom. The door to the corridor is in the right wall."""
    x0, x1, y0, y1 = R.x0, R.x1, R.y0, R.y1; b0, b1 = BX - .06, BX + .06
    R.fit("back", plain(b1 - x0) + [(None, 0, x1 - b1)], half=party_back, skirting=(0, 3), cornice=True)
    R.fit("front", plain(7.32), half=party_front, skirting=True, cornice=True)
    R.fit("left", with_windows(4.8, [2.4]), skirting=True, cornice=(0, 2))
    R.zone(x0, b0, y0, y1)                                         # the bedroom
    R.cover("floor-room", (2.4, 2.4), "floor", open=dict(right=.0005)); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h, open=dict(right=.0005))
    corner(R, x0, b0, x1, 0, y1)
    R.zone(b0, x1, y0, 2 * HALL)                                   # the hall
    R.fit("back", [("wall-plain", 1.2, .12), ("wall-door-narrow", 1.2, 1.2), ("wall-plain", 1.2, 1.2)], half=True, skirting=True, cornice=True, ends=(False, True))
    R.fit("right", [(WP, 1.2, .6), DOOR, (WP, 1.2, .48)], half=True, skirting=True, cornice=True)
    R.cover("floor-room", (2.4, 2.4), "floor", open=dict(left=.0005)); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h, open=dict(left=.0005))
    dx = b1 + .6; R.door("back", "bathroom-door", dx)
    R.patch("floor-room", (2.4, 2.4), dx - .40, dx + .40, 2 * HALL + UNDER, -UNDER, "floor_doorway")
    R.put("ceiling-light", (b1 + x1) / 2, (y0 + 2 * HALL) / 2, R.h + .072, 0, "ceiling")
    bathroom(R, b1, x1, 0, y1)
    R.zone(x0, x1, y0, y1)
    bx = -1.50 if twin else -1.05; bed_side(R, twin, bx)
    wardrobe(R, b0 - .32, .92, -90)
    fx = -1.35
    R.put("desk", fx, y0 + .27, 0, 180); R.on("front", "tv", fx, 1.10); R.on("front", "split-ac", -2.6, 2.18)
    R.put("kettle-tray", fx + .33, y0 + .27, .7505, 180); R.put("minibar", fx + .87, y0 + .235, 0, 180, pose={"door": (0, 0, -88)})
    R.put("dining-chair", fx - .30, y0 + .72)
    if not twin: R.put("tub-armchair", x0 + .70, -.12, 0, 35)
    R.put("tub-armchair", x0 + .70, -1.72, 0, 145); R.put("round-table", x0 + .56, -.92)
    R.put("coat-stand", 1.05, y0 + .30); R.on("front", "oval-mirror", 2.05, 1.15); R.put("luggage-rack", 2.05, y0 + .26, 0, 180)
    for x in (-2.4, -.1): R.put("ceiling-light", x, -.55, R.h + .072, 0, "ceiling")


def apartment(R):
    """Two units with one front door: a living room with a kitchen, and a bedroom with a bathroom behind it. y runs from the bedroom's far wall to the kitchen wall."""
    x0, x1, y0, y1 = R.x0, R.x1, R.y0, R.y1; m = -.06, .06          # the wall between the two
    DX = x0 + .62                                                  # the door between them, beside the window
    # living room, y from m1 to y1
    R.zone(x0, x1, m[1], y1); c = (m[1] + y1) / 2
    narrow = [("wall-door-narrow", 1.2, 1.2)]
    R.fit("back", plain(7.32), half=True, skirting=(0, 1, 2), cornice=(0, 1, 2)); R.fit("left", with_windows(4.8, [2.4]), skirting=True, cornice=(0, 2))
    R.fit("right", with_door(4.8, 1.2), half=True, skirting=True, cornice=True)
    R.fit("front", [(WP, 1.2, .02)] + narrow + plain(6.10), half=True, skirting=True, cornice=True)
    R.cover("floor-room", (2.4, 2.4), "floor"); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h)
    R.on("left", "window", c, .6205, out=-.066); R.on("left", "curtains", c)
    K = x1 - 1.22; R.on("back", "kitchen-units", K); R.piece("back", "skirting", x0 + 7.32 / 6 * 3, K - 1.2)
    tx, ty = K - .55, c + .10
    R.put("dining-table", tx, ty)
    for dx, dy, t in ((0, .52, 0), (-.52, 0, 90), (0, -.52, 180), (.52, 0, -90)): R.put("dining-chair", tx + dx, ty + dy, 0, t)
    sx = -1.45
    R.put("rug", sx, c + .25, 0, 90); R.put("sofa", sx, c - 1.00, 0, 180); R.put("coffee-table", sx, c + .15, .014); R.put("open-book", sx + .1, c + .15, .4343, 20)
    R.on("back", "tv", sx, 1.10); R.put("planter", x0 + .40, y1 - .40); R.put("tub-armchair", sx + 1.45, c + .35, 0, -75); R.put("tub-armchair", x0 + .72, c + .35, 0, 75)
    R.on("right", "split-ac", c + .9, 2.18); R.on("front", "canvas-art", -1.45, 1.45); R.put("coat-stand", x1 - .30, m[1] + .30)
    for x in (-1.8, 1.6): R.put("ceiling-light", x, c, R.h + .072, 0, "ceiling")
    # bedroom, bathroom and a corner with the wardrobe
    b0, b1 = BX - .06, BX + .06; R.zone(x0, x1, y0, m[0]); c = (y0 + m[0]) / 2; h = c - .06
    R.fit("back", [(WP, 1.2, .02)] + narrow + plain(b1 - x0 - 1.22) + [(None, 0, x1 - b1)], half=True, skirting=(0, 1, 2, 3), cornice=True)
    R.fit("front", plain(7.32), skirting=True, cornice=True); R.fit("left", with_windows(4.8, [2.4]), skirting=True, cornice=(0, 2))
    R.door("back", "bathroom-door", DX); R.patch("floor-room", (2.4, 2.4), DX - .40, DX + .40, m[0] + UNDER, m[1] - UNDER, "floor_between")
    way = lambda s: dict(open={s: .0005})
    R.zone(x0, b0, y0, m[0]); R.cover("floor-room", (2.4, 2.4), "floor", **way("right")); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h, **way("right"))
    corner(R, x0, b0, x1, c, m[0])
    R.zone(b0, x1, y0, c - .12)
    R.fit("back", [("wall-plain", 1.2, .12)] + narrow + plain(1.2), half=True, skirting=True, cornice=True, ends=(False, True))
    R.fit("right", plain(2.28), half=True, skirting=True, cornice=True)
    R.cover("floor-room", (2.4, 2.4), "floor", **way("left")); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h, **way("left"))
    dx = b1 + .6; R.door("back", "bathroom-door", dx); R.patch("floor-room", (2.4, 2.4), dx - .40, dx + .40, c - .12 + UNDER, c - UNDER, "floor_doorway")
    bathroom(R, b1, x1, c, m[0])
    HB, bx = .015, -.62; by = m[0] - HB - 1.033; R.zone(x0, x1, y0, m[0])
    R.on("back", "headboard-double", bx, out=HB); R.put("double-bed", bx, by)
    for s in (-1, 1):
        R.put("bedside-table", bx + s * 1.235, m[0] - HB - .29); R.on("back", "reading-lamp", bx + s * 1.02, 1.32, pose={"lamp_head": (0, 0, -28)} if s > 0 else None)
    R.put("telephone", bx + 1.235, m[0] - HB - .27, .5205); R.put("slippers", bx - 1.24, c + .98, 0, -90)
    R.on("back", "canvas-art", bx, 1.45); R.put("rug", bx, c - .62); R.on("left", "window", c, .6205, out=-.066); R.on("left", "curtains", c)
    wardrobe(R, x1 - .32, y0 + 1.15, -90)
    R.put("desk", bx, y0 + .27, 0, 180); R.put("dining-chair", bx - .30, y0 + .72); R.on("front", "tv", bx, 1.10); R.on("front", "split-ac", bx - 1.6, 2.18)
    R.put("tub-armchair", x0 + .70, c - .55, 0, 60); R.put("round-table", x0 + .56, c - 1.40); R.on("front", "canvas-art", 2.0, 1.45)
    for x, y in ((-2.4, c - .55), (-.1, c - .55), ((b1 + x1) / 2, c - 1.25)): R.put("ceiling-light", x, y, R.h + .072, 0, "ceiling")


def bedroom_floor(R, number="2", up=RISE, down=RISE):
    u = {k: sum(v) / 2 for k, v in UNITS.items()}; yc, half = (Y_IN + Y_OUT) / 2, (Y_OUT - Y_IN) / 2
    lobby(R, number, up, down); lounge(R)
    n = lambda i: f"{number}{i:02d}"
    corridor(R, [(u["U1"] + 1.2, n(1)), (u["U2"] + 1.2, n(2)), (u["U3"] + 1.2, n(3))],
             [(u["U4"] - 1.2, n(4)), (u["U3"] - 1.2, n(5)), (u["U2"] - 1.2, n(6)), (u["U1"] - 1.2, n(7))],
             [("front", -11.2), ("front", -6.4), ("front", 4.3), ("front", 10.4), ("back", -8.9), ("back", -4.6), ("back", 6.4), ("back", 11.0)])
    for i, unit, side, twin in ((1, "U1", -1, False), (2, "U2", -1, True), (4, "U4", 1, True), (5, "U3", 1, False), (6, "U2", 1, False), (7, "U1", 1, True)):
        t = 90 if side < 0 else -90                                # the window looks out, the door goes to the corridor
        back_is_left = side < 0                                    # the wall with the beds is on the low side of x in front, on the high side at the back
        out_back = unit == ("U1" if back_is_left else "U4"); out_front = unit == ("U4" if back_is_left else "U1")
        with R.at(f"room_{i:02d}", u[unit], side * yc, t, -half, half, -2.4, 2.4): bedroom(R, twin, not out_front, not out_back)
    with R.at("room_03", (u["U3"] + u["U4"]) / 2, -yc, 90, -half, half, -4.86, 4.86): apartment(R)
