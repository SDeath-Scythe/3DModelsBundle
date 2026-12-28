"""Curtains for the window wall: two pleated grey drapes held back with tassel ties, sheers behind, on a slim rail.
The wall side is y = 0, the rail hangs just under a 2.70 m ceiling."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, TOP = 2.36, 2.66                   # rail width and height
DRAPE_W, SHEER_W = .56, 1.17
HEM = .015
TIE_Z = 1.02

a = args()
root = start("curtains")
drape = mat("fabric_drape", "#8d8a87", .85, normal="linen_n.jpg", nstr=.25, sheen=.25)
sheer = mat("fabric_sheer", "#f3f1ec", .9, normal="linen_n.jpg", nstr=.15, alpha=.55)
gold = mat("fabric_tie", "#a8926a", .7, normal="linen_n.jpg", nstr=.5)
rail = mat("metal_white", "#e9e8e5", .4)
steel = mat("metal_silver", "#cfcfce", .25, metal=1)

def curtain(name, x0, w, y, folds, amp, m, seed, tie=None, thick=.0025, nz=60, per=10):
    """Pleated sheet. tie = (side, squeeze) pulls it to one side at TIE_Z."""
    bm = bmesh.new(); lay = bm.loops.layers.uv.new("UVMap")
    n = folds * per; V = {}
    def P(i, k):
        u, t = i / n, k / nz                                  # t: 0 at the hem, 1 at the rail
        z = HEM + (TOP - .035 - HEM) * t
        ph = 2 * math.pi * folds * u
        a_ = amp * (.75 + .5 * noise.noise(Vector((u * folds * .7, t * 1.5, seed))))
        ph += .55 * noise.noise(Vector((u * folds * .9, t * 2.2, seed + 7))) * (1 - t)
        a_ *= 1 - .45 * max(0, (t - .93) / .07)
        x, yy = x0 + w * u, y + a_ * math.sin(ph) + .25 * a_ * math.sin(2 * ph + .8)
        x += .010 * math.cos(ph) * (amp / .03)
        if tie:
            side, sq = tie
            tz = (TIE_Z - HEM) / (TOP - .035 - HEM)
            d = t - tz
            g = .38 + .62 * math.exp(-(d / .15) ** 2) if d < 0 else math.exp(-(d / .30) ** 2)
            k_ = 1 - (1 - sq) * g
            edge = x0 if side < 0 else x0 + w
            x = edge + (x - edge) * k_
            yy = y + (yy - y) * (1 + .35 * (1 - k_)) - .012 * g
            z += -.05 * g * abs(u - (0 if side < 0 else 1)) * (1 if d > 0 else .3)
        return x, yy, z
    pts = {(i, k): Vector(P(i, k)) for i in range(n + 1) for k in range(nz + 1)}
    for (i, k), p in pts.items():
        A, B = pts[max(i - 1, 0), k], pts[min(i + 1, n), k]
        C_, D_ = pts[i, max(k - 1, 0)], pts[i, min(k + 1, nz)]
        nr = (B - A).cross(D_ - C_).normalized() * thick / 2
        V[i, k, 0] = bm.verts.new(p + nr)
        if thick: V[i, k, 1] = bm.verts.new(p - nr)
    def F(q):
        f = bm.faces.new([V[c] for c in q])
        for l, c in zip(f.loops, q): l[lay].uv = (c[0] / n * w * 2 / .12, c[1] / nz * TOP / .12)
    for i in range(n):
        for k in range(nz):
            q = [(i, k), (i + 1, k), (i + 1, k + 1), (i, k + 1)]
            F([(*c, 0) for c in q])
            if thick: F([(*c, 1) for c in q[::-1]])
    if thick:
        for i in range(n):
            F([(i, 0, 0), (i, 0, 1), (i + 1, 0, 1), (i + 1, 0, 0)]); F([(i, nz, 1), (i, nz, 0), (i + 1, nz, 0), (i + 1, nz, 1)])
        for k in range(nz):
            F([(0, k, 1), (0, k, 0), (0, k + 1, 0), (0, k + 1, 1)]); F([(n, k, 0), (n, k, 1), (n, k + 1, 1), (n, k + 1, 0)])
    return from_bm(name, bm, root, m, keep_uv=True, smooth=80), pts, n, nz

YD, YS = -.135, -.062
for y, n in ((YD, "front"), (YS, "back")):
    box(f"rail_{n}", (W, .022, .026), (0, y, TOP), root, rail, bevel=.003)
    for i, x in enumerate((-W / 2 + .12, 0, W / 2 - .12)):
        box(f"rail_bracket_{n}_{i+1}", (.024, .018, 2.70 - TOP - .0136), (x, y, (2.70 + TOP + .0134) / 2), root, rail, bevel=.0015)
for sx, s in ((-1, "left"), (1, "right")):
    ex = sx * (W / 2 - .02)
    curtain(f"sheer_{s}", -SHEER_W if sx < 0 else .0, SHEER_W, YS, 15, .020, sheer, 20 + sx, thick=0, nz=26, per=8)
    x0 = ex if sx < 0 else ex - DRAPE_W
    ob, pts, n, nz = curtain(f"drape_{s}", x0, DRAPE_W, YD, 8, .036, drape, 3 + sx, tie=(sx, .40))
    # gliders in the rail
    bm = bmesh.new()
    for f in range(9):
        bm_box(bm, (.006, .006, .024), (x0 + .02 + f * (DRAPE_W - .04) / 8, YD, TOP - .0255))
    from_bm(f"gliders_{s}", bm, root, rail)
    bm = bmesh.new()
    for f in range(12):
        bm_box(bm, (.005, .005, .024), ((-SHEER_W if sx < 0 else 0) + .03 + f * (SHEER_W - .06) / 11, YS, TOP - .0255))
    from_bm(f"sheer_gliders_{s}", bm, root, rail)
    # tie: a rope around the gathered cloth, ending at a wall hook, with a tassel
    k0 = min(range(nz + 1), key=lambda k: abs(pts[0 if sx < 0 else n, k].z - TIE_Z))
    row = [pts[i, k0] for i in range(n + 1)]
    xa, xb = min(p.x for p in row), max(p.x for p in row)
    ya, yb = min(p.y for p in row), max(p.y for p in row)
    cx, cy, rx, ry = (xa + xb) / 2, (ya + yb) / 2, (xb - xa) / 2 + .012, (yb - ya) / 2 + .012
    slope = .045
    for j, dz in enumerate((-.0075, .0075)):
        loop = [(cx + rx * math.copysign(abs(math.cos(t)) ** .7, math.cos(t)), cy + ry * math.copysign(abs(math.sin(t)) ** .7, math.sin(t)),
                 TIE_Z - .03 + dz + slope * sx * math.cos(t)) for t in [2 * math.pi * i / 48 for i in range(48)]]
        tube(f"tie_rope_{s}_{j+1}", loop, .0072, root, gold, 10, closed=True, uv=.03)
    hx = cx + sx * (rx + .004)
    cyl(f"tie_hook_{s}", .005, cy, (hx + sx * .004, 0, TIE_Z + .016), root, steel, 14, axis="y")
    cyl(f"tie_hook_plate_{s}", .018, -.004, (hx + sx * .004, 0, TIE_Z + .016), root, steel, 24, axis="y", bev=0)
    fx, fy, fz = cx - sx * rx * .35, cy - ry - .010, TIE_Z - .052
    lathe(f"tassel_head_{s}", [(0, -.052), (.012, -.050), (.015, -.040), (.012, -.030), (.016, -.020), (.016, -.010), (.008, 0), (0, .004)], root, gold, 20, loc=(fx, fy, fz), uv=.03)
    bm = bmesh.new()
    prof = []
    N = 40
    rings = []
    for z, r in ((-.046, .0125), (-.075, .019), (-.120, .023), (-.165, .024)):
        rings.append([bm.verts.new((r * (1 + .10 * (i % 2)) * math.cos(2 * math.pi * i / N), r * (1 + .10 * (i % 2)) * math.sin(2 * math.pi * i / N), z + (.004 * ((i * 7) % 5) / 5 if z < -.16 else 0))) for i in range(N)])
    for r0, r1 in zip(rings, rings[1:]):
        for i in range(N): bm.faces.new([r0[i], r0[(i + 1) % N], r1[(i + 1) % N], r1[i]])
    bm.faces.new(rings[0]); bm.faces.new(rings[-1][::-1])
    from_bm(f"tassel_skirt_{s}", bm, root, gold, loc=(fx, fy, fz), uv=.03, smooth=30)

finish(a, {
    "02_closeup_tie": dict(direction=(-.4, -1, .15), box=((-1.2, -.2, .75), (-.75, -.05, 1.2)), lens=70),
    "03_rail": dict(direction=(.4, -1, -.15), box=((-1.2, -.18, 2.3), (-.5, 0, 2.68)), lens=70),
}, hero=(-.4, -1, .14))
