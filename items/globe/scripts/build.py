"""Floor globe: a map of the world in old colours, in a brass ring on a turned walnut stand."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("globe")
wood = mat("wood_walnut", "#ffffff", .38, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.30)
brass = mat("metal_brass", "#c39a55", .26, metal=1)
world = mat("map_world", "#ffffff", .38, tex="map_world.jpg", coat=.35)
R, CZ = .200, .900
# the ball. The map starts in the back, and the Middle East looks to the front
bm = bmesh.new(); lay = bm.loops.layers.uv.new("UVMap"); NU, NV = 72, 36; G = []
for j in range(NV + 1):
    la = -math.pi / 2 + math.pi * j / NV
    G.append([bm.verts.new((R * math.cos(la) * math.cos(t), R * math.cos(la) * math.sin(t), R * math.sin(la))) for t in (math.radians(360 * i / NU - 180 - 35 - 90) for i in range(NU))] if 0 < j < NV else [bm.verts.new((0, 0, R * (1 if j else -1)))])
for j in range(NV):
    for i in range(NU):
        k = (i + 1) % NU; q, p = G[j], G[j + 1]
        c = [(q[0], i + .5, j), (p[k], i + 1, j + 1), (p[i], i, j + 1)] if j == 0 else [(q[i], i, j), (q[k], i + 1, j), (p[0], i + .5, j + 1)] if j == NV - 1 else [(q[i], i, j), (q[k], i + 1, j), (p[k], i + 1, j + 1), (p[i], i, j + 1)]
        f = bm.faces.new([v for v, _, _ in c])
        for l, (_, u, v) in zip(f.loops, c): l[lay].uv = (u / NU, v / NV)
AX = empty("axis", root, (0, 0, CZ)); AX.rotation_euler.y = math.radians(23.5)
from_bm("globe_ball", bm, root, world, smooth=80, keep_uv=True, parent=AX)
for s, n in ((-1, "south"), (1, "north")):
    cyl(f"pin_{n}", .0045, .0300, (0, 0, s * (R + .0140) - .0150), root, brass, 16, parent=AX)
    lathe(f"pin_{n}_cap", [(r, s * z) for r, z in ((0, R + .0240), (.0110, R + .0240), (.0110, R + .0280), (.0060, R + .0350), (0, R + .0370))], root, brass, 20, parent=AX)
# meridian ring, with small notches every ten degrees
def ring(name, r0, r1, t, m, z=0, n=120):
    rs = [[Vector((r * math.cos(q), y, z + r * math.sin(q))) for r, y in ((r0, -t), (r1 - .001, -t), (r1, -t + .001), (r1, t - .001), (r1 - .001, t), (r0, t))] for q in (2 * math.pi * i / n for i in range(n))]
    return loft(name, rs, root, m, closed=True, smooth=30, loc=(0, 0, CZ))
ring("meridian", R + .0080, R + .0240, .0040, brass)
bm = bmesh.new()
for i in range(36):
    q = math.radians(10 * i + 23.5); u = Vector((math.cos(q), 0, math.sin(q))); v = Vector((-u.z, 0, u.x)); l = .010 if i % 3 == 0 else .006
    for s in (-1, 1):
        c = [u * (R + .0095) + v * .0005 * e for e in (-1, 1)] + [u * (R + .0095 + l) + v * .0005 * e for e in (1, -1)]
        bm_prism(bm, [(p.x, p.z) for p in c], s * .00405, s * .0046)
from_bm("meridian_marks", bm, root, mat("mark_dark", "#4a3418", .6), loc=(0, 0, CZ))
# stand
zt = CZ - R - .0225
lathe("cradle", [(0, zt - .060), (.012, zt - .060), (.014, zt - .040), (.026, zt - .022), (.030, zt - .010), (.030, zt - .0025), (.026, zt), (0, zt)], root, brass, 40)
for s, n in ((-1, "front"), (1, "back")): box(f"cradle_cheek_{n}", (.044, .006, .026), (0, s * .0076, zt + .008), root, brass, bevel=.0015)
z0 = zt - .0605
col = [(0, .150), (.030, .150), (.036, .156), (.036, .172), (.026, .182), (.022, .200), (.030, .236), (.040, .270), (.042, .292), (.034, .320), (.022, .345), (.019, .360), (.027, .368), (.027, .378), (.019, .386), (.0165, .420), (.0175, .500), (.022, .545), (.031, .556), (.033, .568), (.033, .576), (.026, .586), (.022, z0), (0, z0)]
lathe("column", col, root, wood, 48, smooth=40)
bm = bmesh.new(); bm_cyl(bm, .042, .088, .1495, 48, bev=.004); from_bm("hub", bm, root, wood, smooth=40)
lathe("hub_drop", [(0, .040), (.008, .042), (.016, .056), (.014, .066), (.024, .074), (.030, .0875), (0, .0875)], root, wood, 32, smooth=40)
for k in range(3):
    an = math.radians(-90 + 120 * k); u = Vector((math.cos(an), math.sin(an), 0)); w = Vector((-u.y, u.x, 0)); Z = Vector((0, 0, 1))
    pts = smooth_path([u * .030 + Z * .122, u * .085 + Z * .126, u * .150 + Z * .090, u * .205 + Z * .040, u * .250 + Z * .020, u * .276 + Z * .022], 8); rs = []
    for i, p in enumerate(pts):
        d = (pts[min(i + 1, len(pts) - 1)] - pts[max(i - 1, 0)]).normalized(); nn = w.cross(d); t = i / (len(pts) - 1); hw, hh = .0150 - .003 * t, (.026 * (1 - t) + .013 * t)
        rs.append([p + w * x + nn * z for x, z in rounded_rect(hw * 2, hh * 2 * .8, .006, 3)])
    loft(f"leg_{k+1}", rs, root, wood, smooth=40, dome=.006, uv=.6)
    lathe(f"foot_{k+1}", [(0, 0), (.014, 0), (.016, .003), (.014, .0115), (0, .0120)], root, brass, 24, loc=u * .262)
finish(a, {
    "02_closeup_map": dict(direction=(-.15, -1, .25), box=((-.12, -.2, .84), (.12, -.1, 1.04)), lens=70),
    "03_closeup_stand": dict(direction=(-.5, -1, .45), box=((-.2, -.25, 0), (.2, .2, .32)), lens=65),
}, hero=(-.45, -1, .30))
