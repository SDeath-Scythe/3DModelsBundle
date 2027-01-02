"""The furniture of the rooms, as functions, so that a whole floor can hold them. Each one is called inside `with R.at(...)`
and uses that room's own coordinates. The single rooms in rooms/ keep their own scripts."""
import random
from hotel import *
from looks import LOOKS

W, D, DN, O, M, TL, TD = "wall-plain", "wall-door", "wall-door-narrow", "wall-wood", "wall-marble", "wall-tiled", "wall-tiled-door"
PALMS = ["art-fan-palm", "art-date-palm", "art-banana-leaf"]    # three small pictures that hang in a row
HALL_ART = ["wall-art-panel", "art-arches", PALMS[:2], "wall-art-panel", "art-woven", "art-old-town", "art-star-panel"]   # along a corridor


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


def laid_table(R, x, y, i=0, served=False):
    R.put("dining-table", x, y)
    for dx, dy, t in ((0, -.52, 180), (0, .52, 0), (-.52, 0, 90), (.52, 0, -90)): R.put("dining-chair", x + dx, y + dy, 0, t)
    for k, t in ((-1, 0), (1, 180)):                       # laid for two, facing each other
        R.put("plate-setting", x + k * .035, y + k * .228, .7503, t, leave=("napkin", "napkin_inner") if served else ())
        if served: R.put("breakfast-plate", x, y + k * .240, .7503 + .013, t + 25)      # in the middle of the dinner plate
        R.put("water-goblet", x - k * .305, y + k * .115, .7503, t); R.put("cup-and-saucer", x - k * .300, y + k * .275, .7503, t - 35)
    R.put("cruet-set", x - .085, y, .7503, 0); R.put("bud-vase", x + .075, y, .7503, 40 * i)


def buffet(R, x1, x2, y):
    """Breakfast: hot dishes on one counter with a lid open, and bread, cakes, fruit and salad on the other."""
    top = .8803
    R.put("buffet-counter", x1, y, pose={"chafer_2_lid": (LID, 0, 0)}); R.put("hot-dishes", x1 - .12, y + .02, .88 + .1705)
    R.put("cold-buffet-table", x2, y); step = .88 + .1106
    R.put("pastry-stand", x2 - .72, y + .215, step, 10); R.put("fruit-bowl", x2 - .10, y + .200, step - .004, 30); R.put("bread-basket", x2 + .55, y + .215, step)
    R.put("salad-bowls", x2 - .38, y - .13, top); R.put("cheese-board", x2 + .42, y - .14, top, 180)


LID = -72                                                          # an open lid on the hot dishes


def reception_things(R, x, y):
    """What stands on the reception desk: the computer and the key cards on the staff's side, and what the guests use on the counter."""
    w, c = .7603, 1.1203
    R.put("check-in-terminal", x - .12, y + .16, w, 180); R.put("card-encoder", x - .56, y + .10, w, 180); R.put("key-card-tray", x - .86, y + .12, w, 180)
    R.put("notepad", x + .36, y + .18, w, 168); R.put("telephone", x + .72, y + .18, w, 180)
    R.put("desk-bell", x + .40, y - .26, c); R.put("card-reader", x - .34, y - .25, c); R.put("leaflet-stand", x + 1.05, y - .25, c)


def toilets(R, men):
    """A public toilet 2.34 m wide. The door is in the front wall, the cubicles stand at the back."""
    w, yb = R.x1 - R.x0, R.y1
    c = w / 2
    for i in range(2):
        o = R.put("toilet-cubicle", R.x0 + c * (i + .5), yb, 0, 0); o.scale.x = c / 1.2
        R.put("toilet", R.x0 + c * (i + .5) - .02, yb); R.put("toilet-brush", R.x0 + c * (i + .5) + .33, yb - .14)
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


# ---- the rooms of the ground floor and the middle floor. Each function builds walls, floor, ceiling and furniture of one room in the room's own coordinates;
# its box is set by `with R.at(...)`. The side to the corridor shares its wall with the corridor (each gets half).
WP, WW = "wall-plain", "wall-window"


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


def wedding_hall(R, doors=None):
    """The event hall set for a wedding: the couple's seat on the stage, a dance floor in front of it, the cake, the music and two round tables."""
    x0, x1, y0, y1 = R.x0, R.x1, R.y0, R.y1; r = random.Random(5)
    R.fit("back", plain(7.32), skirting=True); R.fit("front", plain(7.32), half=True, skirting=True)
    R.fit("right", with_windows(9.72, [2.4, 7.32]), skirting=True)
    for y in (-2.46, 2.46): window(R, "right", y)
    R.fit("left", doors_in(y0, y1, [(d, DOUBLE) for d in doors or [d - R.cells[R.cell]["x"] for d in EVENT_DOORS]]), half=True, skirting=True)
    R.cover("floor-lobby", (2.4, 2.4), "floor"); R.cover("ceiling-grid-led", (2.4, 2.4), "ceiling", R.h)
    for y in (-2.6, .8): R.put("cassette-ac", 0, y, R.h, group="ceiling")
    SY, SH = y1 - 1.245, .400; F = SY - 1.2
    R.put("stage", 0, SY); R.put("stage-steps", .0, SY - 1.222); R.put("stage-drape", 0, y1 - .30, SH)
    R.put("couple-seat", 0, SY + .25, SH)
    for s in (-1, 1): R.put("flower-stand", s * 1.35, SY + .05, SH, 30 * s); R.put("stage-light", s * 1.90, SY + .45, SH, -20 * s)
    # the dance floor: three by two squares, with a sloping edge on the three open sides
    DY = F - .62 - 1.2
    for i in range(3):
        for j in range(2): R.put("dance-floor", (i - 1) * 1.2, DY + (j - .5) * 1.2)
        R.put("dance-floor-edge", (i - 1) * 1.2, DY - 1.2, 0, 0)
    for s in (-1, 1):
        for j in range(2): R.put("dance-floor-edge", s * 1.8, DY + (j - .5) * 1.2, 0, 90 * s)
    R.put("dj-desk", x1 - .95, DY + .10, 0, -90); R.put("wedding-cake", x0 + .66, F - .12); R.put("party-speaker", 2.80, F + .30, 0, -14); R.put("party-speaker", -2.95, F + 1.0, 0, 20)          # the cake stands in front, where everybody sees it
    for s in (-1, 1): R.put("flower-stand", s * 2.10, DY - 1.35, 0, 70 * s)
    for n, (tx, ty) in enumerate(((-1.55, -2.95), (1.75, -2.65))):
        R.put("banquet-table", tx, ty); R.put("table-flowers", tx, ty, .7495, 40 * n)
        for k in range(8):
            t = math.radians(22 + 45 * k); c, q = math.cos(t), math.sin(t)
            R.put("covered-chair", tx + 1.08 * c, ty + 1.08 * q, 0, math.degrees(t) - 90); R.put("plate-setting", tx + .56 * c, ty + .56 * q, .7495, math.degrees(t) + 90)
    R.put("flower-arch", x1 - 1.35, y0 + .42, 0, 180); R.put("welcome-board", x0 + .50, -1.35, 0, 75); R.put("planter", x0 + .40, y0 + .40)
    R.on("front", "wall-clock", -1.9, 1.90); R.art("left", PALMS[:2], -1.2, 1.60)


def meeting(R):
    """4.80 x 7.32. The door is in the front wall, the window in the back wall. The screen hangs beside the door."""
    x0, x1, y0, y1 = R.x0, R.x1, R.y0, R.y1
    R.fit("back", with_windows(4.8, [2.4]), skirting=True, cornice=False); window(R, "back", 0)
    R.fit("front", with_door(4.8, 4.2), half=True, skirting=True, cornice=True)
    R.on("front", "light-switch", R.x0 + 4.2 - .68, 1.10)
    R.fit("left", plain(7.32), half=True, skirting=True, cornice=True); R.fit("right", plain(7.32), half=True, skirting=True, cornice=True)
    R.cover("floor-room", (2.4, 2.4), "floor"); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h)
    R.on("front", "tv", -.35, 1.10); R.on("left", "split-ac", 0, 2.18)
    R.art("right", "art-brass-discs", .2, 1.70)
    R.put("planter", -1.95, 3.0); R.put("flip-chart", -1.92, -3.12, 0, 212)

    def cut_skirt(o, *ends):                               # take the cloth off an end that meets another table
        for c in o.children:
            if "skirt" not in c.name: continue
            c.data = c.data.copy(); bm = bmesh.new(); bm.from_mesh(c.data)
            for e in ends: bmesh.ops.bisect_plane(bm, geom=[*bm.verts, *bm.edges, *bm.faces], plane_co=(e * .8995, 0, 0), plane_no=(e, 0, 0), clear_outer=True)
            bm.to_mesh(c.data); bm.free()
    U0, Y = 0, .20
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
    R.on("left", "light-switch", R.y0 + 1.2 + .68, 1.10)
    R.fit("right", with_windows(4.8, [2.4]), skirting=True); window(R, "right", 0)
    R.fit("front", plain(7.32), skirting=True, cornice=True)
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
    """The reading lounge in front of the lifts on the middle floor: bookcases on both sides, armchairs in the middle and the tall glass in front. Open to the corridor."""
    x0, x1 = R.x0, R.x1; n = Y_OUT - CW; B, mid = 1.283, -5.15
    for k, s in enumerate(("left", "right")):
        R.fit(s, plain(n), half=True, cornice=True, ends=(True, False))
        for i in range(3): bookcase(R, i + 3 * k, s, mid + (i - 1) * B)
        for i in range(2): R.on(s, "bookcase-filler", mid + (i - .5) * B)
        for lo, hi in ((-Y_OUT, mid - 1.5 * B + .04), (mid + 1.5 * B - .04, -CW)): R.piece(s, "skirting", lo, hi)
    R.fit("front", [(WP, 1.2, 1.1), (None, 0, 3.2), (WP, 1.2, 1.1)], skirting=True)
    o = R.put("glass-curtain-wall", 0, -Y_OUT - .06, 0, 0, "wall_front"); o.scale.z = R.h / 3.205
    way = dict(open=dict(back=.0005 - UNDER))
    R.cover("floor-lobby", (2.4, 2.4), "floor", **way); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h, **way)
    R.put("rug", 0, -4.60, 0, 90); R.put("coffee-table", 0, -4.60, .013, 90)
    for x, y, t in ((-1.05, -4.05, 78), (-1.05, -5.15, 100), (1.05, -4.05, -78), (1.05, -5.15, -100)): R.put("leather-armchair", x, y, 0, t)
    R.put("book-stack", .06, -4.92, .4335, 12); R.put("open-book", -.06, -4.42, .4335, 82)
    lounge_group(R, 0, -7.35, 180); R.put("planter", x0 + .42, -7.85); R.put("planter", x1 - .42, -7.85)
    R.put("globe", x1 - .34, -2.45, 0, 25); R.put("newspaper-rack", x0 + .26, -2.10, 0, 90); R.put("library-ladder", x0 + .422, mid + .35, 0, 90)
    R.on("left", "wall-clock", -1.75, 1.85); R.on("left", "sign-library", -1.16, 1.62); R.art("right", "art-woven", -2.10, 1.75)
    for y in (-2.4, -4.8, -7.0): R.put("ceiling-light", 0, y, R.h + .072, 0, "ceiling")


def shelf(R, x, y, turn, other=False):
    """A shelf with linen. other = the same things in other places, so that two shelves side by side don't look alike."""
    s = R.put("laundry-shelf", x, y, 0, turn)
    for c in s.children_recursive if other else ():
        n = c.name.split("/")[-1]
        if c.parent != s: continue
        if n.startswith("sheets_"): c.location.z += .440
        elif n.startswith(("towels_", "jug_")): c.location.z -= .440
        elif n.startswith("basket_1"): c.location.x += .570
        elif n.startswith("basket_2"): c.location.x -= .570


def laundry(R):
    """4.80 x 4.62, behind the front office. The machines stand on the tiled back wall, one door leads to the service lift and one to the office."""
    x0, x1, y0, y1 = R.x0, R.x1, R.y0, R.y1; m = (x0 + x1) / 2
    R.fit("back", span("wall-tiled", 4.8)); R.fit("front", doors_in(x0, x1, [(OFFICE_WAY, SMALL)]), half=True, skirting=True)
    R.fit("left", doors_in(y0, y1, [(LAUNDRY_DOOR, DOOR)]), half=True, skirting=True); R.fit("right", plain(y1 - y0), half=True, skirting=True)
    R.cover("floor-room", (2.4, 2.4), "floor"); R.cover("ceiling-grid-led", (2.4, 2.4), "ceiling", R.h)
    for i in range(3): R.put("washing-machine", m - 1.40 + .62 * i, y1 - .345); R.put("tumble-dryer", m + .46 + .62 * i, y1 - .345)
    shelf(R, x0 + .27, y1 - 1.45, 90)
    for i in range(3): R.put("dining-table", x1 - .42, y1 - 1.25 - .8002 * i)                 # the folding table
    for i, y in enumerate((1.05, 1.60, 2.45)): R.put("towel-stack", x1 - .42, y1 - y, .7503, -90)
    R.put("ironing-board", m - .10, y1 - 2.35, 0, 4); R.put("laundry-cart", m + .05, y1 - 1.35, 0, 8); R.put("laundry-cart", x1 - .46, y0 + 1.08)
    R.put("housekeeping-cart", m - .15, y0 + .30)
    R.on("right", "wall-clock", y1 - 2.05, 1.80); R.on("front", "fire-extinguisher", m + .85, .60); R.on("left", "light-switch", LAUNDRY_DOOR - .62, 1.10)


def front_office(R):
    """4.80 x 2.58, behind the reception desk. A narrow door leads to the desk and one to the laundry."""
    x0, x1, y0, y1 = R.x0, R.x1, R.y0, R.y1
    R.fit("front", doors_in(x0, x1, [(OFFICE_DOOR, SMALL)]), half=True, skirting=True, cornice=True); R.fit("back", doors_in(x0, x1, [(OFFICE_WAY, SMALL)]), half=True, skirting=True, cornice=True)
    R.on("front", "light-switch", OFFICE_DOOR + .58, 1.10)
    for s in ("left", "right"): R.fit(s, plain(y1 - y0), half=True, skirting=True, cornice=True)
    R.cover("floor-room", (2.4, 2.4), "floor"); R.cover("ceiling-grid-led", (2.4, 2.4), "ceiling", R.h)
    R.door("back", "bathroom-door", OFFICE_WAY); R.patch("floor-room", (2.4, 2.4), OFFICE_WAY - .39, OFFICE_WAY + .39, y1 + UNDER, y1 + T - UNDER, "floor_office_way")
    R.put("desk", x0 + .86, y1 - .27); R.put("office-chair", x0 + .82, y1 - .85, 0, 180, pose={"swivel": (0, 0, 12)})
    R.put("office-desk", x0 + 2.66, y1 - .42); R.put("office-chair", x0 + 2.86, y1 - 1.06, 0, 180, pose={"swivel": (0, 0, -16)})
    for x, y, h, k in ((x0 + .86, y1 - .26, .7503, 1), (x0 + 2.84, y1 - .30, top_at("office-desk"), -1)):
        R.put("telephone", x + .43, y, h, 0); R.put("notepad", x - .42, y - .04, h, 7 * k); R.put("check-in-terminal", x - .02, y + .06, h)
    R.on("back", "camera-screen", x0 + 2.50, 1.66); R.on("front", "shift-board", x0 + 1.95, 1.52); R.on("left", "wall-clock", y0 + 1.6, 2.15); R.on("right", "split-ac", (y0 + y1) / 2, 2.18)
    R.on("left", "key-cabinet", y0 + 1.72, 1.25); R.put("office-printer", x1 - .40, y0 + .36, 0, 180)
    for i in range(3): R.put("filing-cabinet", x0 + 2.92 + .475 * i, y0 + .32, 0, 180)
    R.put("dome-camera", x1 - .9, y0 + .9, R.h, 0, "ceiling")


def service_hall(R):
    """Where deliveries and dirty linen come through: between the staff door, the service lift and the laundry."""
    x0, x1 = R.x0, R.x1
    R.put("laundry-cart", x1 - .36, 2.55, 0, 90); R.put("laundry-cart", x1 - .36, 3.45, 0, 90); R.on("left", "fire-extinguisher", 3.35, .60)
    R.on("front", "light-switch", STAFF_X["room"] - .62, 1.10)
    R.on("left", "wall-clock", 4.3, 1.85); R.put("luggage-cart", x0 + .42, 5.2, 0, 90)


def staff_room(R):
    """Lockers and a table, for the staff's breaks."""
    x0, x1 = R.x0, R.x1
    for y in (2.35, 3.555): R.on("right", "staff-lockers", y)
    R.put("dining-table", x0 + .43, 4.35)
    for y, t in ((3.83, 180), (4.87, 0)): R.put("dining-chair", x0 + .43, y, 0, t)
    R.put("cup-and-saucer", x0 + .35, 4.22, .7503, 30); R.put("cup-and-saucer", x0 + .50, 4.52, .7503, 200)
    R.on("left", "wall-clock", 4.35, 1.75); R.put("water-cooler", x1 - .22, 4.75, 0, -90); R.put("floor-bin", x1 - .20, 5.20); R.on("left", "fire-extinguisher", 3.35, .60)


def linen_room(R):
    """Clean linen and the housekeeping carts, beside the service lift."""
    x0, x1 = R.x0, R.x1
    for i, y in enumerate((2.30, 3.60, 4.90)): shelf(R, x1 - .27, y, -90, i == 1)
    R.put("housekeeping-cart", x0 + .30, 4.40, 0, 90); R.put("housekeeping-cart", x0 + .30, 5.85, 0, 90)
    R.on("left", "fire-extinguisher", 3.25, .60); R.on("left", "wall-clock", 4.8, 1.85)


TOILETS = (2.62, 7.52)                                             # back wall of the hall in front of the toilets, back wall of the toilets


def toilets_block(R, unit, lobby_side, art=PALMS):
    """The public toilets: a short hall off the lobby, and behind it a room for men and one for women. lobby_side = the side where the lobby is."""
    x0, x1 = UNITS[unit]; hy, yb = TOILETS; m = (x0 + x1) / 2; far = "left" if lobby_side == "right" else "right"
    rooms = ((x0, m - .06, True), (m + .06, x1, False))
    with R.at("toilets_hall", 0, 0, 0, x0, x1, Y_IN, hy):
        R.fit("back", doors_in(x0, x1, [((a + b) / 2, SMALL) for a, b, _ in rooms]), half=True, skirting=True, cornice=True)
        R.fit("front", plain(x1 - x0), half=True, skirting=True, cornice=True); R.fit(far, plain(hy - Y_IN), half=True, skirting=True, cornice=True)
        R.fit(lobby_side, doors_in(Y_IN, hy, [(HALL_DOOR, SMALL)]), half=True, skirting=True, cornice=True)
        R.on(lobby_side, "light-switch", HALL_DOOR + (-.56 if lobby_side == "left" else .56), 1.10)
        R.cover("floor-lobby", (2.4, 2.4), "floor"); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h)
        for a, b, men in rooms:
            x = (a + b) / 2; R.door("back", "bathroom-door", x); R.on("back", "sign-men" if men else "sign-women", x + .62, 1.62)
            R.patch("floor-lobby", (2.4, 2.4), x - .39, x + .39, hy + UNDER, hy + T - UNDER, "floor_men" if men else "floor_women")
        if art: R.art("front", art, m, 1.60)
        e = 1 if far == "right" else -1; fx = x1 if e > 0 else x0
        R.put("planter", fx - .40 * e, Y_IN + .40)
        for x in (m - 1.2, m + 1.2): R.put("ceiling-light", x, (Y_IN + hy) / 2, R.h + .072, 0, "ceiling")
    for a, b, men in rooms:
        with R.at("toilet_men" if men else "toilet_women", 0, 0, 0, a, b, hy + T, yb):
            R.fit("front", [(TL, 1.2, .57), (TD, 1.2, 1.2), (TL, 1.2, .57)], half=True)
            for s in ("left", "right"): R.fit(s, span(TL, yb - hy - T), half=True)
            R.fit("back", span(TL, b - a))
            R.cover("floor-lobby", (2.4, 2.4), "floor"); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h)
            toilets(R, men); R.on("front", "light-switch", (a + b) / 2 + .56, 1.10)


KITCHEN_DOOR, SUPPLY_DOOR = 11.34, 7.61                            # x of the door to the restaurant, y of the door for deliveries
OFFICE_DOOR, OFFICE_WAY = -7.00, -3.50                             # x of the door behind the desk, and of the one from the office to the laundry


RANGE_TOP = .8348                                                  # top of the grates on the kitchen's range


def kitchen(R):
    """4.80 x 7.32, behind the restaurant. The food lift in the back corner goes up to the pantry of the event hall."""
    x0, x1, y0, y1 = R.x0, R.x1, R.y0, R.y1
    R.fit("front", doors_in(x0, x1, [(KITCHEN_DOOR, ("wall-tiled-door-wide", 1.2, 1.2))], TL), half=True); R.fit("left", span(TL, y1 - y0), half=True)
    R.fit("back", span(TL, x1 - x0)); R.fit("right", doors_in(y0, y1, [(SUPPLY_DOOR, ("wall-tiled-door-wide", 1.2, 1.2))], TL))
    R.on("front", "light-switch", KITCHEN_DOOR + .62, 1.10); R.on("right", "fire-extinguisher", 6.93, .60)
    R.cover("floor-room", (2.4, 2.4), "floor"); R.cover("ceiling-grid-led", (2.4, 2.4), "ceiling", R.h)
    R.put("food-lift", x0 + .45, y1 - .45, name="food_lift"); R.door("right", "fire-door", SUPPLY_DOOR, inside=True, name="supply_door"); R.on("right", "exit-sign-door", SUPPLY_DOOR, 2.24)
    # washing up along the left wall, cooking along the right, stores at the back, and the pass where the plates go out
    R.on("left", "pot-sink", 2.55); R.on("left", "pass-dishwasher", 3.64); R.on("left", "steel-table", 4.74)
    R.put("bread-basket", x0 + .36, 4.45, .9005, 90); R.put("salad-bowls", x0 + .36, 5.05, .9005, 90); R.put("stock-pot", x0 + .38, 4.40, .2505, 20)
    R.on("right", "steel-table", 3.30); R.on("right", "gas-range", 4.68); R.on("right", "extractor-hood", 4.68, 1.98); R.on("right", "steel-table", 6.06)
    o = R.put("wall-plain", x1 - .52, 4.68, 2.40, -90, "wall_right", name="hood_duct"); o.scale = (1.6 / 1.2, .52 / .12, .30 / 2.70)      # boxed in up to the ceiling
    R.put("chopping-board", x1 - .37, 3.30, .9005, -90); R.on("right", "utensil-rail", 3.30, 1.36); R.put("fruit-bowl", x1 - .37, 6.35, .9005, 40); R.put("cheese-board", x1 - .36, 5.80, .9005, -90)
    for dy, dx, k, t in ((-.39, -.26, "stock-pot", 30), (0, -.26, "stock-pot", 100), (.39, -.60, "frying-pan", 200)): R.put(k, x1 + dx, 4.68 + dy, RANGE_TOP, t)
    R.on("back", "steel-fridge", x0 + 1.86); R.on("back", "wire-shelf", x0 + 3.20)
    R.put("serving-pass", x0 + 2.42, 2.90)
    for dx, t in ((-.20, 20), (.20, -35)): R.put("breakfast-plate", x0 + 2.42 + dx, 2.90, .9003, t)


def pantry(R):
    """1.62 x 7.32, a narrow working room across the corridor from the event hall. Food comes up in the food lift at its end and goes out through the swing door."""
    x0, x1, y0, y1 = R.x0, R.x1, R.y0, R.y1; m = (x0 + x1) / 2
    R.fit("back", [(WP, 1.2, x1 - x0)], skirting=True)
    R.fit("front", doors_in(x0, x1, [(PANTRY_DOOR, DOOR)]), half=True, skirting=True); R.fit("left", plain(y1 - y0), half=True, skirting=True); R.fit("right", plain(y1 - y0), half=True, skirting=True)
    R.cover("floor-lobby", (2.4, 2.4), "floor"); R.cover("ceiling-grid-led", (2.4, 2.4), "ceiling", R.h)
    R.put("food-lift", x0 + .45, y1 - .45, name="food_lift"); R.put("tea-trolley", x1 - .30, y1 - .55, 0, 90)
    R.on("right", "kitchen-units", 5.3); R.put("drinks-station", x1 - .305, 3.15, 0, -90); R.put("coffee-machine", x1 - .32, 3.50, .9003, -90); R.put("juice-dispenser", x1 - .30, 2.85, .9003, -90)
    R.put("paper-cups", x1 - .30, 3.20, .9003); R.put("floor-bin", x1 - .22, 2.20); R.on("left", "wall-clock", 3.6, 1.85); R.on("left", "fire-extinguisher", 2.30, .60)


def prayer_room(R):
    """3.06 x 7.32: shoes come off at the door, two places to wash behind a screen, then carpet with sixteen places up to the niche in the back wall.
    The niche stands where the room is free; at a real hotel it goes on the side of the true qibla."""
    x0, x1, y0, y1 = R.x0, R.x1, R.y0, R.y1; C, m = 3.30, (x0 + x1) / 2
    R.fit("back", plain(x1 - x0), skirting=True, cornice=True)
    R.fit("front", doors_in(x0, x1, [(PRAYER_DOOR, DOOR)]), half=True, skirting=True, cornice=True)
    R.fit("left", [("wall-tiled", 1.2, 1.11)] * 2 + plain(y1 - y0 - 2.22), half=True, skirting=(2, 3, 4, 5), cornice=True); R.fit("right", plain(y1 - y0), skirting=True, cornice=True)
    R.cover("floor-lobby", (2.4, 2.4), "floor"); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h)
    a, b = (x1 - x0) / 2, (y1 - C) / 4
    for i in range(2):
        for j in range(4): R.put("prayer-carpet", x0 + a * (i + .5), C + b * (j + .5), .0005).scale = (a / 1.2, b / 1.2, 1)
    for y in (1.52, 2.36): R.on("left", "wash-station", y); R.put("wash-stool", x0 + .92, y)
    R.on("front", "hand-dryer", x0 + .55, 1.15); R.put("floor-bin", x0 + 1.22, y0 + .20)
    for s in (0, 180): R.put("lattice-screen", x0 + .63, C - .20 + (.003 if s else -.003), 0, s).scale.y = .5         # two thin ones back to back, carved on both sides
    R.on("right", "shoe-rack", 2.25)
    for i in range(3): R.on("right", "wall-hook", 1.95 + .30 * i, 1.70)
    R.on("back", "mihrab-panel", m); R.on("right", "qibla-sign", 4.35, 1.62); R.on("left", "prayer-clock", 4.35, 1.62)
    R.put("book-stand", x1 - .40, y1 - .45, 0, -20); R.on("right", "light-switch", y0 + .30, 1.10)
    for y in (2.2, 4.4, 6.9): R.put("ceiling-light", (x0 + x1) / 2, y, R.h + .072, 0, "ceiling")


def billiards(R):
    """4.80 x 7.32. The door is in the front wall, the window in the back one, one table in the middle."""
    x0, x1, y0, y1 = R.x0, R.x1, R.y0, R.y1
    R.fit("back", with_windows(4.8, [2.4]), skirting=True); window(R, "back", 0)
    R.fit("front", with_door(4.8, 2.4), half=True, skirting=True)
    R.on("front", "light-switch", R.x0 + 2.4 + .68, 1.10)
    for s in ("left", "right"): R.fit(s, plain(7.32), half=True, skirting=True)
    R.cover("floor-lobby", (2.4, 2.4), "floor"); R.cover("ceiling-grid", (2.4, 2.4), "ceiling", R.h)
    R.put("cassette-ac", 0, 2.1, R.h, group="ceiling"); R.put("pool-table", 0, -.55, 0, 90); R.put("billiard-lamp", 0, -.55, R.h, 90, group="ceiling")
    R.on("left", "cue-rack", -.55, .42); R.art("right", "art-old-town", -.55, 1.70)
    R.put("leather-sofa", 0, 3.02); R.put("coffee-table", 0, 1.98)
    R.put("leather-armchair", -1.72, 2.25, 0, 72); R.put("leather-armchair", 1.72, 2.25, 0, -72)
    R.put("round-table", x0 + .42, y0 + .55); R.put("dining-chair", x0 + .42, y0 + 1.12); R.put("cup-and-saucer", x0 + .36, y0 + .60, .7203, 30)
    R.on("front", "wall-clock", 1.45, 1.80); R.put("planter", x1 - .42, y0 + .42); R.put("planter", x0 + .40, y1 - .40); R.put("planter", x1 - .40, y1 - .40); R.art("left", "art-arches", 1.6, 1.65)


EVENT_DOORS, PANTRY_DOOR, PRAYER_DOOR = (4.60, 8.40), 8.55, 11.70     # x of the double doors of the event hall, of the pantry's door and the prayer room's
PANTRY_WALL = 9.42                                               # the wall between the two


def staff_doors(R, side, way_out=False):
    """The two doors to the staff core. They stand in the same place on every floor. A lever and a sign keep guests out;
    way_out = the stairs are the guests' second way out of this floor, so that door has its push bar on this side and an exit sign over it."""
    e = 1 if side == "back" else -1; edge = R.y1 if e > 0 else R.y0
    for k, key in (("stairs", "fire-door"), ("room", "fire-door")):
        x = STAFF_X[k]; out = way_out and k == "stairs"; R.door(side, key, x, inside=not out)
        R.on(side, "exit-sign-door", x, 2.24) if out else R.on(side, "sign-staff", x + .74, 1.55)
        R.patch("floor-lobby", (2.4, 2.4), x - .47, x + .47, *sorted((edge + e * UNDER, edge + e * (T - UNDER))), "floor_staff_" + k)


def corridor(R, front, back, arts=(), names=(), end=None):
    """The corridor from end to end, open to the lift lobby at the back and to the lounge at the front.
    front, back = [(x of the door, its number or its kind), ...], where the kind is "hall" for a double door, "swing" for a door that swings both ways;
    arts = [(side, x), ...] for the pictures; names = [(side, x, sign, height), ...] for the signs with a room's name. The doors to the staff core are always there.
    end = where the corridor stops short of U4, with a door for the staff to the open roof."""
    XL, XR = UNITS["U1"][0], end or UNITS["U4"][1]; c0, c1 = UNITS["C"]
    with R.at("corridor", 0, 0, 0, XL, XR, -CW, CW):
        for side, doors in (("front", front), ("back", back)):
            cut = [(x, DOUBLE if k == "hall" else DOOR) for x, k in doors] + ([(x, DOOR) for x in STAFF_X.values()] if side == "back" else [])
            for x0, x1 in ((XL, c0), (c1, XR)):
                R.zone(x0, x1, -CW, CW)
                R.fit(side, doors_in(x0, x1, [d for d in cut if x0 < d[0] < x1]), half=True, skirting=True, cornice=True, ends=(x0 < 0, x0 > 0))
                s = -1 if x0 < 0 else 1                       # skirting and cornice go round the corner of the opening
                for what, d, z in (("skirting", .014, 0), ("cornice", .12, R.h)): R.piece(side, what, *sorted((s * 2.7, s * (2.7 - d))), z)
            R.zone(XL, XR, -CW, CW); sg = 1 if side == "back" else -1
            for x, k in doors:
                R.door(side, {"hall": "hall-door", "swing": "swing-door"}.get(k, "room-door"), x); w = .82 if k == "hall" else .47
                if k == "swing": R.on(side, "sign-staff", x - .74, 1.55)
                elif k != "hall": R.on(side, "room-number-plate", x - .74 * sg, 1.55); R.number(side, k, x - .74 * sg, 1.55, .0145)
                R.patch("floor-lobby", (2.4, 2.4), x - w, x + w, *sorted((sg * (CW + UNDER), sg * (CW + T - UNDER))), f"floor_door_{side}_{x:.0f}")
            if side == "back": staff_doors(R, side, way_out=True)
        for side in ("left", "right")[:1 if end else 2]: R.fit(side, [("wall-end", 1.8, 1.8)])
        if end:
            R.fit("right", doors_in(-CW, CW, [(0, DOOR)]), skirting=(0, 2), cornice=True); R.door("right", "fire-door", 0, name="roof_door"); R.on("right", "sign-staff", -.70, 1.55)
            R.patch("floor-lobby", (2.4, 2.4), XR + UNDER, XR + T, -.47, .47, "floor_roof_door")
        n = round((XR - XL) / 2.5); w = (XR - XL) / n; R.ceilings.append(dict(cell="corridor", key="ceiling-corridor", box=(XL, XR, -CW, CW), z=R.h, w=w, d=2 * CW))
        for i in range(n):
            x = XL + w * (i + .5); o = R.put("floor-corridor", x, 0, 0, 90, "floor"); o.scale.y = w / 2.4 + .0005; o.scale.x = 1 + 2 * UNDER / 1.8 + .001
            o = R.put("ceiling-corridor", x, 0, R.h, 90, "ceiling"); o.scale.y = w / 2.4 + .0005; o.scale.x = 1 + 2 * UNDER / 1.8
            R.put("ceiling-light", x, 0, R.h + .072, 0, "ceiling")
        for i, (side, x) in enumerate(arts): R.art(side, HALL_ART[i % len(HALL_ART)], x, 1.50)
        for side, x, key, z in names: R.on(side, "sign-" + key, x, z)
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
        R.art("left", "art-star-panel", -4.75, 1.65); R.art("right", "art-sea", -4.75, 1.65)
        for y in (-2.4, -4.8, -7.0): R.put("ceiling-light", 0, y, R.h + .072, 0, "ceiling")


def middle_floor(R, number="1", up=RISE, down=GROUND_RISE):
    u = {k: sum(v) / 2 for k, v in UNITS.items()}; yc, half = (Y_IN + Y_OUT) / 2, (Y_OUT - Y_IN) / 2; big = (u["U3"] + u["U4"]) / 2
    lobby(R, number, up, down, side="left"); staff_core(R, number, "staff_room", staff_room, up, down)
    corridor(R, [(-11.34, number + "01"), (u["U2"], number + "02"), *((x, "hall") for x in EVENT_DOORS)], [(7.02, number + "03"), (PANTRY_DOOR, "swing"), (PRAYER_DOOR, number + "04")],
             [("front", -9.0), ("front", -3.5), ("front", 6.5), ("front", 11.2), ("back", -5.2), ("back", 4.6)],
             [("front", -11.34 + .74, "gym", 1.755), ("front", u["U2"] + .74, "billiards", 1.755), ("back", 7.02 - .74, "meeting", 1.755), ("back", PRAYER_DOOR - .74, "prayer", 1.755), ("front", EVENT_DOORS[0] + 1.10, "events", 1.62), ("front", EVENT_DOORS[1] - 1.10, "events", 1.62)])
    with R.at("library", 0, 0, 0, *UNITS["C"], -Y_OUT, -CW): library(R)
    toilets_block(R, "U2", "right")
    for cell, f, x, y, t, w, d in (("gym", gym, u["U1"], -yc, -90, half, 2.4), ("billiard_room", billiards, u["U2"], -yc, 180, 2.4, half),
                                   ("event_hall", wedding_hall, big, -yc, -90, half, 4.86), ("meeting_room", meeting, u["U3"], yc, 0, 2.4, half)):
        with R.at(cell, x, y, t, -w, w, -d, d): f(R)
    with R.at("event_pantry", 0, 0, 0, UNITS["U4"][0], PANTRY_WALL - .06, Y_IN, Y_OUT): pantry(R)
    with R.at("prayer_room", 0, 0, 0, PANTRY_WALL + .06, UNITS["U4"][1], Y_IN, Y_OUT): prayer_room(R)
    safety(R)


def safety(R):
    """A smoke detector in the middle of every ceiling, a camera in the rooms that everybody uses, and a sprinkler for about every 12 square metres, clear of lamps and air vents. Call it when the floor is finished."""
    from grid import SPOTS
    for c in R.ceilings:
        q = R.cells.get(c["cell"]) or dict(x=0, y=0, turn=0); x0, x1, y0, y1 = c["box"]; W, D = x1 - x0, y1 - y0
        if W * D < 3.5 or c["cell"].startswith("lift"): continue
        with R.at(c["cell"], q["x"], q["y"], q["turn"], *c["box"]):
            used = [(o.location.x, o.location.y, .75 if o["item"] in ("cassette-ac", "billiard-lamp", "ceiling-tray") else .38) for o in R.top("ceiling").children if o.get("item") and not o["item"].startswith("ceiling-") or o.get("item") in ("ceiling-light", "ceiling-tray")]
            if c["key"] == "ceiling-grid-led": used += [(x0 + c["w"] * (i + .5 + a / 2.4), y0 + c["d"] * (j + .5 + b / 2.4), .45) for i in range(round(W / c["w"])) for j in range(round(D / c["d"])) for a, b in SPOTS]
            def free(x, y):                                 # the nearest clear place
                best = min(((x + .15 * i, y + .15 * j) for i in range(-9, 10) for j in range(-9, 10)), key=lambda p: math.hypot(p[0] - x, p[1] - y) + 9 * (min((math.hypot(p[0] - u, p[1] - v) - r for u, v, r in used), default=1) < 0) + 9 * (not (x0 + .3 < p[0] < x1 - .3 and y0 + .3 < p[1] < y1 - .3)))
                used.append((*best, .55)); return best
            if c["cell"] in ("corridor", "lobby", "reception", "restaurant", "roof_lounge"): R.put("dome-camera", *free(x1 - .55, y1 - .55), c["z"] + (.28 if c["key"] == "ceiling-tray" else 0), 0, "ceiling")      # the front desk watches the shared rooms
            k = max(1, round(W / 8))
            for i in range(k): R.put("smoke-detector", *free(x0 + W * (i + .5) / k, (y0 + y1) / 2), c["z"], 0, "ceiling")
            nx, ny = max(1, round(W / 3.6)), max(1, round(D / 3.6))
            for i in range(nx):
                for j in range(ny):
                    x, y = x0 + W * (i + .5) / nx, y0 + D * (j + .5) / ny
                    if c["key"] == "ceiling-tray": R.put("ceiling-sprinkler", x + .26, y, c["z"] + .28, 0, "ceiling")     # up in the tray, beside its beams
                    else: R.put("ceiling-sprinkler", *free(x, y), c["z"], 0, "ceiling")


# ---- the roof floor: the spa on one side, the children's playroom on the other. Its rooms are less deep, so there is a terrace in front of them.
ROOF_FRONT, ROOF_EAST, TILE = -6.44, UNITS["U3"][1], 1.8
CLAY = ("clay", {"wall-plain/paint_wall": "#c98f6d", "wall-lantern/metal_dark": "#a8863f"})              # warm plaster above the tiles of the hammam
STEAM = ("steam", {"wall-tiled/tile_wave": "#8fbdb9"})             # the tiles of the steam room


def within(x, y, turn):
    """Gives a function that turns a place beside an item into a place in the room, for things that stand in or on an item that is turned."""
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    return lambda a, b, t=0: dict(x=x + a * c - b * s, y=y + a * s + b * c, turn=turn + t)


def bar(R, side, wall, yc, coffee=True):
    """The bar against the left or the right wall: the counter with its stools, the lit shelf with bottles behind it, and what stands on both."""
    t, H = (90 if side == "left" else -90), 1.0803; at = within(wall, yc, t)     # (along the wall, out of the wall as a minus), seen from the guests
    R.put("bar-counter", z=0, **at(0, -1.25)); b = lambda u, v: at(u, -1.25 + v); r = random.Random(7)
    for u in (-.75, 0, .75): R.put("bar-stool", z=0, **at(u, -2.0, 180))
    R.on(side, "back-bar", yc); R.put("bottle-fridge", z=0, **at(1.56, -.0))
    row = ("whisky-bottle", "gin-bottle", "rum-bottle", "whisky-bottle", "gin-bottle", "wine-bottle", "rum-bottle", "whisky-bottle", "gin-bottle", "rum-bottle")
    for i, k in enumerate(row): R.put(k, z=1.3203, **at(-1.02 + .226 * i, -.15, r.uniform(-9, 9)))
    for i in range(9): R.put("sparkling-bottle" if i in (0, 4, 8) else "wine-bottle", z=1.7203, **at(-.98 + .245 * i, -.15, r.uniform(-9, 9)))
    for i in range(6): R.put("tumbler-glass", z=.9203, **at(-.95 + .105 * (i % 3), -.11 - .11 * (i // 3), 40 * i))
    for i in range(6): R.put("cocktail-glass", z=.9203, **at(.62 + .135 * (i % 3), -.10 - .13 * (i // 3), 25 * i))
    R.put("ice-bucket", z=.9203, **at(.05, -.18, 15))
    # on the counter: the tap and the tools on the staff's side, drinks and menus on the guests' side
    R.put("beer-tap", z=H, **at(.22, -1.23, 180)); R.put("bar-tools", z=H, **b(-.34, .09)); R.put("garnish-tray", z=H, **b(-.34, -.18)); R.put("cocktail-shaker", z=H, **b(-.66, .10)); R.put("bar-till", z=H, **at(-.95, -1.19, 180))
    R.put("drink-menu", z=H, **at(-.72, -1.46, 12)); R.put("drink-menu", z=H, **at(.50, -1.46, -10)); R.put("beer-glass", z=H, **b(.28, -.21)); R.put("cocktail-glass", z=H, **b(.02, -.20))
    R.put("glass-rack", z=R.h, group="ceiling", **at(-.10, -1.20))
    if coffee:
        R.put("coffee-machine", z=H, **b(.88, .02))
        for i in range(2): R.put("cup-and-saucer", z=H, **b(.60, .10 - .17 * i))


def hammam(R):
    """4.80 x 4.88. The door is in the front wall, the glass front of the steam room is in the back wall. The warm slab lies in the middle under the dome."""
    x0, x1, y0, y1 = R.x0, R.x1, R.y0, R.y1; door = 1.23
    R.look = CLAY
    R.fit("back", [(WP, 1.2, 1.2), (None, 0, 2.4), (WP, 1.2, 1.2)], half=True); R.put("steam-room-front", 0, y1 + .06, 0, 0, "wall_back")
    R.fit("front", with_door(4.8, door - x0), half=True)
    for s in ("left", "right"): R.fit(s, plain(y1 - y0), half=True)
    R.look = None
    def dado(side, lo, hi):
        n = max(1, round((hi - lo) / TILE)); w = (hi - lo) / n
        for i in range(n): R.on(side, "zellige-dado", lo + w * (i + .5)).scale.x = w / TILE
    dado("back", x0, -1.2); dado("back", 1.2, x1); dado("front", x0, door - .529); dado("front", door + .529, x1); dado("left", y0, y1); dado("right", y0, y1)
    R.cover("zellige-floor", (.9, .9), "floor")
    R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h, skip=[(i, j) for i in range(2) for j in range(2)]); e = 1.298
    for k, (a, b, c, d) in enumerate(((x0 - UNDER, x1 + UNDER, e, y1 + UNDER), (x0 - UNDER, x1 + UNDER, y0 - UNDER, -e), (x0 - UNDER, -e, -e, e), (e, x1 + UNDER, -e, e))): R.patch("ceiling-room", (2.4, 2.4), a, b, c, d, f"ceiling_hammam_{k + 1}", R.h, "ceiling")
    R.put("hammam-dome", 0, 0, R.h - .05, 0, "ceiling"); R.put("hammam-slab", 0, 0)
    for side, sg in (("left", -1), ("right", 1)):
        for y in (-1.55, 1.55): R.on(side, "hammam-basin", y); R.put("hammam-bowl", sg * (x1 - .30), y + .46 * (-1 if y > 0 else 1), 0, 40 * sg) if y * sg > 0 else None
        R.on(side, "hammam-bench", 0)
        R.look = CLAY
        for y in (-.62, .62): R.on(side, "wall-lantern", y, 1.55)
        R.look = None
    R.put("towel-stack", x0 + .24, .45, .4603, 90); R.put("towel-stack", x1 - .24, -.42, .4603, -90); R.put("hammam-bowl", .42, -.38, .4603, 20)
    R.on("front", "hammam-bench", -1.35); R.put("towel-stack", -1.85, y0 + .24, .4603, 180)
    for x in (-1.75, -1.15, -.55): R.on("front", "wall-hook", x, 1.62, out=.0)
    R.on("front", "bathrobe", -1.75, 1.62); R.on("front", "light-switch", door - .68, 1.30)
    R.put("slippers", -.85, y0 + .66, 0, 175)
    for x, y in ((-1.75, -1.85), (1.75, -1.85), (-1.75, 1.85), (1.75, 1.85)): R.put("ceiling-light", x, y, R.h + .072, 0, "ceiling")


def steam_room(R):
    """4.80 x 2.32, behind the glass front of the hammam, with the benches along the back wall."""
    R.look = STEAM
    R.fit("back", span(TL, 4.8)); R.fit("left", span(TL, R.y1 - R.y0), half=True); R.fit("right", span(TL, R.y1 - R.y0), half=True)
    R.fit("front", [(TL, 1.2, 1.2), (None, 0, 2.4), (TL, 1.2, 1.2)], half=True)
    R.look = None
    R.cover("zellige-floor", (.9, .9), "floor"); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h)
    R.patch("zellige-floor", (.9, .9), -.45, .45, R.y0 - T + UNDER, R.y0 - UNDER, "floor_steam_door")
    for x in (-1.2, 1.2): R.on("back", "steam-bench", x)
    for s in ("left", "right"): R.on(s, "steam-outlet", -.55, .25)
    for x in (-1.5, 0, 1.5): R.put("ceiling-light", x, -.25, R.h + .072, 0, "ceiling")


def spa(R):
    """4.80 x 5.42: the desk, the sauna and the warm loungers. The door to the corridor is in the back wall, the one to the massage room in the left wall, the window in front."""
    x0, x1, y0, y1 = R.x0, R.x1, R.y0, R.y1; door, mass = 1.23, 1.53
    R.fit("front", with_windows(4.8, [3.6]), skirting=True); window(R, "front", 1.2)
    R.fit("back", with_door(4.8, door - x0), half=True, skirting=True, cornice=True)
    R.fit("left", doors_in(y0, y1, [(mass, DOOR)]), half=True, skirting=True, cornice=True); R.fit("right", span(O, y1 - y0), half=True)
    R.door("left", "room-door", mass); R.patch("floor-wood", (2.4, 2.4), x0 - T + UNDER, x0 - UNDER, mass - .47, mass + .47, "floor_massage_door")
    R.cover("floor-wood", (2.4, 2.4), "floor"); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h)
    cx, cy = x0 + .95, y0 + 1.16; at = within(cx, cy, 90)          # the sauna stands with its back to the left wall
    def put(key, a, b, z=0, t=0, **k): p = at(a, b, t); return R.put(key, p["x"], p["y"], z, p["turn"], **k)
    put("sauna-cabin", 0, 0); put("sauna-bench", 0, .832, .109); put("sauna-heater", .62, -.56, .109); put("sauna-bucket", -.72, -.52, .109, 20); put("sauna-timer", -.988, -.35, 1.30, 90)
    R.on("left", "sauna-shower-bucket", .32, 1.30); R.put("bath-mat", x0 + .55, .30, 0, 90)
    for x, t in ((.62, 3), (1.86, -3)): R.put("warm-lounger", x, -1.45, 0, t)
    R.put("side-table", 1.24, -1.05); R.put("water-goblet", 1.16, -1.00, .5003); R.put("water-goblet", 1.33, -1.13, .5003)
    R.put("spa-counter", -.85, 1.62); R.put("bud-vase", -1.45, 1.62, 1.0503)
    for y in (-1.9, -.7): R.on("right", "lattice-screen", y, .62)
    for s, x in ((1, .25), (1, -.20)): R.on("right", "wall-hook", x, 1.62)
    R.on("right", "bathrobe", .25, 1.62)
    R.put("planter", x1 - .42, 1.05)
    R.on("back", "light-switch", door - .68, 1.10); R.art("back", "art-dunes", -1.05, 1.65)
    for x, y in ((-1.2, 1.5), (1.2, 1.5), (1.2, -.9), (-.2, -.3)): R.put("ceiling-light", x, y, R.h + .072, 0, "ceiling")


def massage(R):
    """4.80 x 5.42: two tables side by side, for a couple. The door to the spa is in the right wall, the windows are in front."""
    x0, x1, y0, y1 = R.x0, R.x1, R.y0, R.y1; door = 1.53
    R.fit("front", with_windows(4.8, [1.2, 3.6]), skirting=True); window(R, "front", -1.2); window(R, "front", 1.2)
    R.fit("back", span(O, 4.8), half=True); R.fit("left", plain(y1 - y0), skirting=True, cornice=True); R.fit("right", doors_in(y0, y1, [(door, DOOR)]), half=True, skirting=True, cornice=True)
    R.cover("floor-wood", (2.4, 2.4), "floor"); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h)
    for s in (-1, 1): R.put("massage-table", s * .98, -.25); R.put("massage-stool", s * .98, 1.28, 0, 180)
    R.put("spa-trolley", 0, .35)
    R.put("bedside-table", -2.1, 2.42); R.put("spa-tray", -2.1, 2.40, top_of("bedside-table"))
    R.put("towel-stack", -2.05, -1.6, .5003, 90); R.put("side-table", -2.05, -1.6); R.put("planter", x1 - .42, y0 + .45); R.put("planter", x0 + .42, y0 + .45)
    for y in (.55, 1.00): R.on("left", "wall-hook", y, 1.62)
    R.on("left", "bathrobe", .55, 1.62)
    R.art("back", PALMS, 0, 1.65); R.on("right", "light-switch", door - .68, 1.10)
    for x in (-1.2, 1.2):
        for y in (-1.3, 1.4): R.put("ceiling-light", x, y, R.h + .072, 0, "ceiling")


def top_at(key):
    """How high the worktop of a desk is, with a hair of air (its divider stands higher)."""
    return {"office-desk": .7503}[key]


def top_of(key):
    """How high the top of a small table is, with a hair of air."""
    return item_size(key)[1] + .0003


def roof_lounge(R):
    """The seats in front of the lifts on the roof. The glass in front slides open to the terrace."""
    x0, x1, y0, y1 = R.x0, R.x1, R.y0, R.y1
    for s in ("left", "right"): R.fit(s, plain(y1 - y0), half=True, skirting=True, cornice=True, ends=(True, False))
    R.fit("front", [(WP, 1.2, 1.1), (None, 0, 3.2), (WP, 1.2, 1.1)], skirting=True)
    o = R.put("sliding-entrance", 0, y0 - .06, 0, 0, "wall_front", name="terrace_door", leave=HIGH); o.scale = (3.2 / 2.28, 1, (R.h + .005) / 2.91)
    way = dict(open=dict(back=.0005 - UNDER))
    R.cover("floor-lobby", (2.4, 2.4), "floor", **way); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h, **way)
    for s in (-1, 1): R.put("lounge-chair", s * 2.12, -4.55, 0, -90 * s); R.put("lounge-chair", s * 2.12, -2.95, 0, -90 * s); R.put("side-table", s * 2.25, -3.75)
    R.put("planter", x0 + .42, y0 + .50); R.put("planter", x1 - .42, y0 + .50); R.put("open-book", 2.25, -3.75, .5003, 80); R.put("bud-vase", -2.25, -3.75, .5003)
    R.art("left", "art-sea", -3.75, 1.65); R.art("right", "art-star-panel", -3.75, 1.65)
    for y in (-2.0, -4.0, -5.7): R.put("ceiling-light", 0, y, R.h + .072, 0, "ceiling")


def playroom(R):
    """4.80 x 5.42. The door is in the back wall, windows in front and on the right."""
    x0, x1, y0, y1 = R.x0, R.x1, R.y0, R.y1; door = -1.20
    R.fit("front", with_windows(4.8, [1.2, 3.6]), skirting=True); window(R, "front", -1.2); window(R, "front", 1.2)
    R.fit("right", doors_in(y0, y1, [(0, (WW, 2.4, 2.4))]), skirting=True); window(R, "right", 0)
    R.fit("back", with_door(4.8, door - x0), half=True, skirting=True, cornice=True); R.fit("left", plain(y1 - y0), half=True, skirting=True, cornice=True)
    R.cover("floor-wood", (2.4, 2.4), "floor"); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h); R.on("back", "light-switch", door + .68, 1.10)
    for x in (.05, 1.55): R.put("foam-mat", x, .55)
    M = .0152; R.put("building-blocks", .30, .62, M, 15); R.put("teddy-bear", 1.25, .22, M, -25); R.put("bean-bag", 1.92, .95, M, -40); R.put("bean-bag", -1.10, .32, 0, 30)
    R.put("play-house", x1 - .95, y1 - .74, 0, -8); R.put("ball-pit", x1 - .90, y0 + 1.16, 0, 30); R.put("play-tunnel", .05, -1.25, 0, 90)
    R.put("play-table", x0 + 1.05, y0 + 1.60)
    for t in (20, 110, 200, 290): c, q = math.cos(math.radians(t)), math.sin(math.radians(t)); R.put("play-chair", x0 + 1.05 + .62 * c, y0 + 1.60 + .62 * q, 0, t - 90)
    R.on("left", "toy-shelf", .55, out=.018); R.on("left", "activity-board", -.95, .62); R.put("rocking-horse", x0 + .60, y1 - 1.40, 0, -35)
    R.put("chalk-easel", .05, y1 - .50, 0, 12); R.art("back", "art-sea", -.30 + .35, 1.75)


ROOF_ROOMS = (("massage", massage, "U1", ROOF_FRONT, -Y_IN), ("spa", spa, "U2", ROOF_FRONT, -Y_IN), ("playroom", playroom, "U3", ROOF_FRONT, -Y_IN), ("hammam", hammam, "U2", Y_IN, 5.90), ("steam_room", steam_room, "U2", 6.02, Y_OUT))


def roof_floor(R, number="9", down=RISE):
    u = {k: sum(v) / 2 for k, v in UNITS.items()}
    lobby(R, number, None, down, side="right"); staff_core(R, number, "linen_room", linen_room, None, down)
    corridor(R, [(-3.99, number + "01"), (4.02, number + "03")], [(-3.99, number + "02")],
             [("front", -9.0), ("front", -6.2), ("back", -6.4), ("front", 6.3), ("back", 5.2)], [("front", -3.99 + .74, "spa", 1.755)], end=ROOF_EAST)
    with R.at("roof_lounge", 0, 0, 0, *UNITS["C"], ROOF_FRONT, -CW): roof_lounge(R)
    for cell, f, unit, a, b in ROOF_ROOMS:
        with R.at(cell, u[unit], (a + b) / 2, 0, -2.4, 2.4, -(b - a) / 2, (b - a) / 2):
            f(R)
            if cell == "playroom": R.put("person-child", .78, .62, .0152, -120); R.put("person-guest-abaya", -.30, 1.25, 0, 60)
    toilets_block(R, "U3", "left", art=None)
    with R.at("toilets_hall", 0, 0, 0, *UNITS["U3"], Y_IN, TOILETS[0]):
        for x in (4.55, 5.76): R.put("staff-lockers", x, Y_IN, 0, 180)
    safety(R)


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
    R.put("toilet", x1, y0 + .55, 0, -90); R.on("right", "bath-towel-rail", y0 + .55, 1.52)
    yb = y0 + 1.42
    R.on("left", "basin", yb); R.on("left", "mirror-shelf", yb, 1.22); R.on("left", "towel-ring", yb + .55, 1.30)
    R.on("back", "hairdryer", x0 + .28, 1.42); R.on("back", "wall-hook", x0 + .98, 1.78); R.on("back", "bathrobe", x0 + .98, 1.78)
    R.on("front", "toilet-roll-holder", x1 - .52, .72); R.put("toilet-brush", x1 - .09, y0 + .13)
    R.put("bath-mat", x1 - 1.10, sy - .05, 0, 90); R.put("pedal-bin", x0 + .14, yb + .52, 0, 90)
    R.put("ceiling-light", (x0 + x1) / 2, (y0 + y1) / 2, R.h + .072, 0, "ceiling")


def lay_hanger(R, x, y, z):
    """The sign for the outside of the door lies on the desk until somebody wants quiet."""
    o = R.put("door-hanger", x, y, z + .0005, 0); o.rotation_euler = (math.radians(-90), 0, math.radians(168))


def bed_side(R, twin, bx, art, rug=True):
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
        R.put("telephone", bx + 1.235, y1 - HB - .27, .5205)
        if rug: R.put("slippers", bx - 1.24, .98, 0, -90)
    R.on("left", "light-switch", y1 - .30, 1.10); R.art("back", art, bx, 1.92)
    if rug: R.put("rug", bx, -.50)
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


def bedroom(R, twin=False, party_front=True, party_back=True, look="olive", art="canvas-art"):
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
    dx = b1 + .6; R.door("back", "bathroom-door", dx); R.on("back", "light-switch", dx + .56, 1.10); R.on("right", "key-card-switch", 2 * HALL - .36, 1.15); R.on("right", "light-switch", 2 * HALL - .22, 1.15)      # on the side of the handle, clear of the opened door
    R.patch("floor-room", (2.4, 2.4), dx - .40, dx + .40, 2 * HALL + UNDER, -UNDER, "floor_doorway")
    R.put("ceiling-light", (b1 + x1) / 2, (y0 + 2 * HALL) / 2, R.h + .072, 0, "ceiling")
    bathroom(R, b1, x1, 0, y1)
    R.zone(x0, x1, y0, y1)
    R.look = LOOKS[look]
    bx = -1.50 if twin else -1.05; bed_side(R, twin, bx, art)
    wardrobe(R, b0 - .32, .92, -90)
    fx = bx if not twin else -1.35                                 # desk and screen across from the bed
    R.put("desk", fx, y0 + .27, 0, 180); R.on("front", "tv", fx, 1.10); R.on("front", "split-ac", -2.6, 2.18)
    R.put("kettle-tray", fx + .33, y0 + .27, .7505, 180); lay_hanger(R, fx - .42, y0 + .30, .7505); R.put("minibar", fx + .87, y0 + .235, 0, 180, pose={"door": (0, 0, -88)})
    R.put("dining-chair", fx - .30, y0 + .72); R.put("bedroom-bin", fx - .92, y0 + .20)
    if not twin: R.put("tub-armchair", x0 + .70, -.12, 0, 35)
    R.put("tub-armchair", x0 + .70, -1.72, 0, 145); R.put("round-table", x0 + .56, -.92)
    R.put("coat-stand", 1.05, y0 + .30); R.on("front", "oval-mirror", 2.05, 1.15); R.put("luggage-rack", 2.05, y0 + .26, 0, 180)
    R.look = None
    for x in (-2.4, -.1): R.put("ceiling-light", x, -.55, R.h + .072, 0, "ceiling")


def bathroom_access(R, x0, x1, y0, y1):
    """3.60 x 2.40, for a wheelchair: a 0.98 m door in the front wall, a circle of 1.50 m left free in the middle, toilet with rails at the back on the left,
    a shower without a step in the back right corner, a basin with room for knees on the right."""
    R.zone(x0, x1, y0, y1); t = lambda n: [("wall-tiled", 1.2, 1.2)] * n; dx = (x0 + x1) / 2
    R.fit("front", t(1) + [("wall-tiled-door-wide", 1.2, 1.2)] + t(1), half=True); R.fit("back", t(3), half=True)
    for s in ("left", "right"): R.fit(s, t(2), half=True)
    R.cover("floor-room", (2.4, 2.4), "floor"); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h)
    sx, sy = x1 - .60, y1 - .60
    R.put("shower-floor", sx, y1, .0005); R.put("shower-curtain", x1, y1); R.on("right", "shower-seat", sy); R.on("back", "shower-set", sx - .10)
    R.on("right", "grab-rail", y1 - .36, .75); o = R.on("back", "grab-rail", x1 - .24, 1.20); o.rotation_euler.y = math.radians(90)
    tx = x0 + .52
    R.put("toilet", tx, y1); R.on("left", "grab-rail", y1 - .46, .74); R.on("back", "grab-rail-fold", tx + .34, .72)
    R.on("left", "toilet-roll-holder", y1 - .90, .62); R.put("toilet-brush", x0 + .12, y1 - .13); R.on("back", "help-cord", tx + .62)
    yb = y0 + .58
    R.on("right", "basin-wide", yb); R.on("right", "mirror-tilt", yb, 1.44); R.on("right", "towel-ring", yb + .50, 1.10)
    R.on("front", "hairdryer", x1 - .62, 1.20); R.on("left", "wall-hook", y0 + .55, 1.40); R.on("left", "bathrobe", y0 + .55, 1.40); R.put("pedal-bin", x1 - .95, y0 + .16)
    for x in (dx - .75, dx + .75): R.put("ceiling-light", x, (y0 + y1) / 2, R.h + .072, 0, "ceiling")


def bedroom_access(R, party_front=True, party_back=True, look="blue", art="art-sea"):
    """A guest room for somebody in a wheelchair: as `bedroom`, with a bathroom 3.60 m wide behind a sliding door, a wide path beside the bed and no rug."""
    x0, x1, y0, y1 = R.x0, R.x1, R.y0, R.y1; b0, b1 = -.06, .06
    R.fit("back", plain(b1 - x0) + [(None, 0, x1 - b1)], half=party_back, cornice=True)
    R.fit("front", plain(7.32), half=party_front, skirting=True, cornice=True)
    R.fit("left", with_windows(4.8, [2.4]), skirting=True, cornice=(0, 2))
    R.zone(x0, b0, y0, y1)                                         # the bedroom
    R.cover("floor-room", (2.4, 2.4), "floor", open=dict(right=.0005)); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h, open=dict(right=.0005))
    corner(R, x0, b0, x1, 0, y1)
    R.zone(b0, x1, y0, 2 * HALL)                                   # the hall
    R.fit("back", [("wall-plain", 1.2, 1.32), ("wall-door", 1.2, 1.2), ("wall-plain", 1.2, 1.2)], half=True, skirting=True, cornice=True, ends=(False, True))
    R.fit("right", [(WP, 1.2, .6), DOOR, (WP, 1.2, .48)], half=True, skirting=True, cornice=True)
    R.cover("floor-room", (2.4, 2.4), "floor", open=dict(left=.0005)); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h, open=dict(left=.0005))
    dx = (b1 + x1) / 2; R.on("back", "sliding-door", dx); R.on("back", "light-switch", dx - .66, 1.00)
    R.on("right", "key-card-switch", 2 * HALL - .36, 1.05); R.on("right", "light-switch", 2 * HALL - .22, 1.00)
    R.patch("floor-room", (2.4, 2.4), dx - .49, dx + .49, 2 * HALL + UNDER, -UNDER, "floor_doorway")
    R.put("ceiling-light", dx + .6, (y0 + 2 * HALL) / 2, R.h + .072, 0, "ceiling")
    bathroom_access(R, b1, x1, 0, y1)
    R.zone(x0, x1, y0, y1); R.look = LOOKS[look]
    bed_side(R, False, -1.95, art, rug=False)
    R.put("wheelchair", -.56, .72, 0, -8); wardrobe(R, 1.36, y0 + .32, 180)
    fx = -1.35
    R.put("desk", fx, y0 + .27, 0, 180); R.on("front", "tv", fx, 1.10); R.on("front", "split-ac", -2.6, 2.18)
    R.put("kettle-tray", fx + .33, y0 + .27, .7505, 180); lay_hanger(R, fx - .42, y0 + .30, .7505); R.put("minibar", fx + .87, y0 + .235, 0, 180, pose={"door": (0, 0, -88)})
    R.put("dining-chair", fx - .30, y0 + .72); R.put("bedroom-bin", fx - .92, y0 + .20)
    R.put("tub-armchair", x0 + .70, -1.72, 0, 145); R.put("round-table", x0 + .56, -.92)
    R.on("front", "oval-mirror", 2.95, 1.05); R.put("luggage-rack", 2.95, y0 + .26, 0, 180)
    R.look = None
    for x in (-2.4, -.4): R.put("ceiling-light", x, -.55, R.h + .072, 0, "ceiling")


def apartment(R):
    """Two units with one front door: a living room with a kitchen, and a bedroom with a bathroom behind it. y runs from the bedroom's far wall to the kitchen wall."""
    x0, x1, y0, y1 = R.x0, R.x1, R.y0, R.y1; m = -.06, .06          # the wall between the two
    DX = x0 + .62                                                  # the door between them, beside the window
    # living room, y from m1 to y1
    R.look = LOOKS["olive"]
    R.zone(x0, x1, m[1], y1); c = (m[1] + y1) / 2
    narrow = [("wall-door-narrow", 1.2, 1.2)]
    R.fit("back", plain(7.32), half=True, skirting=(0, 1, 2), cornice=(0, 1, 2)); R.fit("left", with_windows(4.8, [2.4]), skirting=True, cornice=(0, 2))
    R.fit("right", with_door(4.8, 1.2), half=True, skirting=True, cornice=True)
    R.fit("front", [(WP, 1.2, .02)] + narrow + plain(6.10), half=True, skirting=True, cornice=True)
    R.cover("floor-room", (2.4, 2.4), "floor"); R.cover("ceiling-room", (2.4, 2.4), "ceiling", R.h)
    R.on("left", "window", c, .6205, out=-.066); R.on("left", "curtains", c)
    K = x1 - 1.22; R.on("back", "kitchen-units", K); R.piece("back", "skirting", x0 + 7.32 / 6 * 3, K - 1.2); R.piece("back", "cornice", x0 + 7.32 / 6 * 3, K - 1.2, R.h)
    tx, ty = K - .55, c + .10
    R.put("dining-table", tx, ty)
    for dx, dy, t in ((0, .52, 0), (-.52, 0, 90), (0, -.52, 180), (.52, 0, -90)): R.put("dining-chair", tx + dx, ty + dy, 0, t)
    sx = -1.45
    R.put("rug", sx, c + .25, 0, 90); R.put("sofa", sx, c - 1.00, 0, 180); R.put("coffee-table", sx, c + .15, .014); R.put("open-book", sx + .1, c + .15, .4343, 20)
    R.on("back", "tv", sx, 1.10); R.put("planter", x0 + .40, y1 - .40); R.put("tub-armchair", sx + 1.45, c + .35, 0, -75); R.put("tub-armchair", x0 + .72, c + .35, 0, 75)
    R.on("right", "key-card-switch", c - .50, 1.15); R.on("right", "light-switch", c - .36, 1.15); R.on("front", "light-switch", DX + .56, 1.10); R.put("bedroom-bin", K - 1.90, y1 - .20); R.put("minibar", K - 1.46, y1 - .235, 0, 0, pose={"door": (0, 0, -88)}); R.put("kettle-tray", K - 1.46, y1 - .24, .572)
    R.on("right", "split-ac", c + .9, 2.18); R.art("front", "art-old-town", -1.45, 1.70); R.put("coat-stand", x1 - .30, m[1] + .30)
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
    dx = b1 + .6; R.door("back", "bathroom-door", dx); R.on("back", "light-switch", dx + .56, 1.10); R.patch("floor-room", (2.4, 2.4), dx - .40, dx + .40, c - .12 + UNDER, c - UNDER, "floor_doorway")
    bathroom(R, b1, x1, c, m[0])
    HB, bx = .015, -.62; by = m[0] - HB - 1.033; R.zone(x0, x1, y0, m[0])
    R.on("back", "headboard-double", bx, out=HB); R.put("double-bed", bx, by)
    for s in (-1, 1):
        R.put("bedside-table", bx + s * 1.235, m[0] - HB - .29); R.on("back", "reading-lamp", bx + s * 1.02, 1.32, pose={"lamp_head": (0, 0, -28)} if s > 0 else None)
    R.put("telephone", bx + 1.235, m[0] - HB - .27, .5205); R.put("slippers", bx - 1.24, c + .98, 0, -90)
    R.art("back", "art-brass-discs", bx, 1.90); R.put("rug", bx, c - .50); R.on("left", "window", c, .6205, out=-.066); R.on("left", "curtains", c)
    wardrobe(R, x1 - .32, y0 + 1.15, -90)
    R.on("back", "light-switch", DX + .56, 1.10); R.put("bedroom-bin", bx - .92, y0 + .20)
    R.put("desk", bx, y0 + .27, 0, 180); R.put("dining-chair", bx - .30, y0 + .72); R.on("front", "tv", bx, 1.10); R.on("front", "split-ac", bx - 1.6, 2.18)
    R.put("tub-armchair", x0 + .70, c - .55, 0, 60); R.put("round-table", x0 + .56, c - 1.40); R.art("front", "art-arches", 2.0, 1.60); R.put("luggage-rack", 1.95, y0 + .26, 0, 180)
    for x, y in ((-2.4, c - .55), (-.1, c - .55), ((b1 + x1) / 2, c - 1.25)): R.put("ceiling-light", x, y, R.h + .072, 0, "ceiling")
    R.look = None


def bedroom_floor(R, number="2", up=RISE, down=RISE):
    u = {k: sum(v) / 2 for k, v in UNITS.items()}; yc, half = (Y_IN + Y_OUT) / 2, (Y_OUT - Y_IN) / 2
    lobby(R, number, up, down); lounge(R); staff_core(R, number, "linen_room", linen_room, up, down)
    n = lambda i: f"{number}{i:02d}"
    corridor(R, [(u["U1"] + 1.2, n(1)), (u["U2"] + 1.2, n(2)), (u["U3"] + 1.2, n(3))],
             [(u["U4"] - 1.2, n(4)), (u["U3"] - 1.2, n(5)), (u["U2"] - 1.2, n(6))],
             [("front", -11.2), ("front", -6.4), ("front", 4.3), ("front", 10.4), ("back", -4.6), ("back", 6.4), ("back", 11.0)],
             [("back", u["U3"] - 1.2 - .74, "access", 1.28)])
    for i, unit, side, twin, look, art in ((1, "U1", -1, False, "terracotta", "art-dunes"), (2, "U2", -1, True, "blue", "canvas-art"), (4, "U4", 1, True, "terracotta", PALMS),
                                          (5, "U3", 1, False, "blue", "art-sea"), (6, "U2", 1, False, "olive", "art-star-panel")):
        t = 90 if side < 0 else -90                                # the window looks out, the door goes to the corridor
        out_back, out_front = unit == "U4" and side > 0, unit == "U4" and side < 0            # the end walls of the building are not shared
        if side < 0 and unit == "U1": out_back = True
        with R.at(f"room_{i:02d}", u[unit], side * yc, t, -half, half, -2.4, 2.4):
            if i == 5: bedroom_access(R, not out_front, not out_back, look, art)
            else: bedroom(R, twin, not out_front, not out_back, look, art)
    with R.at("room_03", (u["U3"] + u["U4"]) / 2, -yc, 90, -half, half, -4.86, 4.86): apartment(R)
    safety(R)
