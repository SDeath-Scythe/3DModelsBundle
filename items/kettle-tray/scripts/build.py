"""Kettle tray: a wood tray with a kettle, two cups on saucers, spoons and a box of tea bags, coffee and sugar."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("kettle-tray")
wood = mat("wood_walnut", "#c9a98e", .45, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.2, coat=.15)
steel = mat("metal_silver", "#d3d5d8", .22, metal=1)
black = mat("plastic_black", "#1b1c1e", .42)
china = mat("china_white", "#f6f5f1", .15, coat=.5)
tea = mat("paper_green", "#5f8a4c", .6)
coffee = mat("paper_brown", "#6a4128", .55)
sugar = mat("paper_white", "#f3f1ea", .7)
red = mat("paper_red", "#b0413a", .6)
lamp_ = mat("light_blue", "#6fc3ff", .4, emit="#59b8ff", estr=2)
W, D = .420, .300
box("tray_floor", (W - .020, D - .020, .008), (0, 0, .0044), root, wood, bevel=0, uv=1.2)
for s, c, L, ax in (("front", (0, -D / 2 + .006), W, "x"), ("back", (0, D / 2 - .006), W, "x"), ("left", (-W / 2 + .006, 0), D - .0245, "y"), ("right", (W / 2 - .006, 0), D - .0245, "y")):
    box(f"tray_side_{s}", (L, .012, .042) if ax == "x" else (.012, L, .042), (*c, .021), root, wood, bevel=.0025, uv=1.2, grain=ax)
for sx, s in ((-1, "left"), (1, "right")): tube(f"tray_handle_{s}", smooth_path([Vector((sx * (W / 2 - .002), -.050, .028)), Vector((sx * (W / 2 + .018), -.048, .030)), Vector((sx * (W / 2 + .024), 0, .031)), Vector((sx * (W / 2 + .018), .048, .030)), Vector((sx * (W / 2 - .002), .050, .028))], 6), .0045, root, steel, 14)
Z = .0083
# kettle on its base, spout to the front left
K = empty("kettle", root, (-.095, .045, Z)); K.rotation_euler.z = math.radians(-35)
kb = dict(loc=(-.095, .045, Z))
lathe("kettle_base", [(0, 0), (.078, 0), (.080, .003), (.080, .012), (.074, .017), (0, .017)], root, black, 56, **kb)
lathe("kettle_body", [(0, .0195), (.066, .0195), (.0725, .025), (.0725, .034), (.070, .075), (.062, .130), (.054, .165), (.051, .176), (.0485, .1765), (0, .1765)], root, steel, 64, parent=K)
lathe("kettle_foot", [(.060, .0165), (.0745, .0165), (.0755, .020), (.0755, .034), (.0732, .036), (.060, .030), (.060, .0165)], root, black, 56, parent=K)
lathe("kettle_lid", [(0, .1762), (.0495, .1762), (.049, .180), (.036, .190), (.012, .194), (0, .194)], root, black, 56, parent=K)
lathe("kettle_knob", [(0, .1935), (.0065, .1935), (.0065, .200), (.013, .204), (.013, .210), (.010, .213), (0, .213)], root, steel, 32, parent=K)
def ring(c, w_, h_, dirv):
    u_ = Vector((0, 1, 0)); up = Vector((0, 0, 1)); return [c + u_ * w_ * math.cos(t) + up * h_ * math.sin(t) for t in [2 * math.pi * i / 20 for i in range(20)]]
loft("kettle_spout", [ring(Vector((-.050, 0, .142)), .021, .027, 0), ring(Vector((-.066, 0, .153)), .016, .017, 0), ring(Vector((-.078, 0, .164)), .010, .009, 0), ring(Vector((-.084, 0, .171)), .0075, .005, 0)], root, steel, parent=K, smooth=50)
h = smooth_path([Vector((.044, 0, .172)), Vector((.070, 0, .182)), Vector((.103, 0, .172)), Vector((.112, 0, .130)), Vector((.104, 0, .085)), Vector((.066, 0, .058))], 7)
loft("kettle_handle", [[p + Vector((0, 1, 0)) * y + n_ * z for y, z in rounded_rect(.022, .013, .005, 4)] for p, n_ in ((p, (h[min(i + 1, len(h) - 1)] - h[max(i - 1, 0)]).normalized().cross(Vector((0, 1, 0)))) for i, p in enumerate(h))], root, black, parent=K, smooth=50)
box("kettle_switch", (.016, .012, .008), (.0942 + .0031, 0, .0752 - .0040), root, lamp_, bevel=.002, parent=K, rot=(0, math.radians(-37.5), 0))
# cups upside up on saucers, a spoon on each saucer
def cup(n, x, y, ang):
    C = empty(f"cup_{n}", root, (x, y, Z)); C.rotation_euler.z = math.radians(ang)
    lathe(f"saucer_{n}", [(0, 0), (.036, 0), (.040, .003), (.068, .011), (.0695, .0128), (.0680, .0138), (.040, .0062), (.026, .0050), (0, .0050)], root, china, 56, parent=C)
    lathe(f"cup_body_{n}", [(0, .0046), (.0235, .0046), (.0245, .0085), (.030, .016), (.0385, .036), (.0415, .062), (.0410, .0635), (.0398, .062), (.0368, .037), (.0285, .0185), (.018, .0125), (0, .0115)], root, china, 56, parent=C)
    tube(f"cup_handle_{n}", smooth_path([Vector((.0390, 0, .054)), Vector((.054, 0, .055)), Vector((.0605, 0, .043)), Vector((.052, 0, .028)), Vector((.0335, 0, .0245))], 6), .0036, root, china, 14, parent=C)
    q = Vector((0, -.052, .0142))
    tube(f"spoon_handle_{n}", smooth_path([Vector((-.052, -.050, .0165)), Vector((-.010, -.052, .0150)), Vector((.028, -.050, .0152))], 5), .0016, root, steel, 10, parent=C)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=12, radius=1, matrix=Matrix.Translation((.041, -.0485, .0156)) @ Matrix.Diagonal((.0155, .0100, .0024, 1)))
    from_bm(f"spoon_bowl_{n}", bm, root, steel, parent=C)
cup(1, .062, -.066, 20); cup(2, .118, .066, -40)
# box with sachets
bx, by, bw, bd, bh = -.112, -.098, .150, .058, .044
box("box_floor", (bw - .002, bd - .002, .004), (bx, by, Z + .0018), root, wood, bevel=0, uv=1.2)
for s, c, L, ax in (("front", (bx, by - bd / 2 + .003), bw, "x"), ("back", (bx, by + bd / 2 - .003), bw, "x"), ("left", (bx - bw / 2 + .003, by), bd - .0125, "y"), ("right", (bx + bw / 2 - .003, by), bd - .0125, "y"), ("middle_1", (bx - .024, by), bd - .0125, "y"), ("middle_2", (bx + .024, by), bd - .0125, "y")):
    box(f"box_side_{s}", (L, .006, bh) if ax == "x" else (.006, L, bh), (*c, Z + bh / 2), root, wood, bevel=.001, uv=1.2, grain=ax)
n = 0
for x, m, w_, hh, k in ((bx - .0485, tea, .036, .060, 6), (bx, coffee, .034, .066, 5), (bx + .0485, sugar, .026, .072, 5)):
    for i in range(k):
        n += 1; y = by - .0165 + i * .033 / (k - 1); t = (i % 3 - 1) * .035
        mm = red if m is tea and i % 3 == 1 else m
        box(f"sachet_{n}", (w_, .0032, hh), (x, y, Z + .0040 + hh / 2), root, mm, bevel=.0012, rot=(0, t * .5, 0))
        box(f"sachet_edge_{n}", (w_ - .001, .0048, .005), (x + t * .5 * (hh / 2 - .004), y, Z + .0040 + hh - .0045), root, sugar if mm is not sugar else tea, bevel=0, rot=(0, t * .5, 0))
finish(a, {
    "02_closeup_cup": dict(direction=(-.4, -1, .55), box=((-.0, -.14, 0), (.13, .0, .08)), lens=75),
    "03_closeup_sachets": dict(direction=(.3, -1, .6), box=((-.19, -.13, .01), (-.03, -.06, .09)), lens=75),
}, hero=(-.45, -1, .55))
