"""Housekeeping cart: grey shelves with towels, sheets and paper, bottles on top, and a bag for used linen."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from linen import *
a = args()
root = start("housekeeping-cart")
steel = mat("metal_silver", "#cfcfce", .24, metal=1); body = mat("cart_grey", "#5d6266", .55); light = mat("plastic_white", "#eeeeea", .38, coat=.3); black = mat("plastic_black", "#1f2022", .5)
rubber = mat("rubber_grey", "#3e4042", .8); grey = mat("plastic_grey", "#c6c8c8", .5); canvas = mat("fabric_canvas", "#7e2f2a", .92, normal="linen_n.jpg", nstr=.35); towel = mat("fabric_towel", "#f4f2ec", .97, normal="velvet_n.jpg", nstr=.5, sheen=.4); sheet = mat("fabric_sheet", "#eef0ee", .95, normal="linen_n.jpg", nstr=.25, sheen=.3)
blue = mat("plastic_blue", "#2c5f86", .35, coat=.3); amber = mat("bottle_amber", "#8a4b1e", .15, alpha=.85, coat=.4); green = mat("plastic_green", "#5d8f6a", .35, coat=.3)
W, D = .860, .500; X0, X1 = -W / 2, W / 2; Z = [.165, .500, .800, 1.060]                  # shelves, the last one is the top tray
def caster(n, x, y, r=.050):
    cyl(f"caster_{n}_stem", .0070, .024, (x, y, 2 * r + .014), root, steel, 16)
    box(f"caster_{n}_top", (.044, .044, .006), (x, y, 2 * r + .016), root, steel, bevel=.001)
    for s in (-1, 1): prism(f"caster_{n}_fork_{'left' if s < 0 else 'right'}", [(-.018, 2 * r + .0132), (.020, 2 * r + .0132), (.034, r + .008), (.030, r - .010), (.018, r - .010)], s * .0150 - .0012, s * .0150 + .0012, root, steel, plane="yz", loc=(x, y, 0))
    cyl(f"caster_{n}_tyre", r, .022, (x - .011, y + .024, r), root, rubber, 36, bev=.004, axis="x"); cyl(f"caster_{n}_hub", r * .56, .0236, (x - .0118, y + .024, r), root, grey, 24, bev=.001, axis="x"); cyl(f"caster_{n}_axle", .0045, .040, (x - .020, y + .024, r), root, steel, 12, axis="x")

rr = lambda w, d, r, z, x=0, y=0: [Vector((x + xx, y + yy, z)) for xx, yy in rounded_rect(w, d, r, 5)]
for i, (x, y) in enumerate(((X0 + .060, -.190), (X1 - .060, -.190), (X0 + .060, .160), (X1 - .060, .160))): caster(i + 1, x, y, .062)
box("base", (W, D, .024), (0, 0, .1540), root, body, bevel=.004, seg=3)
for k, z in enumerate(Z[1:3]): box(f"shelf_{k+1}", (W - .0505, D - .030, .018), (0, -.0082, z - .0092), root, body, bevel=.002)
for s, n in ((-1, "left"), (1, "right")): box(f"end_{n}", (.025, D - .004, Z[3] - .1665), (s * (W / 2 - .0128), 0, (Z[3] + .1660) / 2), root, body, bevel=.004, seg=3)
box("back", (W - .0510, .012, Z[3] - .1670), (0, D / 2 - .016, (Z[3] + .1660) / 2), root, body, bevel=.001)
# top tray with a raised rim
loft("tray", [rr(W + .010, D + .010, .020, Z[3]), rr(W + .016, D + .016, .022, Z[3] + .004), rr(W + .016, D + .016, .022, Z[3] + .058), rr(W + .010, D + .010, .020, Z[3] + .062), rr(W - .004, D - .004, .016, Z[3] + .062), rr(W - .010, D - .010, .014, Z[3] + .058), rr(W - .010, D - .010, .014, Z[3] + .014), rr(W - .020, D - .020, .010, Z[3] + .010)], root, light, smooth=35)
TZ = Z[3] + .0103
box("tray_wall", (.008, D - .0110, .044), (.130, 0, TZ + .0215), root, light, bevel=.001)
# push bar on the right, bag on the left
tube("push_bar", smooth_path([(X1 - .001, -.180, .940), (X1 + .070, -.180, .960), (X1 + .100, -.160, .975), (X1 + .100, .160, .975), (X1 + .070, .180, .960), (X1 - .001, .180, .940)], 6), .0120, root, steel, 16)
bx = X0 - .165; r = .010
for s, n in ((-1, "front"), (1, "back")): tube(f"bag_arm_{n}", [(bx + .145, s * .110, .985), (X0 + .001, s * .110, .985)], .0085, root, steel, 14); box(f"bag_arm_{n}_plate", (.005, .040, .060), (X0 - .0027, s * .110, .985), root, steel, bevel=.001)
box("bag_shelf", (.310, .400, .016), (bx + .017, 0, .152), root, body, bevel=.003); 
def bag(z, w, d, c, wv=0):
    out = []
    for i in range(96):
        q = 2 * math.pi * i / 96; cx, sy = math.cos(q), math.sin(q); m = 5; k = (abs(cx) ** m + abs(sy) ** m) ** (-1 / m); f = 1 + wv * math.sin(9 * q + z * 6) + wv * .7 * math.sin(14 * q - z * 9)
        out.append(Vector((bx + w / 2 * cx * k * f, d / 2 * sy * k * f, z)))
    return out
tube("bag_ring", bag(.985, .290, .420, 0), r, root, steel, 16, closed=True)
hem = [(.985 + (r + .003) * math.sin(q), (r + .003) * math.cos(q)) for q in (math.radians(b) for b in range(0, 181, 30))]
R = [bag(.1610, .20, .30, 0), bag(.1650, .235, .345, 0), bag(.190, .255, .372, 0, .004), bag(.40, .272, .395, 0, .012), bag(.65, .270, .392, 0, .013), bag(.85, .266, .392, 0, .008), bag(.955, .262, .392, 0, .002)]
R += [bag(z, .290 - 2 * g, .420 - 2 * g, 0) for z, g in hem] + [bag(.915, .3170, .447, 0, .001), bag(.915, .3130, .443, 0, .001)] + [bag(z, .290 - 1.85 * g, .420 - 1.85 * g, 0) for z, g in hem[::-1]]
R += [bag(.955, .256, .386, 0, .002), bag(.85, .260, .386, 0, .008), bag(.80, .262, .386, 0, .010)]
loft("bag", R, root, canvas, smooth=60, uv=.12)
# linen on the shelves
E = .0003
pile("sheets_left", .300, .340, .040, 6, -.246, 0, .1662 + E, root, sheet, 1); pile("sheets_right", .300, .340, .040, 6, .070, 0, .1662 + E, root, sheet, 2)
pile("pillowcases", .150, .340, .024, 9, .313, 0, .1662 + E, root, sheet, 7, 2)
pile("bath_towels_left", .250, .330, .050, 5, -.270, 0, Z[1] + E, root, towel, 3); pile("bath_towels_middle", .250, .330, .050, 4, -.005, 0, Z[1] + E, root, towel, 4); pile("bath_towels_right", .250, .330, .050, 5, .262, 0, Z[1] + E, root, towel, 5)
pile("hand_towels", .200, .300, .034, 6, -.295, 0, Z[2] + E, root, towel, 6); pile("bath_mats", .190, .300, .030, 5, -.085, 0, Z[2] + E, root, towel, 8, 2)
for i in range(12):
    x, y, z = .085 + .112 * (i % 3), -.110 + .112 * ((i // 3) % 2), Z[2] + E + .1004 * (i // 6)
    lathe(f"paper_roll_{i+1}", [(.020, 0), (.051, 0), (.053, .002), (.053, .098), (.051, .100), (.020, .100), (.020, 0)], root, sheet, 32, loc=(x, y, z), smooth=50)
bm = bmesh.new()
for i in range(3):
    for j in range(7): bm_box(bm, (.030, .046, .016), (.000 + .036 * i, -.190 + .054 * j, TZ + .0082 + .0002), bevel=.002)
from_bm("wrapped_soaps", bm, root, sheet)
# the top: small bottles in rows on the left, spray bottles on the right
import random; random.seed(2)
for c, (m, x0) in enumerate(((amber, -.395), (light, -.260), (green, -.125))):
    bm, bc = bmesh.new(), bmesh.new()
    for i in range(3):
        for j in range(8):
            x, y = x0 + .036 * i, -.200 + .052 * j
            bm_lathe(bm, [(0, 0), (.0130, 0), (.0145, .0015), (.0145, .040), (.0110, .048), (.0060, .050), (0, .050)], 18, (x, y, TZ)); bm_cyl(bc, .0085, .0503, .0640, 16, c=(x, y, TZ), bev=.001)
    from_bm(f"small_bottles_{c+1}", bm, root, m, smooth=50); from_bm(f"small_bottles_{c+1}_caps", bc, root, black if m is not amber else light, smooth=40)
for i, (x, y, m, c) in enumerate(((.200, -.170, light, blue), (.310, -.175, blue, light), (.200, -.040, green, light), (.310, -.045, light, green))): bottle(f"spray_{i+1}", x, y, TZ, .040, .220, root, m, c, spray=True, label=grey)
pile("cleaning_cloths", .150, .150, .016, 8, .245, .145, TZ, root, mat("fabric_cloth", "#8fb0c4", .95, normal="linen_n.jpg", nstr=.4), 9, 2)
both_sides("bag")
finish(a, {
    "02_closeup_top": dict(direction=(-.3, -1, .65), box=((-.42, -.24, 1.06), (.40, .22, 1.32)), lens=65),
    "03_closeup_shelves": dict(direction=(-.35, -1, .15), box=((-.42, -.25, .48), (.40, 0, 1.03)), lens=65),
}, hero=(-.55, -1, .38))
