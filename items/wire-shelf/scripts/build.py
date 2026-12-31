"""Chrome wire shelves for a kitchen store, with four shelves of food boxes, jars, tins and stacked bowls. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
import food as F, random
a = args(); root = start("wire-shelf"); r = random.Random(11)
chrome = mat("metal_chrome", "#cfd2d4", .2, metal=1); black = mat("plastic_black", "#1f1f21", .5); clear = mat("box_clear", "#dfe8ea", .15, alpha=.30); lid = mat("lid_blue", "#3f7aa8", .5); china = mat("ceramic_white", "#f6f5f1", .1, coat=.5); steel = mat("steel_brushed", "#c3c6c8", .32, metal=1)
tin = [mat("tin_red", "#a63c2f", .35, metal=.3), mat("tin_gold", "#c8a45c", .3, metal=.9), mat("tin_green", "#5a7a45", .4, metal=.2)]; sack = mat("sack", "#cdb48c", .95, normal="linen_n.jpg", nstr=.8); food = [mat("dry_rice", "#efe6cf", .8, tex="food_skin.jpg"), mat("dry_lentil", "#b5622c", .8, tex="food_skin.jpg"), mat("dry_flour", "#f7f3e8", .9), mat("dry_bean", "#5c2e20", .7, tex="food_skin.jpg")]
W, D, H = 1.200, .460, 1.800; ZS = (.150, .620, 1.090, 1.560)
for i, (x, y) in enumerate(((-1, -D + .015), (1, -D + .015), (-1, -.015), (1, -.015))):
    x *= W / 2 - .015; cyl(f"post_{i + 1}", .0127, H - .020, (x, y, .020), root, chrome, 20, bev=.002); lathe(f"foot_{i + 1}", [(0, 0), (.019, 0), (.020, .004), (.014, .022), (0, .022)], root, black, 20, loc=(x, y, 0), smooth=35)
for k, z in enumerate(ZS):
    bm = bmesh.new()
    for y in (-D + .015, -.015):
        for h in (0, -.028): bm_box(bm, (W - .034, .006, .006), (0, y, z + h), bevel=.001, seg=1)
        for i in range(20): bm_box(bm, (.0036, .0036, .028), (-W / 2 + .05 + i * (W - .10) / 19, y, z - .014))
    for x in (-W / 2 + .015, W / 2 - .015):
        for h in (0, -.028): bm_box(bm, (.006, D - .034, .006), (x, -D / 2, z + h), bevel=.001, seg=1)
    for i in range(38): bm_box(bm, (.0036, D - .026, .0036), (-W / 2 + .03 + i * (W - .06) / 37, -D / 2, z + .0044))
    for x in (-W / 6, W / 6): bm_box(bm, (.005, D - .030, .005), (x, -D / 2, z - .003))
    from_bm(f"shelf_{k + 1}", bm, root, chrome, smooth=25)
    for i, (x, y) in enumerate(((-1, -D + .015), (1, -D + .015), (-1, -.015), (1, -.015))): lathe(f"shelf_{k + 1}_sleeve_{i + 1}", [(.0128, -.036), (.0190, -.036), (.0175, .008), (.0128, .008)], root, black, 20, loc=(x * (W / 2 - .015), y, z), smooth=35)
S = lambda k: ZS[k] + .0064
for i in range(4):                                          # clear boxes of dry food
    x, w, h = -.420 + .280 * i, .245, .24; m = food[i]
    loft(f"dry_food_{i + 1}", [[Vector((x + u, -.225 + v, z)) for u, v in rounded_rect(w - .014, .33 - .014, .02, 4)] for z in (S(1) + .004, S(1) + h * (.72 - .10 * (i % 3)))], root, m, smooth=40)
    loft(f"dry_box_{i + 1}", [[Vector((x + u, -.225 + v, z)) for u, v in rounded_rect(w - g, .33 - g, .022, 4)] for g, z in ((.008, S(1)), (0, S(1) + h))], root, clear, smooth=40); prism(f"dry_lid_{i + 1}", [(x + u, -.225 + v) for u, v in rounded_rect(w + .008, .338, .024, 5)], S(1) + h, S(1) + h + .016, root, lid if i % 2 else china, plane="xy", bevel=.003)
n = 0
for i in range(7):                                          # tins in two layers
    for j in range(2):
        for q in range(2 if i % 3 else 1): n += 1; lathe(f"tin_{n}", [(0, 0), (.050, 0), (.052, .003), (.050, .006), (.050, .114), (.052, .117), (.050, .120), (.047, .117), (0, .117)], root, tin[(i + q) % 3], 32, loc=(-.500 + .115 * i, -.330 + .125 * j, S(2) + .1202 * q), smooth=35)
for i in range(3): box(f"carton_{i + 1}", (.150, .330, .230 - .04 * i), (.350 + .160 * (i - .0), -.225, S(2) + .115 - .02 * i), root, sack if i != 1 else china, bevel=.003) if i < 2 else None
for i, (x, k) in enumerate(((-.470, 8), (-.270, 6), (-.070, 9))):  # stacks of bowls
    for q in range(k): lathe(f"bowl_{i + 1}_{q + 1}", [(0, 0), (.040, 0), (.043, .003), (.070, .030), (.088, .062), (.086, .063), (.068, .034), (.040, .008), (0, .008)], root, china, 36, loc=(x, -.225, S(3) + .0165 * q), smooth=50)
for i in range(2):                                          # nested steel pans
    for q in range(4): z = S(3) + .022 * q; lathe(f"pan_{i + 1}_{q + 1}", [(0, 0), (.105, 0), (.110, .004), (.120, .060), (.126, .062), (.126, .064), (.118, .062), (.107, .006), (0, .003)], root, steel, 48, loc=(.170 + .290 * i, -.225, z), smooth=40)
for i, x in enumerate((-.400, .000, .390)):                 # sacks below
    bm = bmesh.new(); F.blob(bm, (.370, .330, .300), (x, -.228, S(0) + .128), (0, 0, 8 * i), i + 4, .05, 2.2, 4, 0, flat=.86); F.blob(bm, (.120, .080, .070), (x, -.228, S(0) + .290), (0, 0, 20 * i), i, .22, 4, 3, 0); from_bm(f"sack_{i + 1}", bm, root, sack, smooth=70, uv=.25); tube(f"sack_{i + 1}_tie", [(x + .046 * math.cos(t), -.228 + .034 * math.sin(t), S(0) + .262) for t in (2 * math.pi * j / 24 for j in range(24))], .0050, root, tin[1], 8, closed=True)
finish(a, {"02_shelves": dict(direction=(-.4, -1, .2), box=((-.60, -.46, .60), (.30, 0, 1.40)), lens=55)}, hero=(-.55, -1, .25))
