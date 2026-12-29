"""Wide roller blind: a slim top case, plain cream cloth, a bottom bar and a bead chain with its wall clip.
Wall side is y = 0, the bottom bar hangs at z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
W, H = 1.800, 2.400                                        # cloth width, whole height
a = args()
root = start("roller-blind")
cloth = mat("fabric_cream", "#d9cfb8", .88, normal="linen_n.jpg", nstr=.35, sheen=.15)
white = mat("metal_white", "#ecebe6", .4)
grey = mat("plastic_grey", "#c9c8c4", .5)
Y, TOP = -.046, H - .042                                   # the roller's middle line
# case: an L shaped cover with a rounded front corner, open underneath
pts = [(0, H)] + [(-.072 - .016 * math.sin(t), H - .016 + .016 * math.cos(t)) for t in [math.pi / 2 * i / 6 for i in range(7)]] + [(-.088, H - .086), (-.0856, H - .086)] + [(-.072 - .0136 * math.sin(t), H - .016 + .0136 * math.cos(t)) for t in [math.pi / 2 * (6 - i) / 6 for i in range(7)]] + [(-.0024, H - .0024), (-.0024, H - .086), (0, H - .086)]
prism("case", pts, -W / 2 - .020, W / 2 + .020, root, white, plane="yz", bevel=0, smooth=35)
for sx, s in ((-1, "left"), (1, "right")):
    prism(f"end_cap_{s}", [(0, H - .090), (0, H + .0020)] + [(-.073 - .017 * math.sin(t), H - .015 + .017 * math.cos(t)) for t in [math.pi / 2 * i / 6 for i in range(7)]] + [(-.090, H - .090)], sx * (W / 2 + .0202), sx * (W / 2 + .0242), root, grey, plane="yz", bevel=.0008, smooth=35)
    cyl(f"roller_pin_{s}", .008, .0195, (W / 2 + .0010 if sx > 0 else -W / 2 - .0205, Y, TOP), root, grey, 20, axis="x")
R = .0225
cyl("roller", R, W, (-W / 2, Y, TOP), root, cloth, 40, axis="x", uv=.12)
# the cloth leaves the back of the roll and hangs straight, with a very slight wave across it
nx, nz = 60, 40; T = .0007; z1 = TOP; z0 = .0195; yb = Y + R + .0004
bm = bmesh.new(); lay = bm.loops.layers.uv.new("UVMap"); V = {}
for i in range(nx + 1):
    for k in range(nz + 1):
        u, v = i / nx, k / nz; w = math.sin(math.pi * v)
        y = yb + w * (.0030 * math.sin(u * 11 + .4) + .0022 * noise.noise(Vector((u * 5, v * 1.2, 4))))
        for s, o in ((0, -T / 2), (1, T / 2)): V[i, k, s] = bm.verts.new((-W / 2 + W * u, y + o, z0 + (z1 - z0) * v))
def F(q):
    f = bm.faces.new([V[c] for c in q])
    for l, c in zip(f.loops, q): l[lay].uv = (c[0] / nx * W / .12, c[1] / nz * H / .12)
for i in range(nx):
    for k in range(nz):
        c = [(i, k), (i + 1, k), (i + 1, k + 1), (i, k + 1)]; F([(*p, 0) for p in c]); F([(*p, 1) for p in c[::-1]])
    F([(i, 0, 0), (i, 0, 1), (i + 1, 0, 1), (i + 1, 0, 0)]); F([(i, nz, 1), (i, nz, 0), (i + 1, nz, 0), (i + 1, nz, 1)])
for k in range(nz):
    F([(0, k, 1), (0, k, 0), (0, k + 1, 0), (0, k + 1, 1)]); F([(nx, k, 0), (nx, k, 1), (nx, k + 1, 1), (nx, k + 1, 0)])
from_bm("cloth", bm, root, cloth, keep_uv=True, smooth=80)
box("bottom_bar", (W + .002, .013, .026), (0, yb, .0132), root, white, bevel=.004)
for sx, s in ((-1, "left"), (1, "right")): box(f"bottom_cap_{s}", (.003, .0142, .0272), (sx * (W / 2 + .0026), yb, .0136), root, grey, bevel=.001)
# bead chain: a long loop at the right end, through a clip on the wall
cx, r0 = W / 2 + .0110, .019; zb = .95; bm = bmesh.new(); path = []
L = TOP - zb
def at(s):
    s %= 2 * L + 2 * math.pi * r0
    if s < L: return Y - r0, zb + s
    s -= L
    if s < math.pi * r0: t = s / r0; return Y - r0 * math.cos(t), TOP + r0 * math.sin(t)
    s -= math.pi * r0
    if s < L: return Y + r0, TOP - s
    t = (s - L) / r0; return Y + r0 * math.cos(t), zb - r0 * math.sin(t)
tot = 2 * L + 2 * math.pi * r0; nb = int(tot / .0060)
for i in range(nb):
    y, z = at(tot * i / nb); bm_lathe(bm, [(0, -.0022), (.0018, -.0012), (.0018, .0012), (0, .0022)], 6, (cx, y, z))
from_bm("bead_chain", bm, root, grey, smooth=80)
tube("chain_cord", [(cx, *at(tot * i / 160)) for i in range(160)], .0006, root, grey, 5, closed=True)
box("chain_clip", (.012, .0265, .040), (cx + .0001, -.0134, zb + .006), root, grey, bevel=.002)
finish(a, {
    "02_closeup_case": dict(direction=(.7, -1, .1), box=((.55, -.1, 2.15), (.93, 0, 2.4)), lens=70),
    "03_bottom_bar": dict(direction=(-.5, -1, .4), box=((-.92, -.08, 0), (-.55, 0, .25)), lens=70),
}, hero=(-.5, -1, .12))
