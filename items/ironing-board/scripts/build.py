"""Ironing board on crossed steel legs, with a steam iron on its rest."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("ironing-board")
cover = mat("fabric_cover", "#a9bccb", .92, normal="linen_n.jpg", nstr=.25, sheen=.2)
white = mat("paint_white", "#f2f2f0", .35, coat=.3); steel = mat("metal_silver", "#cfcfce", .24, metal=1); blue = mat("plastic_blue", "#2c5f86", .30, coat=.4); black = mat("plastic_black", "#1f2022", .5)
tank = mat("tank_clear", "#9cc4dc", .08, alpha=.45)
H, X0, X1, HW = .900, -.700, .540, .190                      # the nose of the board is on the left
def outline(g):
    pts = []
    for i in range(61):                                      # half of the edge, from the nose to the back corner
        u = (i / 60) ** 1.6; x = X0 + (X1 - X0 - .04) * u
        pts.append((x, HW * (1 - (1 - min(1, u / .62)) ** 2.1) ** .60 if u else 0))
    pts += [(X1 - .04 + .04 * math.sin(q), HW - .04 + .04 * math.cos(q)) for q in (math.radians(15 * k) for k in range(1, 7))]
    full = pts + [(x, -y) for x, y in pts[::-1][:-1]]; n = len(full); out = []
    for i in range(n):
        p, q = Vector(full[i - 1]), Vector(full[(i + 1) % n]); d = (q - p).normalized(); out.append((full[i][0] + d.y * g * -1, full[i][1] + d.x * g))
    return out
ol = lambda g, z: [Vector((x, y, z)) for x, y in outline(g)]
loft("board", [ol(-.010, H - .034), ol(-.006, H - .030), ol(-.006, H - .0145)], root, steel, smooth=35)
loft("cover", [ol(-.0050, H - .026), ol(.0, H - .024), ol(.0015, H - .014), ol(-.001, H - .005), ol(-.007, H)], root, cover, smooth=60, uv=.12)
# legs: two frames of bent tube that cross at a pin
def frame(n, xt, xb, w, zt, m):
    pts = smooth_path([(xt, -w, zt), (xt + (xb - xt) * .5, -w, zt / 2 + .015)], 4)
    d = Vector((xb - xt, 0, .030 - zt)).normalized(); r = .035
    foot = lambda s: Vector((xb, s * w, .0275))
    p = [Vector((xt, -w, zt)), foot(-1) - d * r, foot(-1) - d * r * .35 + Vector((0, r * .35, 0)), foot(-1) + Vector((0, r, 0)), foot(1) - Vector((0, r, 0)), foot(1) - d * r * .35 - Vector((0, r * .35, 0)), foot(1) - d * r, Vector((xt, w, zt))]
    tube(n, p, .0110, root, m, 16)
    for s in (-1, 1): cyl(f"{n}_foot_{'front' if s < 0 else 'back'}", .0165, .045, (xb, s * (w - .060) - .0225, .0275 - .0110 + .0000), root, black, 20, bev=.004, axis="y")
frame("legs_outer", -.330, .420, .150, H - .054, white); frame("legs_inner", .300, -.420, .120, H - .054, white)
t = (H - .054 - .0275); zx = None
xo = lambda z: .420 + (-.330 - .420) * (z - .0275) / t; xi = lambda z: -.420 + (.300 + .420) * (z - .0275) / t
zc = .0275 + t * (.840 / (.750 + .720))
for s, n in ((-1, "front"), (1, "back")): cyl(f"pin_{n}", .0060, .062, (xo(zc), s * .135 - .031, zc), root, steel, 16, bev=.001, axis="y")
cyl("top_bar_outer", .0100, .324, (-.330, -.162, H - .054), root, white, 16, axis="y"); cyl("top_bar_inner", .0100, .264, (.300, -.132, H - .054), root, white, 16, axis="y")
for s, n in ((-1, "front"), (1, "back")): box(f"slide_rail_{n}", (.85, .012, .010), (-.025, s * .105, H - .0392), root, steel, bevel=.001)
# iron rest behind the wide end
RX = X1 + .150; rz = H - .020
tube("rest_frame", smooth_path([(X1 - .030, -.110, rz), (X1 + .050, -.110, rz), (RX + .115, -.110, rz), (RX + .140, -.085, rz), (RX + .140, .085, rz), (RX + .115, .110, rz), (X1 + .050, .110, rz), (X1 - .030, .110, rz)], 6), .0050, root, steel, 12)
for i in range(6): cyl(f"rest_wire_{i+1}", .0030, .222, (X1 + .040 + i * .042, -.111, rz + .0050), root, steel, 10, axis="y")
# the iron. It points along +X
I = empty("iron", root, (RX - .005, 0, rz + .0082))
def shape(l, w, z, back=0):
    out = []
    for i in range(48):
        q = 2 * math.pi * i / 48; c, s = math.cos(q), math.sin(q)
        k = max(0, c); x = l / 2 * (c if c > 0 else -abs(c) ** .55); y = w / 2 * math.copysign(abs(s) ** (1.0 + .5 * k if c > 0 else .55), s)
        out.append(Vector((x + back, y, z)))
    return out
loft("iron_plate", [shape(.250, .112, 0), shape(.254, .116, .002), shape(.254, .116, .007), shape(.248, .110, .0088)], root, steel, smooth=40, parent=I)
loft("iron_body", [shape(.238, .102, .0090), shape(.240, .106, .014), shape(.232, .102, .030, -.002), shape(.205, .086, .050, -.010), shape(.180, .066, .060, -.016)], root, blue, smooth=50, parent=I)
loft("iron_tank", [shape(.150, .060, .0604, .004), shape(.144, .058, .076, .002), shape(.120, .046, .084, -.004)], root, tank, smooth=50, parent=I)
hp = smooth_path([(.055, 0, .080), (.060, 0, .108), (.030, 0, .130), (-.040, 0, .134), (-.095, 0, .122), (-.108, 0, .085), (-.098, 0, .054)], 6); rs = []
for i, p in enumerate(hp):
    d = (hp[min(i + 1, len(hp) - 1)] - hp[max(i - 1, 0)]).normalized(); nn = Vector((d.z, 0, -d.x)); rs.append([p + nn * u + Vector((0, v, 0)) for u, v in rounded_rect(.020, .030, .009, 4)])
loft("iron_handle", rs, root, white, smooth=50, parent=I)
rs = []
for p, d in ((hp[14], 1), (hp[17], 1), (hp[20], 1), (hp[23], 1)): rs.append([p + Vector((0, v, u - .0045)) for u, v in rounded_rect(.014, .031, .006, 4)])
loft("iron_grip", rs, root, black, smooth=50, parent=I)
cyl("iron_steam_button", .0075, .0080, (.034, 0, .134), root, blue, 20, bev=.002, parent=I); lathe("iron_dial", [(0, .0838), (.017, .0838), (.017, .090), (.014, .0925), (0, .0925)], root, white, 28, loc=(-.020, 0, 0), parent=I)
tube("iron_cord", smooth_path([(-.108, 0, .110), (-.135, .004, .112), (-.150, .040, .070), (-.120, .118, .010), (-.105, .150, -.090), (-.090, .152, -.260), (-.060, .140, -.420), (-.030, .120, -.500)], 8), .0032, root, black, 10, parent=I)
box("iron_plug", (.024, .020, .036), (-.028, .119, -.516), root, black, bevel=.005, seg=3, parent=I)
for i, y in enumerate((-.006, .006)): cyl(f"iron_plug_pin_{i+1}", .0022, .0190, (-.028, .119 + y, -.5525), root, steel, 10, parent=I)
finish(a, {
    "02_closeup_iron": dict(direction=(.4, -1, .45), box=((.54, -.12, .87), (.84, .12, 1.04)), lens=70),
    "03_closeup_legs": dict(direction=(-.4, -1, .30), box=((-.45, -.18, 0), (.10, .18, .50)), lens=65),
}, hero=(.50, -1, .40))
