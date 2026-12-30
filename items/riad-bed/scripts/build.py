"""Riad double bed: a cedar bed with three horseshoe arches in the headboard, star lattice on painted boards, white bedding and a
striped throw with tassels. The bedding comes from _shared/beds.py. Run from the repo root: python3 items/riad-bed/scripts/build.py items/riad-bed"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from moorish import *
from beds import bed, MAT_TOP

BW, BL = 1.80, 2.00                                             # mattress
ARCH, POST = .65, .09                                           # one arch of the headboard, and its posts
HY = 1.03                                                       # front of the headboard
FOOT, SPR, CROWN, FRIEZE = .60, 1.10, 1.52, 1.65                # heights: foot of the arches, where they turn, top of their field, top of the frieze
R, CZ = .245, .10                                               # the horseshoe: radius, and its middle above SPR
THROW_Y, THROW_W, HANG = -.52, .62, .13                         # the throw: middle, width, how far it hangs down

a = args()
root, bv = bed("riad-bed", BW, BL, 2, knot=None, divan=False, cushion_name="cushion_red", fine=.66,
               cloth=dict(name="fabric_throw", color="#8c3524", rough=.85, normal="linen_n.jpg", nstr=.35, sheen=.25))
w = cedar(); dark = mat("wood_walnut", "#ffffff", .5, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.4)
paint = mat("paint_teal", "#1d5254", .6); br = mat("brass", "#b98a3e", .28, metal=1)
red, cream, gold = mat("fabric_throw"), mat("fabric_cream", "#e6dcc4", .85, normal="linen_n.jpg", nstr=.35), mat("fabric_saffron", "#c98a2b", .85, normal="linen_n.jpg", nstr=.35)
SIDES = ((-1, "left"), (1, "right"))
HW = ARCH * 1.5                                                 # half the width between the posts


# ---- headboard
def horseshoe(name, x):
    """Board with a horseshoe opening. The section (from the outside edge to the opening) runs up one leg, round and down the other."""
    a0 = -math.asin(CZ / R); n = 48; hw = ARCH / 2 - .0005; top = CROWN - SPR; low = FOOT - SPR; fw = R * math.cos(a0)
    base = arc(R, CZ, n); out = [(hw, low)] + around(base, CZ, hw, top) + [(-hw, low)]
    def ring(o): return [(fw + o, low)] + [((R + o) * math.cos(t), CZ + (R + o) * math.sin(t)) for t in (a0 + (math.pi - 2 * a0) * i / n for i in range(n + 1))] + [(-fw - o, low)]
    rows = [(out, .034), (out, .008), (ring(.040), .008), (ring(.036), .001), (ring(.024), .001), (ring(.020), .006), (ring(.004), .006), (ring(0), .010), (ring(0), .034)]
    return loft(name, [[(x + r[i][0], HY + y, SPR + r[i][1]) for r, y in rows] for i in range(n + 3)], root, w, smooth=30, uv=.8, grain="z")


for i in range(3): horseshoe(f"arch_{i+1}", (i - 1) * ARCH)
for i in range(3): star_grille(f"headboard_lattice_{i+1}", (i - 1) * ARCH - .254, (i - 1) * ARCH + .254, FOOT + .012, SPR + CZ + R + .010, HY + .042, .2167, .0105, .012, root, dark, light=True)
box("headboard_painted", (2 * HW, .012, FRIEZE - FOOT + .04), (0, HY + .056, (FRIEZE + FOOT) / 2), root, paint, bevel=0)
for i in range(9): box(f"back_board_{i+1}", (2 * HW / 9 - .002, .018, FRIEZE - .12), (-HW + 2 * HW / 9 * (i + .5), HY + .0725, (FRIEZE + .12) / 2), root, w, bevel=.002, uv=.8, grain="z")
box("headboard_low", (2 * HW, .050, FOOT - .12), (0, HY + .034, (FOOT + .12) / 2 - .0005), root, w, bevel=.003, uv=.8, grain="x")
box("arch_sill", (2 * HW, .046, .030), (0, HY + .012, FOOT - .004), root, w, bevel=.006, uv=.8, grain="x")
for i, x in enumerate((-ARCH / 2, ARCH / 2)):                   # slim columns between the arches
    lathe(f"column_{i+1}", [(0, 0), (.024, 0), (.024, .016), (.019, .022), (.021, .030), (.015, .040), (.0125, .80), (.0165, .845), (.014, .850), (.014, .858), (.025, .888), (.025, .906), (0, .906)],
          root, dark, 24, loc=(x, HY + .001, FOOT + .011), smooth=40, uv=.4)
star_grille("frieze_lattice", -HW + .002, HW - .002, CROWN + .024, FRIEZE - .002, HY + .036, .1083, .0065, .012, root, w, light=True)
box("frieze_rail", (2 * HW, .046, .028), (0, HY + .023, CROWN + .012), root, w, bevel=.005, uv=.8, grain="x")
for n, y0, z0, z1 in (("cornice_low", .000, FRIEZE - .001, FRIEZE + .030), ("cornice_middle", -.014, FRIEZE + .030, FRIEZE + .056), ("cornice_top", -.030, FRIEZE + .056, FRIEZE + .086)):
    box(n, (2 * HW, .084 - y0, z1 - z0 - .0004), (0, HY + (.084 + y0) / 2, (z0 + z1) / 2), root, w, bevel=.006, uv=.8, grain="x")
ZC = FRIEZE + .0855; M_ = 2 * HW / 13                           # stepped battlements, as on a riad wall
for i in range(13):
    u = M_ / 2 - .006; P = [(-u, 0), (u, 0), (u, .030), (u * .66, .030), (u * .66, .056), (u * .33, .056), (u * .33, .082), (-u * .33, .082), (-u * .33, .056), (-u * .66, .056), (-u * .66, .030), (-u, .030)]
    prism(f"battlement_{i+1}", P, HY + .010, HY + .040, root, w, bevel=.003, loc=((i - 6) * M_, 0, ZC), uv=.8, grain="x")
for s, n in SIDES:
    x = s * (HW + POST / 2); ZP = FRIEZE + .100
    box(f"post_{n}", (POST - .001, .110, ZP), (x, HY + .036, ZP / 2), root, w, bevel=.006, uv=.8, grain="z")
    for j, (z0, z1) in enumerate(((.66, 1.06), (1.14, 1.54))): box(f"post_{n}_inlay_{j+1}", (.034, .010, z1 - z0), (x, HY - .020, (z0 + z1) / 2), root, dark, bevel=.004, uv=.8, grain="z")
    for j, z in enumerate((.61, 1.10, 1.59)): lathe(f"post_{n}_stud_{j+1}", [(0, 0), (.020, 0), (.019, .005), (.012, .010), (0, .013)], root, br, 24, loc=(x, HY - .0185, z), smooth=50).rotation_euler = (math.radians(90), 0, 0)
    lathe(f"finial_{n}", [(0, 0), (.044, 0), (.044, .012), (.026, .020), (.018, .032), (.036, .056), (.041, .078), (.034, .102), (.016, .118), (.011, .130), (.006, .150), (0, .160)], root, w, 32, loc=(x, HY + .036, ZP - .0005), smooth=50, uv=.4)

# ---- the base: a painted box, with star lattice in cedar frames in front of it
X0, YF, YB = .892, -.982, HY + .008                             # outside faces: side, foot, and where the sides meet the headboard
Z0, Z1, ZT = .070, .118, .305
box("base_box", (2 * X0 - .076, YB - YF - .040, .290), (0, (YF + YB) / 2 + .018, .215), root, paint, bevel=0)
box("base_top", (2 * X0 - .080, YB - YF - .040, .012), (0, (YF + YB) / 2 + .018, .3625), root, w, bevel=.002, uv=.8)


def side_frame(name, L, n, loc, turn):
    """Frame with n lattice fields, L long, its outside on the local y = 0, looking to local -Y."""
    pv = empty(name, root, loc); pv.rotation_euler = (0, 0, turn); q = .050; p = (L - q) / n
    box(name + "_rail_low", (L, .036, Z1 - Z0), (0, .018, (Z0 + Z1) / 2), root, w, bevel=.004, uv=.8, grain="x", parent=pv)
    box(name + "_rail_top", (L, .036, .365 - ZT), (0, .018, (ZT + .365) / 2), root, w, bevel=.004, uv=.8, grain="x", parent=pv)
    for i in range(n + 1): box(f"{name}_stile_{i+1}", (q, .035, ZT - Z1 + .004), (-L / 2 + q / 2 + p * i, .0185, (Z1 + ZT) / 2), root, w, bevel=.003, uv=.8, grain="z", parent=pv)
    for i in range(n):
        c = -L / 2 + q / 2 + p * (i + .5); h = (p - q) / 2 + .001
        star_grille(f"{name}_lattice_{i+1}", c - h, c + h, Z1 - .001, ZT + .001, .022, p / 3 if n > 3 else .187, .0085, .012, root, dark, parent=pv, light=True)
    for i in range(1, n): bpy.data.objects[f"{name}_lattice_{i+1}"].data = bpy.data.objects[name + "_lattice_1"].data; bpy.data.objects[f"{name}_lattice_{i+1}"].location.x = p * i        # one mesh for all fields


LS = YB - YF - .080
side_frame("foot_frame", 2 * X0 - .160, 4, (0, YF, 0), 0)
side_frame("side_left", LS, 4, (-X0, YF + .080 + LS / 2, 0), math.radians(-90)); side_frame("side_right", LS, 4, (X0, YF + .080 + LS / 2, 0), math.radians(90))
for s, n in SIDES:                                              # corner posts of the foot end, on ball feet
    x, y = s * (X0 - .037), YF + .037
    box(f"corner_{n}", (.084, .084, .315), (x, y, .0505 + .1575), root, w, bevel=.006, uv=.8, grain="z")
    lathe(f"foot_{n}", [(0, 0), (.022, 0), (.034, .010), (.038, .026), (.032, .042), (.026, .051), (0, .051)], root, dark, 28, loc=(x, y, 0), smooth=50, uv=.4)
    for f, (dx, dy, rot) in enumerate(((0, -.0415, (90, 0, 0)), (s * .0415, 0, (0, 90 * s, 0)))): lathe(f"corner_{n}_stud_{f+1}", [(0, 0), (.018, 0), (.017, .005), (.011, .009), (0, .012)], root, br, 24, loc=(x + dx, y + dy, .20), smooth=50).rotation_euler = [math.radians(v) for v in rot]


# ---- the throw across the foot: it follows the duvet and hangs down on both sides
def throw(nx=100, ny=62, t=.007):
    XE, RR = BW / 2 - .06, .06; L2 = RR * math.pi / 2; LT = 2 * (HANG + L2 + XE); zc = MAT_TOP - RR
    bm = bmesh.new(); lay = bm.loops.layers.uv.new("UVMap"); T, B = {}, {}
    for i in range(nx + 1):
        s = -LT / 2 + LT * i / nx; e = abs(s) - XE; sx = math.copysign(1, s)
        if e <= 0: o, d = Vector((s, 0, zc)), Vector((0, 0, 1))
        elif e < L2: o, d = Vector((sx * XE, 0, zc)), Vector((sx * math.sin(e / RR), 0, math.cos(e / RR)))
        else: o, d = Vector((sx * XE, 0, zc - (e - L2))), Vector((sx, 0, 0))
        for j in range(ny + 1):
            v = 2 * j / ny - 1; q = Vector((o.x, THROW_Y + v * THROW_W / 2 + .010 * noise.noise(Vector((s * 2.2, 3, 1))), o.z))
            hit = bv.ray_cast(q + d * .6, -d); h = (hit[0] - q).dot(d) if hit[0] else RR
            rim = min(1, (1 - abs(v)) * 12 + .3, (1 - abs(s) / (LT / 2)) * 40 + .4)
            wv = .005 * (1 + noise.noise(Vector((s * 4, v * 2.4, 8)))) * rim
            B[i, j] = bm.verts.new(q + d * (h + .002)); T[i, j] = bm.verts.new(q + d * (h + .002 + wv + t * rim ** .5))
    def colour(j):                                              # stripes, the same from both edges
        k = min(j, ny - 1 - j); return 1 if k in (4, 5, 6, 12, 13, 14, 24) else 2 if k in (8, 9, 10, 27, 28) else 0
    def quad(q, j):
        f = bm.faces.new([V[k] for V, k in q]); f.material_index = colour(j)
        for l, (V, k) in zip(f.loops, q): l[lay].uv = (k[0] / nx * LT / .25, k[1] / ny * THROW_W / .25)
    for i in range(nx):
        for j in range(ny):
            q = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]; quad([(T, k) for k in q], j)
            if min(i, nx - 1 - i) < 6 or min(j, ny - 1 - j) < 3: quad([(B, k) for k in q[::-1]], j)                    # the rest of the underside lies on the duvet
        for j, z in ((0, 0), (ny, ny - 1)): q = [(B, (i, j)), (B, (i + 1, j)), (T, (i + 1, j)), (T, (i, j))]; quad(q if j == 0 else q[::-1], z)
    for i in (0, nx):
        for j in range(ny): q = [(B, (i, j)), (T, (i, j)), (T, (i, j + 1)), (B, (i, j + 1))]; quad(q if i == 0 else q[::-1], j)
    ends = {n: [(B[i, j].co + T[i, j].co) / 2 for j in range(2, ny, 3)] for i, n in ((0, "left"), (nx, "right"))}
    for v in [v for v in bm.verts if not v.link_faces]: bm.verts.remove(v)
    from_bm("throw", bm, root, [red, cream, gold], keep_uv=True, smooth=70)
    for n, pts in ends.items():
        bm = bmesh.new()
        for k, p in enumerate(pts): bm_lathe(bm, [(0, -.058), (.0085, -.057), (.0075, -.030), (.0042, -.020), (.0068, -.013), (.0062, -.005), (0, .002)], 10, c=p, mi=k % 2)
        from_bm(f"tassels_{n}", bm, root, [cream, red], smooth=60, uv=.1)


throw()
finish(a, {"02_headboard": dict(direction=(-.35, -1, .16), box=((-.72, .95, 1.02), (.45, 1.1, 1.72)), lens=65),
           "03_throw_and_base": dict(direction=(-1, -.95, .45), box=((-.98, -1.0, .02), (-.35, -.2, .62)), lens=65)})
