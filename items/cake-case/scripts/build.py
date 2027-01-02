"""A cake case: a glass box with two glass shelves and a warm light on a white base, sliding glass doors for the staff, and cakes, tarts and croissants inside."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("cake-case")
rnd = random.Random(3); W, D, H, B = 1.20, .65, 1.25, .50; m, k, g, w = paint("#ece6da"), steel(), sheer(.045), white(); gc = mat("glass_cup", "#c9d6d6", .03, alpha=.10); lit = glow("#ffe2b8", 4)
box("base", (W, D, B - .0904), (0, 0, .090 + (B - .0904) / 2), root, m, bevel=.004); box("foot", (W - .060, D - .060, .0898), (0, 0, .0449), root, mat("foot_dark", "#4b4742", .7), bevel=0)
box("floor_plate", (W, D, .020), (0, 0, B + .0100), root, mat("stone_grey", "#d9d4ca", .35, tex="marble_cream.jpg"), bevel=.002)
z0, z1 = B + .0202, H - .0302; h = z1 - z0; t = .008
box("glass_front", (W - .004, t, h), (0, -D / 2 + .006, z0 + h / 2), root, g, bevel=.001)
for s, n in ((-1, "left"), (1, "right")): box(f"glass_{n}", (t, D - .0300, h), (s * (W / 2 - .006), .0050, z0 + h / 2), root, g, bevel=.001); box(f"back_post_{n}", (.0260, .0160, h), (s * (W / 2 - .0235), D / 2 - .018, z0 + h / 2), root, k, bevel=.001)
box("lid", (W, D, .030), (0, 0, H - .0150), root, m, bevel=.004); box("light", (W - .10, .020, .010), (0, -D / 2 + .050, H - .0353), root, lit, bevel=.002)
for s, n in ((-1, "left"), (1, "right")):
    y = D / 2 - (.030 if s < 0 else .0455); P = empty(f"door_{n}", root, (0, y, 0)); wd = .575; x = s * (W / 2 - .0375 - wd / 2)
    box(f"door_glass_{n}", (wd, .006, h - .034), (x, 0, z0 + h / 2), root, g, bevel=.001, parent=P); box(f"door_grip_{n}", (.018, .0110, .160), (x + s * (wd / 2 - .016), 0, z0 + h / 2), root, k, bevel=.002, parent=P)
box("door_rail_low", (W - .0740, .032, .0160), (0, D / 2 - .0378, z0 + .0081), root, k, bevel=.001); box("door_rail_high", (W - .0740, .032, .0160), (0, D / 2 - .0378, z1 - .0081), root, k, bevel=.001)
Z = [z0 + .0001, z0 + .245, z0 + .470]
for i, z in enumerate(Z[1:]):
    box(f"shelf_{i+1}", (W - .0300, .400 - .05 * i, .008), (0, -.055 - .02 * i, z - .0042), root, g, bevel=.001); box(f"shelf_light_{i+1}", (W - .08, .010, .006), (0, -.235, z - .0116), root, lit, bevel=.001)
    for s, n in ((-1, "left"), (1, "right")): box(f"shelf_rest_{i+1}_{n}", (.0100, .300, .010), (s * (W / 2 - .0162), -.055 - .02 * i, z - .0136), root, k, bevel=.001)
import food
cr, so, ch, be, ly = mat("cake_cream", "#f6ecd8", .6, sheen=.1), mat("cake_sponge", "#d9a866", .9, normal="boucle_n.jpg", nstr=.5), mat("cake_chocolate", "#4a2a1b", .35), mat("cake_berry", "#a8324a", .35), mat("cake_crust", "#c07c36", .55)
def plate(n, x, y, z, r=.120): lathe(f"plate_{n}", [(0, .004), (r - .012, .004), (r, .010), (r, .014), (r - .014, .0085), (0, .0085), ], root, w, 48, (x, y, z)); return z + .0087
def cake(n, x, y, z, r, hs, mats, cut=0, dot=None):
    """A layer cake; cut takes one slice out so the layers show."""
    z = plate(n, x, y, z); a1 = 2 * math.pi * (1 - cut); k_ = 40
    for i, (h_, m_) in enumerate(zip(hs, mats)):
        q = r - (.002 if i % 2 else 0); O = [(q * math.cos(a1 * j / k_ - 1.2), q * math.sin(a1 * j / k_ - 1.2)) for j in range(k_ + (1 if cut else 0))] + ([(0, 0)] if cut else []); top(f"{n}_layer_{i+1}", [(x + p, y + q_) for p, q_ in O], z, z + h_ - .0003, root, m_, bevel=.0025 if i == len(hs) - 1 else 0); z += h_
    if dot:
        bm = bmesh.new(); d = 12
        for j in range(d):
            e = a1 * (j + .5) / d - 1.2; b = bmesh.new(); bmesh.ops.create_uvsphere(b, u_segments=12, v_segments=8, radius=.0105); bm_join(bm, b, Matrix.Translation((x + (r - .018) * math.cos(e), y + (r - .018) * math.sin(e), z + .0070)))
        from_bm(f"{n}_berries", bm, root, dot, smooth=180)
cake("cream_cake", -.36, -.05, Z[0], .100, (.024, .008, .024, .008, .024, .010), (so, cr, so, cr, so, cr), .14, be)
cake("chocolate_cake", 0, -.05, Z[0], .100, (.030, .007, .030, .011), (ch, cr, ch, ch), .14, cr)
cake("berry_cake", .36, -.05, Z[0], .100, (.014, .046, .008), (so, cr, be), .14, be)
def croissant(n, x, y, z, a_, s=1.0):
    """Seven rolls of dough, thick in the middle and thin at the two bent ends."""
    R = []
    for i in range(57):
        u = i / 56 * 2 - 1; th = u * 1.6; r = (.029 * (1 - abs(u) ** 1.9) ** 1.0 + .0035) * (1 - .16 * abs(math.sin(math.pi * 3.5 * (u + 1)))  ** 6); c_ = Vector((.052 * math.sin(th), .052 * (1 - math.cos(th)) - .020, 0)); d = Vector((math.cos(th), math.sin(th), 0)); nn = Vector((-d.y, d.x, 0))
        R.append([tuple(Matrix.Translation((x, y, z + .024 * s)) @ Matrix.Rotation(a_, 4, "Z") @ ((c_ + nn * r * math.cos(t) + Vector((0, 0, max(-.0238, r * .92 * math.sin(t))))) * s)) for t in [2 * math.pi * j / 14 for j in range(14)]])
    loft(n, R, root, ly, smooth=60, uv=.12)
box("tray_croissants", (.46, .230, .010), (-.32, -.070, Z[1] + .0052), root, oak(), bevel=.003)
for i, (x, y) in enumerate(((-.47, -.12), (-.33, -.12), (-.19, -.12), (-.45, -.02), (-.31, -.02), (-.17, -.02))): croissant(f"croissant_{i+1}", x, y, Z[1] + .0104, math.pi + rnd.uniform(-.45, .45), .84)
def tart(n, x, y, z, m_, dots):
    lathe(f"{n}_shell", [(0, 0), (.030, 0), (.040, .020), (.0365, .020), (.0300, .006), (0, .006)], root, ly, 28, (x, y, z), smooth=50, uv=.1); lathe(f"{n}_filling", [(0, .0062), (.0296, .0062), (.0355, .0172), (.020, .0205), (0, .0210)], root, m_, 28, (x, y, z))
    bm = bmesh.new()
    for j in range(dots): b = bmesh.new(); e = 2 * math.pi * j / max(dots - 1, 1); q = .019 if j else 0; bmesh.ops.create_uvsphere(b, u_segments=10, v_segments=7, radius=.0085); bm_join(bm, b, Matrix.Translation((x + q * math.cos(e), y + q * math.sin(e), z + .0255)))
    from_bm(f"{n}_fruit", bm, root, be if m_ is cr else cr, smooth=180)
pl = box("tray_tarts", (.42, .220, .008), (.30, -.070, Z[1] + .0042), root, w, bevel=.003)
for i in range(8): tart(f"tart_{i+1}", .145 + .103 * (i % 4), -.122 + .102 * (i // 4), Z[1] + .0084, cr if i // 4 == 0 else ch, 6)
for i, x in enumerate((-.34, 0, .34)):
    for j in range(3):
        xx, y = x + (j - 1) * .095, -.075; z = Z[2] + .0002; mm = (ch, so, be)[i]
        lathe(f"glass_cup_{i+1}_{j+1}", [(0, 0), (.026, 0), (.034, .070), (.0325, .070), (.0248, .003), (0, .003)], root, gc, 24, (xx, y, z)); lathe(f"dessert_{i+1}_{j+1}", [(0, .0032), (.0246, .0032), (.0285, .0340), (0, .0340)], root, mm, 24, (xx, y, z)); lathe(f"dessert_cream_{i+1}_{j+1}", [(0, .0342), (.0284, .0342), (.0312, .0580), (.024, .067), (.012, .076), (0, .080)], root, cr, 24, (xx, y, z))
finish(a, {"02_closeup_cakes": dict(direction=(-.2, -1, .15), box=((-.50, -.2, .52), (.20, .1, .95)), lens=55),
           "03_door_open": dict(direction=(.5, 1, .3), box=((-.6, .1, .5), (.6, .33, 1.25)), lens=50, pose=(0,))}, hero=(-.55, -1, .35))
