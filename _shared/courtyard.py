"""The Moroccan courtyard: an open court of 9 x 9 m with a fountain, and a covered gallery round it behind horseshoe arches, 12.6 x 12.6 m inside.
Every side is five arches of 1.80 m. rooms/courtyard shows it by itself; behind the hotel it stands on the level of the ground floor (see behind_the_hotel)."""
from assemble import *

W, C, B, N = 6.30, 4.65, 1.80, 5                  # inside of the outer walls, middle line of the arches, one bay, arches on a side
SPRING, TOP, EAVE = 2.10, 3.60, 3.96              # foot of the arches, foot of the frieze and the ceiling, foot of the eave
HALF = N * B / 2                                  # 4.50, the edge of the court
SIDES = (("back", 0), ("left", 90), ("front", 180), ("right", -90))
COURT_X, COURT_Y, WAY_X, WAY_W = .10, 15.36, 1.90, 1.40   # behind the hotel: the middle of the court, the middle of the way in from the stairs and how wide its wall section is
WALL_IN = COURT_Y - W                             # 9.06, the wall on the hotel's side
ARCADE = ("horseshoe-arch", "arch-column", "plaster-frieze", "corner-pier", "tiled-eave", "tiled-eave-corner")


def court(R, door=("back", 0), lattice=None, lanterns=(), arcade="furniture", eave="furniture"):
    """The whole courtyard round (0, 0). door = the wall with the door and how far along x or y it stands; lattice = {wall: where its two screens hang, if not at -1.80 and 1.80};
    lanterns = where lamps hang on every wall; arcade and eave = the groups for the arches and for the eaves."""
    def side(key, s, d, z, turn, group, **k):
        """Put an item on one side of the square: s runs along the side, d is how far out it stands."""
        t = math.radians(turn); return R.put(key, s * math.cos(t) - d * math.sin(t), s * math.sin(t) + d * math.cos(t), z, turn, group, **k)
    bays = [(i - (N - 1) / 2) * B for i in range(N)]
    for name, turn in SIDES:
        way = {"back": 1, "right": -1, "front": -1, "left": 1}[name]               # s runs against x on the front wall and against y on the right one
        at_door = round(way * door[1] / B) if name == door[0] else None
        for s in bays: side("horseshoe-arch", s, C, SPRING, turn, arcade)
        for s in bays[:-1]: side("arch-column", s + B / 2, C, 0, turn, arcade)
        for s in bays: side("plaster-frieze", s, C, TOP, turn, arcade)
        for s in bays[:-1]: side("tiled-eave", s + B / 2, HALF, EAVE, turn, eave)
        side("corner-pier", C, C, 0, turn, arcade); side("tiled-eave-corner", HALF, HALF, EAVE, turn, eave)
        for i in range(N + 2):                                                             # the outer wall
            n = i - (N + 1) // 2; s = n * B
            end = .06 * (1 if s > 0 else -1) if name in ("back", "front") and i in (0, N + 1) else 0     # two walls run on round the corners
            side("courtyard-wall-door" if n == at_door else "courtyard-wall", s + end, W, 0, turn, "wall_" + name).scale.x = 1.92 / 1.80 if end else 1
            if n != at_door: side("zellige-dado", s, W, 0, turn, "wall_" + name)
        for s in (lattice or {}).get(name, (-B, B)): side("lattice-screen", s, W, 1.27, turn, "wall_" + name)
        for s in lanterns: side("wall-lantern", s, W, 1.72, turn, "wall_" + name)
        deep = W - HALF - .04 + .11                                                        # the ceiling starts just behind the face of the frieze
        for s in bays: o = side("beam-ceiling", s * (HALF + .04) / HALF, HALF + .04 + deep / 2, TOP, turn, "ceiling"); o.scale = ((HALF + .04) / HALF, deep / B, 1)
        o = side("beam-ceiling", HALF + .04 + deep / 2, HALF + .04 + deep / 2, TOP, turn, "ceiling"); o.scale = (deep / B, deep / B, 1)
    R.door(door[0], "studded-door", door[1])
    n = round(2 * W / .9)
    for i in range(n):
        for j in range(n):
            x, y = -W + .9 * (i + .5), -W + .9 * (j + .5)
            R.put("zellige-floor" if abs(x) < HALF and abs(y) < HALF else "terracotta-floor", x, y, 0, 0, "floor")
    R.put("courtyard-fountain", 0, 0)
    for x in (-3.55, 3.55):
        for y in (-3.55, 3.55): R.put("planter", x, y)
    for sx in (-1, 1):                                                                     # two seats and a table under the gallery on either side
        turn = 90 if sx < 0 else -90
        for y in (-.62, .62): R.put("tub-armchair", sx * 5.80, y, 0, turn + (6 if (y > 0) == (sx > 0) else -6))
        R.put("side-table", sx * 5.84, 0)


def behind_the_hotel(R, z=0):
    """The courtyard where it stands behind the hotel, with its door on the hotel's side. z = the floor of the ground floor."""
    with R.at("courtyard", COURT_X, COURT_Y, 0, -W, W, -W, W, z):
        court(R, door=("front", WAY_X - COURT_X), lattice=dict(front=(B,)), lanterns=(-2 * B, 0, 2 * B))
        R.patch("terracotta-floor", (.9, .9), WAY_X - COURT_X - .66, WAY_X - COURT_X + .66, -W - .115, -W + .0, "floor_courtyard_door")


def outside(R, floor, back, group="courtyard"):
    """What you see of it from the street: outer walls on a stone foot, a parapet, and the flat roof over the gallery. floor = the height of its floor, back = the back wall of the hotel."""
    OUT_, y0 = W + .25, back - COURT_Y                      # the outer walls stand against the inner ones
    def row(key, own, n, lo, hi, d, z, turn, tall=1, deep=1, along=None):
        """n pieces of one kind side by side from lo to hi, d from the middle of the court, looking outwards. turn: 180 = the back, 90 and -90 = the sides."""
        w = (hi - lo) / n
        for i in range(n):
            s = lo + w * (i + .5); x, y = (s, d) if turn == 180 else (-d if turn == -90 else d, s)
            o = R.put(key, COURT_X + x, COURT_Y + y, z, turn, group); o.scale = ((w + .001) / own, deep, tall)
    for turn, lo, hi in ((180, -OUT_, OUT_), (90, y0 + .02, OUT_ - .12), (-90, y0 + .02, OUT_ - .12)):
        side = turn != 180
        row("courtyard-wall", 1.8, 7, lo, hi, OUT_, floor, turn)
        for s in (-3.6, 0, 3.6):                             # closed screens, so the plain walls have something on them
            x, y = (s, OUT_) if turn == 180 else (-OUT_ if turn == -90 else OUT_, s); R.put("lattice-screen", COURT_X + x, COURT_Y + y, floor + 1.27, turn, group)
        row("granite-beam", 2.4, 6, lo - .02 * (not side), hi + .02 - side * .90, OUT_ + .02, -.061, turn, (floor + .058) / .8, .27)      # a thin foot: it must not reach under the floor of the gallery
        row("roof-parapet", 2.4, 6, lo, hi - side * .19, OUT_, floor + TOP, turn, .62)
    top = floor + 4.03
    for y, w in (((4.75 + W) / 2, W - 4.75), (-(4.75 - y0) / 2, -y0 - 4.75)):
        for i in range(3): o = R.put("flat-roof", COURT_X + (i - 1) * 2 * W / 3, COURT_Y + y, top, 90, group); o.scale = (w / 2.4, 2 * W / 3 / 4.8, 1)
    for s in (-1, 1):
        for i in (-1, 1): o = R.put("flat-roof", COURT_X + s * (4.75 + W) / 2, COURT_Y + i * 2.375, top, 0, group); o.scale = ((W - 4.75) / 2.4, 4.75 / 4.8, 1)


def zones():
    """The courtyard as rooms for the walkthrough: the open court, then the gallery along the four sides."""
    x, y = COURT_X, COURT_Y; box = lambda x0, x1, y0, y1, h, **k: dict(cell="courtyard", x0=x + x0, x1=x + x1, y0=y + y0, y1=y + y1, h=h, **k)
    return [box(-HALF, HALF, -HALF, HALF, 4.60, open=True), box(-W, W, -W, -HALF, TOP), box(-W, W, HALF, W, TOP), box(-W, -HALF, -HALF, HALF, TOP), box(HALF, W, -HALF, HALF, TOP)]
