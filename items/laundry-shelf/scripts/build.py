"""Laundry shelf: chrome wire shelves with folded sheets, towels, soap and two baskets."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from linen import *
from lettering import letters
a = args()
root = start("laundry-shelf")
steel = mat("metal_silver", "#cfcfce", .24, metal=1); black = mat("plastic_black", "#1f2022", .5); white_t = mat("fabric_towel", "#f4f2ec", .97, normal="velvet_n.jpg", nstr=.5, sheen=.4); sheet = mat("fabric_sheet", "#eef0ee", .95, normal="linen_n.jpg", nstr=.25, sheen=.3)
blue = mat("plastic_blue", "#2c5f86", .35, coat=.3); wht = mat("plastic_white", "#eeeeea", .38, coat=.3); green = mat("plastic_green", "#5d8f6a", .35, coat=.3); grey = mat("plastic_grey", "#b9bcbc", .5)
W, D, H = 1.200, .450, 1.800; PX, PY = W / 2 - .013, D / 2 - .013; Z = [.200, .640, 1.080, 1.520]
for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
    x, y = sx * PX, sy * PY
    cyl(f"post_{i+1}", .0125, H - .022, (x, y, .018), root, steel, 24, bev=.002); lathe(f"post_{i+1}_cap", [(0, 0), (.0135, 0), (.0135, .010), (.010, .014), (0, .015)], root, black, 24, loc=(x, y, H - .0045)); lathe(f"post_{i+1}_foot", [(0, 0), (.019, 0), (.019, .006), (.008, .010), (.008, .0185), (0, .0185)], root, steel, 24, loc=(x, y, 0))
for k, z in enumerate(Z):
    bm = bmesh.new()
    for dz, r in ((-.0040, .0040), (-.0320, .0035)): bm_tube(bm, [Vector((x, y, z + dz)) for x, y in rounded_rect(2 * PX, 2 * PY, .004, 2)], r, 10, closed=True)
    for s in (-1, 1):                                        # zigzag wire between the two edge wires
        n = 24; bm_tube(bm, [Vector((-PX + .016 + (2 * PX - .032) * i / n, s * PY, z + (-.0055 if i % 2 else -.0305))) for i in range(n + 1)], .0024, 8)
    from_bm(f"shelf_{k+1}_edge", bm, root, steel, smooth=60)
    bm = bmesh.new()
    for i in range(37): bm_cyl(bm, .0020, -PY + .0010, PY - .0010, 8, c=(-PX + .030 + (2 * PX - .060) * i / 36, 0, z - .0020), axis="y")
    from_bm(f"shelf_{k+1}_wires", bm, root, steel, smooth=60)
    bm = bmesh.new()
    for y in (-.110, 0, .110): bm_cyl(bm, .0030, -PX + .0010, PX - .0010, 10, c=(0, y, z - .0070), axis="x")
    from_bm(f"shelf_{k+1}_bars", bm, root, steel, smooth=60)
    bm = bmesh.new()
    for sx in (-1, 1):
        for sy in (-1, 1): bm_lathe(bm, [(.0127, -.034), (.0170, -.034), (.0155, .0), (.0127, .0), (.0127, -.034)], 20, (sx * PX, sy * PY, z))
    from_bm(f"shelf_{k+1}_sleeves", bm, root, black)
E = .0003
pile("sheets_1", .330, .360, .042, 7, -.375, 0, Z[1] + E, root, sheet, 1); pile("sheets_2", .330, .360, .042, 6, 0, .005, Z[1] + E, root, sheet, 2); pile("sheets_3", .330, .360, .042, 8, .375, 0, Z[1] + E, root, sheet, 3)
pile("towels_1", .300, .340, .056, 5, -.390, 0, Z[2] + E, root, white_t, 4); pile("towels_2", .300, .340, .056, 6, -.065, 0, Z[2] + E, root, white_t, 5)
# jugs of soap on the third shelf
def jug(n, x, y, z, m):
    rr = lambda w, d, r, zz, o=0: [Vector((x + xx + o, y + yy, z + zz)) for xx, yy in rounded_rect(w, d, r, 4)]
    loft(f"jug_{n}", [rr(.150, .092, .018, 0), rr(.156, .098, .020, .004), rr(.156, .098, .020, .160), rr(.146, .090, .020, .186), rr(.090, .066, .020, .214, -.026), rr(.046, .046, .0225, .226, -.040), rr(.046, .046, .0225, .240, -.040)], root, m, smooth=50)
    cyl(f"jug_{n}_cap", .0260, .034, (x - .040, y, z + .2404), root, black if m is wht else wht, 28, bev=.003)
    tube(f"jug_{n}_handle", smooth_path([(x + .004, y, z + .2130), (x + .030, y, z + .236), (x + .062, y, z + .226), (x + .076, y, z + .190), (x + .077, y, z + .140)], 6), .0095, root, m, 14)
    letters(f"jug_{n}_word", "SOAP", .024, root, wht if m is wht else mat("print_dark", "#20313d", .6), (x, y - .0499, z + .088))
    box(f"jug_{n}_label", (.110, .0008, .090), (x, y - .0494, z + .088), root, grey if m is not wht else blue, bevel=0)
for i, (x, y, m) in enumerate(((.205, -.050, blue), (.385, -.045, wht), (.210, .075, wht), (.390, .080, green))): jug(i + 1, x, y, Z[2] + E, m)
# baskets low, with rolled towels
def basket(n, x, z, m):
    w, d, h, t = .480, .340, .230, .003; rr = lambda ww, dd, zz, r=.040: [Vector((x + xx, yy, z + zz)) for xx, yy in rounded_rect(ww, dd, r, 6)]
    loft(f"basket_{n}", [rr(w - .062, d - .062, 0), rr(w - .050, d - .050, .004), rr(w - .010, d - .010, h - .012), rr(w + .010, d + .010, h - .010), rr(w + .010, d + .010, h), rr(w - .012, d - .012, h), rr(w - .016, d - .016, h - .014), rr(w - .056, d - .056, .008), rr(w - .066, d - .066, .0060)], root, m, smooth=35)
    bm = bmesh.new()
    for i in range(11):
        for j in range(4):
            xx = x - .155 + .031 * i; zz = z + .050 + .036 * j; y = (d - .050) / 2 + .020 * (zz - z - .004) / .214 + .0002
            for s in (-1, 1): bm_box(bm, (.019, .0016, .022), (xx, s * y, zz), bevel=0)
    from_bm(f"basket_{n}_slots", bm, root, black)
    bm = bmesh.new()
    for j, (zz, xs) in enumerate(((.050, (-.090, 0, .090)), (.1235, (-.135, -.045, .045, .135)), (.197, (-.180, -.090, 0, .090, .180)))):
        for i, xx in enumerate(xs): bm_cyl(bm, .043, -.135, .135, 24, c=(x + xx, 0, z + zz + (.0013 * ((3 * i + n) % 4) if j == 2 else 0)), bev=.010, axis="y")
    from_bm(f"basket_{n}_rolls", bm, root, white_t, smooth=60, uv=1.2)
basket(1, -.285, Z[0] + E, wht); basket(2, .285, Z[0] + E, blue)
# top shelf: boxes of soap powder and paper rolls
for i, (x, m, c) in enumerate(((-.480, blue, wht), (-.330, blue, wht), (-.180, green, wht))):
    box(f"powder_{i+1}", (.140, .200, .190), (x, -.030, Z[3] + E + .095), root, m, bevel=.002); box(f"powder_{i+1}_label", (.104, .0008, .080), (x, -.1306, Z[3] + E + .110), root, c, bevel=0); letters(f"powder_{i+1}_word", "POWDER", .019, root, mat("print_dark", "#20313d", .6), (x, -.1311, Z[3] + E + .110))
for i in range(6):
    x, y, z = .060 + .118 * (i % 3) + .059 * (i // 3) * 0, -.055 + .118 * (i // 3), Z[3] + E
    lathe(f"paper_roll_{i+1}", [(.020, 0), (.053, 0), (.055, .002), (.055, .098), (.053, .100), (.020, .100), (.020, 0)], root, sheet, 36, loc=(x, y, z), smooth=50)
pile("cloths", .160, .200, .022, 7, .470, 0, Z[3] + E, root, mat("fabric_cloth", "#8fb0c4", .95, normal="linen_n.jpg", nstr=.4), 6, 2)
finish(a, {
    "02_closeup_linen": dict(direction=(-.4, -1, .30), box=((-.58, -.22, .62), (.15, .1, 1.02)), lens=65),
    "03_closeup_soap": dict(direction=(.3, -1, .30), box=((.10, -.15, 1.06), (.50, .1, 1.36)), lens=65),
}, hero=(-.55, -1, .20))
