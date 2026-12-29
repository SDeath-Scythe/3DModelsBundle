"""Self service coffee machine: bean hopper, touch screen, coffee spout and drip tray. Stands on a counter."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
from lettering import letters
a = args()
root = start("coffee-machine")
black = mat("plastic_black", "#1b1c1e", .35, coat=.2)
matt = mat("plastic_dark", "#2a2c2f", .6)
steel = mat("metal_silver", "#cfcfce", .24, metal=1)
glass = mat("glass_black", "#0c0d0f", .08, coat=.5)
smoke = mat("glass_smoke", "#4a4542", .08, alpha=.14, double=True, coat=.4)
bean = mat("coffee_beans", "#3b2115", .4, coat=.3)
white = mat("print_white", "#f2f2f0", .5, emit="#f2f2f0", estr=.6)
cream = mat("print_coffee", "#c98f56", .5, emit="#c98f56", estr=.5)
china = mat("china_white", "#f7f5f0", .16, coat=.5)
coffee = mat("coffee", "#3a2012", .12, coat=.4)
W, D, H = .320, .460, .560; F = -D / 2
# body: a back block, a head that reaches forward over the cup space, and a foot with the drip tray
box("body_back", (W, .270, H - .012), (0, D / 2 - .135, .012 + (H - .012) / 2), root, black, bevel=.010, seg=4)
box("head", (W, .200, .235), (0, F + .105, H - .1175), root, black, bevel=.010, seg=4)
box("foot", (W, .205, .058), (0, F + .1025, .012 + .029), root, black, bevel=.008, seg=3)
for i, (x, y) in enumerate(((-.12, F + .05), (.12, F + .05), (-.12, D / 2 - .05), (.12, D / 2 - .05))): cyl(f"foot_{i+1}", .016, .0125, (x, y, 0), root, matt, 24, bev=.002)
box("bay_back", (.236, .004, .245), (0, D / 2 - .272, .195), root, matt, bevel=.0010)
for sx, s in ((-1, "left"), (1, "right")): box(f"trim_{s}", (.006, .006, .228), (sx * (W / 2 - .0135), F + .0040, H - .1175), root, steel, bevel=.002)
# touch screen with six drinks
box("screen", (.236, .008, .168), (0, F + .0030, H - .108), root, glass, bevel=.003, seg=3)
def cup_icon(x, z, k, m):
    bm = bmesh.new(); s = .0095 * k
    def q(pts): bm.faces.new([bm.verts.new((x + u * s, 0, z + v * s)) for u, v in pts])
    q([(-1, .7), (-.75, -.7), (.75, -.7), (1, .7)]); q([(-1.1, -.95), (1.1, -.95), (1.1, -.80), (-1.1, -.80)]); q([(1.02, .5), (1.45, .5), (1.45, -.25), (.88, -.25), (.92, -.05), (1.25, -.05), (1.25, .3), (.99, .3)])
    return bm
ZS = H - .108; YS = F - .0013
for i, t in enumerate(("Espresso", "Coffee", "Cappuccino", "Latte", "Hot milk", "Hot water")):
    x = ((i % 3) - 1) * .074; z = ZS + .034 - (i // 3) * .062
    o = from_bm(f"icon_{i+1}", cup_icon(x, z, 1.0, 0), root, cream if i < 4 else white, loc=(0, YS, 0))
    letters(f"word_{i+1}", t, .0088, root, white, (x, YS, z - .021))
letters("screen_title", "Choose your drink", .0098, root, white, (0, YS, ZS + .068))
# spout
box("spout_block", (.070, .070, .040), (0, F + .068, H - .2540), root, black, bevel=.006, seg=3)
for sx, s in ((-1, "left"), (1, "right")): lathe(f"spout_{s}", [(0, 0), (.0040, 0), (.0040, -.004), (.0062, -.004), (.0068, 0), (.0068, .020), (0, .020)], root, steel, 28, loc=(sx * .015, F + .052, H - .2885))
tube("water_spout", smooth_path([Vector((.066, F + .075, H - .234)), Vector((.066, F + .070, H - .262)), Vector((.066, F + .064, H - .280))], 6), .0045, root, steel, 14)
# drip tray with a grid
box("drip_tray", (.262, .168, .010), (0, F + .092, .0745), root, matt, bevel=.003)
bm = bmesh.new()
for i in range(17): bm_box(bm, (.0070, .146, .0030), (-.112 + i * .0140, F + .092, .0812), bevel=.0008, seg=1)
for y in (-.076, .076): bm_box(bm, (.244, .0080, .0030), (0, F + .092 + y, .0812), bevel=.0008, seg=1)
from_bm("drip_grid", bm, root, steel)
# cup under the spout
Z = .0830; C = (0, F + .052, Z)
lathe("cup", [(0, .0030), (.0205, .0030), (.0218, 0), (.0242, 0), (.0252, .0030), (.0305, .0090), (.0370, .0220), (.0410, .0400), (.0428, .0580), (.0420, .0592), (.0412, .0584), (.0392, .0400), (.0352, .0230), (.0288, .0105), (0, .0060)], root, china, 64, loc=C, smooth=60)
tube("cup_handle", smooth_path([Vector((.0412, 0, .0480)), Vector((.0530, 0, .0488)), Vector((.0610, 0, .0370)), Vector((.0530, 0, .0230)), Vector((.0340, 0, .0190))], 6), .0036, root, china, 12, loc=C)
lathe("cup_coffee", [(0, 0), (.0396, 0), (.0396, .0006), (0, .0006)], root, coffee, 48, loc=(C[0], C[1], Z + .0460))
# bean hopper with a lid that lifts
HZ = H + .0002; HY = .085
def rr(w, d, r, z): return [Vector((x, y, z)) for x, y in rounded_rect(w, d, r, 6)]
loft("hopper", [rr(.170, .170, .020, 0), rr(.180, .180, .024, .003), rr(.226, .206, .030, .088), rr(.226, .206, .030, .098), rr(.220, .200, .027, .098), rr(.220, .200, .027, .088), rr(.174, .174, .021, .005), rr(.164, .164, .017, .003)], root, smoke, closed=True, loc=(0, HY, HZ), smooth=40)
import random; random.seed(8)
from mathutils import Euler
loft("beans_heap", [rr(.160, .160, .016, .0030), rr(.172, .172, .020, .006), rr(.204, .188, .025, .060), rr(.190, .176, .025, .0640)], root, bean, loc=(0, HY, HZ), dome=.010, smooth=50)
one = []
def bean_at(bm, p, rot):
    vs = bmesh.ops.create_uvsphere(bm, u_segments=10, v_segments=6, radius=1)["verts"]
    M = rot.to_matrix()
    for v in vs:
        c = v.co; q = Vector((c.x * .0056, c.y * .0040, c.z * .0029)); q.z -= .0012 * math.exp(-(c.y / .22) ** 2) * (1 if c.z > 0 else 0); v.co = p + M @ q
bm = bmesh.new()
for i in range(760):
    x, y = random.uniform(-.094, .094), random.uniform(-.086, .086); k = (1 - (x / .102) ** 2) * (1 - (y / .094) ** 2)
    if max(0, abs(x) - .072) ** 2 + max(0, abs(y) - .064) ** 2 > .022 ** 2: continue
    bean_at(bm, Vector((x, y, .0655 + .0095 * k + random.uniform(-.001, .002))), Euler((random.uniform(-.7, .7), random.uniform(-.7, .7), random.uniform(0, 6.3))))
from_bm("beans", bm, root, bean, loc=(0, HY, HZ), smooth=70)
P = empty("hopper_lid", root, (0, HY + .103, HZ + .0985))
loft("lid_plate", [rr(.228, .208, .031, 0), rr(.232, .212, .033, .002), rr(.232, .212, .033, .008), rr(.224, .204, .030, .012)], root, black, loc=(0, -.103, 0), parent=P, smooth=40)
box("lid_grip", (.060, .012, .010), (0, -.198, .0150), root, steel, bevel=.003, parent=P)
box("power_button", (.020, .004, .008), (-.105, F + .0035, H - .216), root, steel, bevel=.0012)
bm = bmesh.new()
for i in range(9): bm_box(bm, (.200, .0020, .0050), (0, D / 2 + .0006, .320 + i * .0100), bevel=.0006, seg=1)
from_bm("vent", bm, root, matt)
box("cable_box", (.050, .012, .030), (.090, D / 2 + .004, .060), root, matt, bevel=.002)
finish(a, {
    "02_closeup_screen": dict(direction=(-.4, -1, .15), box=((-.17, -.25, .33), (.17, -.1, .57)), lens=70),
    "03_cup": dict(direction=(-.5, -1, .5), box=((-.13, -.24, .06), (.13, -.08, .30)), lens=70),
}, hero=(-.55, -1, .35))
