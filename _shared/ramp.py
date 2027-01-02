"""What the pieces of the ramp beside the entrance steps share. One run climbs 0.40 m over 4.80 m, which is 1 in 12."""
from facade import *

L, RISE, LANE, KERB = 4.80, .40, 1.20, .06                          # length of a run, its rise, the clear width, the kerb on each side
W = LANE + 2 * KERB
SLOPE = math.atan2(RISE, L)


def run(root, low):
    """A sloping lane that starts at the height low and climbs towards y +. Low edge on y = 0."""
    s, st = granite(), mat("strip_grip", "#8c9196", .7); top = lambda y: low + RISE * y / L
    lane = prism("lane", [(0, 0), (0, top(0) + .0004), (L, top(L)), (L, 0)], -LANE / 2, LANE / 2, root, s, plane="yz", uv=1.0)
    for i, sx in enumerate((-1, 1), 1):
        x = sx * (LANE / 2 + KERB / 2); prism(f"kerb_{i}", [(0, 0), (0, top(0) + .06), (.02, top(0) + .08), (L, top(L) + .08), (L, 0)], x - KERB / 2, x + KERB / 2, root, s, plane="yz", bevel=.003, uv=1.0)
    for i in range(12):                                             # rough strips across the lane, so wheels and shoes hold in the rain
        y = .20 + .40 * i; o = box(f"grip_{i+1}", (LANE - .10, .045, .004), (0, 0, 0), root, st, bevel=0); o.location = (0, y, top(y) + .0012); o.rotation_euler = (SLOPE, 0, 0)


def steel(): return mat("steel_satin", "#c9ccce", .28, metal=1)


def rail(bm, pts, r=.0210): bm_tube(bm, smooth_path([Vector(p) for p in pts], 6), r, 14)


def bend(path, r=.06):
    """A path of straight lines with round corners."""
    P = [Vector(p) for p in path]; out = [P[0]]
    for a_, b, c in zip(P, P[1:], P[2:]):
        u, v = (a_ - b).normalized(), (c - b).normalized(); s, e = b + u * r, b + v * r
        out += [s * (1 - t) ** 2 + b * 2 * t * (1 - t) + e * t ** 2 for t in (0, .17, .33, .5, .67, .83, 1)]
    return out + [P[-1]]


def handrail(name, path, root, m, r=.0210):
    bm = bmesh.new(); bm_tube(bm, bend(path), r, 16); return from_bm(name, bm, root, m, smooth=60)


def post(name, x, y, z, h, root, m):
    cyl(name, .0200, h, (x, y, z), root, m, 20); lathe(name + "_foot", [(0, 0), (.050, 0), (.050, .006), (.046, .010), (.021, .012), (.021, .0)][:5], root, m, 28, loc=(x, y, z))
