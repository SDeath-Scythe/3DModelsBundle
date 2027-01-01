"""What stands on the flat roof of the hotel: the shell of the roof floor (its rooms are in layouts.roof_floor) and, outside behind the staff door, the machines.
Everything is put together from pieces in items/. Used by rooms/hotel-building."""
from assemble import item_size
from hotel import HIGH, UNITS, Y_OUT

X0, X1, Y0, Y1 = UNITS["U1"][0] - .25, UNITS["U3"][1] + .25, -6.44 - .25, Y_OUT + .185          # the outer faces of the shell
TALL, ROOF_Z, DOME = 3.14, 3.13, (-5.22, 3.46, 1.18)                                               # height of its walls and of its flat roof; the hole for the dome: middle and half size
WIN = .90                                                                                          # half the width of a window
SILL, HEAD = .62, 2.27


def split(lo, hi, step): n = max(1, round((hi - lo) / step)); return [(lo + (hi - lo) * (i + .5) / n, (hi - lo) / n) for i in range(n)]


def tiles(R, x0, x1, y0, y1, z, group):
    """A flat roof from x0 to x1 and y0 to y1."""
    for x, w in split(x0, x1, 2.4):
        for y, d in split(y0, y1, 4.8): R.put("flat-roof", x, y, z, 0, group).scale = (w / 2.4, d / 4.8, 1)


def wall(R, side, lo, hi, z, holes=()):
    """One side of the shell, with openings: (middle, half width, bottom, top)."""
    turn, d = dict(front=(0, Y0), back=(180, Y1), left=(-90, X0), right=(90, X1))[side]; flat = side in ("front", "back")
    def piece(key, s, w, zz, own, deep=1, tall=1): x, y = (s, d) if flat else (d, s); R.put(key, x, y, zz, turn, "pavilion").scale = ((w + .001) / own, deep, tall)
    def panel(a, b, z0, z1):
        for s, w in split(a, b, 1.8): piece("courtyard-wall", s, w, z + z0, 1.8, 1, (z1 - z0) / 3.6)
    at = lo
    for m, h, z0, z1 in sorted(holes):
        if m - h > at: panel(at, m - h, 0, TALL)
        if z0 > 0: panel(m - h, m + h, 0, z0)
        panel(m - h, m + h, z1, TALL); at = m + h
    panel(at, hi, 0, TALL)
    for s, w in split(lo, hi, 2.4): x, y = (s, d) if flat else (d, s); R.put("roof-parapet", x, y, z + TALL, turn, "pavilion_top").scale = ((w + .001) / 2.4, 1, .42)


def pavilion(R, z):
    """The shell: plain warm walls with real openings, a flat roof and the dome of the hammam. z = the height of the floor."""
    u = {k: sum(v) / 2 for k, v in UNITS.items()}; win = lambda s: (s, WIN, SILL, HEAD)
    fronts = [u["U1"] - 1.2, u["U1"] + 1.2, u["U2"] + 1.2, u["U3"] - 1.2, u["U3"] + 1.2]; east = -3.73
    wall(R, "front", X0, X1, z, [*map(win, fronts), (0, 1.60, 0, 2.70)]); wall(R, "back", X0, X1, z)
    wall(R, "left", Y0 + .14, Y1 - .14, z); wall(R, "right", Y0 + .14, Y1 - .14, z, [win(east), (0, .50, 0, 2.13)])
    for s in fronts: R.put("window", s, Y0 + .16, z + .6205, 0, "pavilion_glass")                     # in the walkthrough the rooms bring their own
    R.put("window", X1 - .16, east, z + .6205, 90, "pavilion_glass"); R.put("fire-door", X1 - .25, 0, z, -90, "pavilion_glass")
    o = R.put("sliding-entrance", 0, Y0 + .19, z, 0, "pavilion_glass", leave=HIGH); o.scale = (3.2 / 2.28, 1, 2.705 / 2.91)
    a, b, h = DOME; x0, x1, y0, y1, t = X0 + .10, X1 - .10, Y0 + .10, Y1 - .10, z + ROOF_Z
    tiles(R, x0, a - h, y0, y1, t, "pavilion_top"); tiles(R, a + h, x1, y0, y1, t, "pavilion_top")
    tiles(R, a - h, a + h, y0, b - h, t, "pavilion_top"); tiles(R, a - h, a + h, b + h, y1, t, "pavilion_top")
    R.put("hammam-dome", a, b, z + 2.65, 0, "pavilion_top")
    R.put("roof-box", 0, 5.9, t, 0, "pavilion_top")                                                # the wheels of the lifts


def machines(R, z):
    """Behind the staff door: cooling, water and antennas. The solar panels lie on the roof of the shell and look to the front."""
    for y in (7.3, 5.7): R.put("rooftop-cooler", 10.7, y, z, 0, "roof")
    for y in (-3.4, -5.6): R.put("water-tank", 11.3, y, z, 90, "roof")
    for i, x in enumerate((8.9, 10.2, 11.5)): R.put("satellite-dish", x, -7.5, z, (18, 6, -12)[i], "roof")
    R.put("antenna-mast", 10.7, 1.6, z, 0, "roof")
    R.put("terrace-railing", X1 + .10, -7.66, z, 90, "roof").scale.x = 1.72 / 2.4                     # keeps guests away from the machines
    for x in (-3.1, 3.1, -9.0, 6.9): R.put("planter", x, -7.15, z, 0, "roof")
    for y in (-4.9, -2.9, -.9):
        for x in (-11.0, -8.5, -1.3, 1.2, 3.7, 6.2): R.put("solar-panel", x, y, z + ROOF_Z, 0, "pavilion_top")
