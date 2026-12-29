"""Buffet juice dispenser with two clear tanks, orange and hibiscus, on a steel stand with a drip tray."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
from lettering import letters
a = args()
root = start("juice-dispenser")
steel = mat("metal_silver", "#cfcfce", .22, metal=1)
clear = mat("glass_clear", "#f3f8f6", .05, alpha=.06, double=True, coat=.5)
black = mat("plastic_black", "#1b1c1e", .4)
orange = mat("juice_orange", "#ee8a12", .18, coat=.3)
red = mat("juice_red", "#8f1626", .14, coat=.3)
ice = mat("cooling_tube", "#e6eef0", .1, alpha=.35, double=True)
card = mat("card_white", "#f7f4ec", .8)
ink = mat("print_dark", "#33302c", .7)
def rr(w, d, r, z, n=6): return [Vector((x, y, z)) for x, y in rounded_rect(w, d, r, n)]
# stand: foot with drip tray, two posts, and a bed that carries the tanks
loft("base", [rr(.476, .376, .022, .010), rr(.480, .380, .024, .012), rr(.480, .380, .024, .034), rr(.474, .374, .021, .038)], root, steel, loc=(0, -.020, 0), smooth=35)
for i, (x, y) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))): cyl(f"foot_{i+1}", .015, .0105, (x * .200, y * .150 - .020, 0), root, black, 24, bev=.0015)
box("drip_pan", (.420, .110, .004), (0, -.142, .0398), root, black, bevel=.001)
bm = bmesh.new()
for i in range(29): bm_box(bm, (.0060, .096, .0030), (-.196 + i * .0140, -.142, .0436), bevel=.0008, seg=1)
for y in (-.050, .050): bm_box(bm, (.412, .0070, .0030), (0, -.142 + y, .0436), bevel=.0008, seg=1)
from_bm("drip_grid", bm, root, steel)
for sx, s in ((-1, "left"), (1, "right")): box(f"post_{s}", (.030, .060, .186), (sx * .195, .085, .0375 + .093), root, steel, bevel=.004, seg=3)
loft("bed", [rr(.476, .296, .022, .2230), rr(.480, .300, .024, .2250), rr(.480, .300, .024, .2390), rr(.474, .294, .021, .2430)], root, steel, loc=(0, .020, 0), smooth=35)
TZ = .2432; TW, TD, TH = .216, .250, .290
for sx, n, m, word in ((-1, "orange", orange, "ORANGE"), (1, "hibiscus", red, "HIBISCUS")):
    X = sx * .1195
    P = empty(f"tank_{n}", root, (X, .020, TZ))
    loft(f"tank_{n}_wall", [rr(TW - .006, TD - .006, .022, 0), rr(TW, TD, .025, .003), rr(TW, TD, .025, TH), rr(TW - .003, TD - .003, .0235, TH + .0015), rr(TW - .008, TD - .008, .021, TH), rr(TW - .008, TD - .008, .021, .009), rr(TW - .016, TD - .016, .017, .006)], root, clear, parent=P, smooth=40)
    f = TH * (.70 if sx < 0 else .56)
    loft(f"juice_{n}", [rr(TW - .018, TD - .018, .016, .0066), rr(TW - .010, TD - .010, .020, .0095), rr(TW - .010, TD - .010, .020, f - .001), rr(TW - .012, TD - .012, .019, f)], root, m, parent=P, smooth=40)
    lathe(f"cooling_tube_{n}", [(0, f + .0004), (.0290, f + .0004), (.0290, TH + .0010), (0, TH + .0010)], root, ice, 40, parent=P)
    L = empty(f"lid_{n}", root, (0, 0, TH + .0018), P)
    loft(f"lid_{n}_plate", [rr(TW + .004, TD + .004, .026, 0), rr(TW + .008, TD + .008, .028, .002), rr(TW + .008, TD + .008, .028, .011), rr(TW - .002, TD - .002, .024, .016), rr(.060, .060, .028, .0195)], root, steel, parent=L, smooth=40)
    lathe(f"lid_{n}_knob", [(0, .0190), (.0080, .0190), (.0070, .0260), (.0140, .0330), (.0148, .0380), (.0100, .0430), (0, .0440)], root, black, 36, parent=L, smooth=60)
    # tap: collar on the tank, a body, a spout and a lever to push
    y0 = -TD / 2
    lathe(f"tap_{n}_collar", [(0, -.0002), (.0190, -.0002), (.0200, .0010), (.0200, .0080), (.0180, .0100), (0, .0100)], root, black, 40, loc=(0, y0, .030), axis="y", parent=P)
    o = bpy.data.objects[f"tap_{n}_collar"]; o.rotation_euler = (math.pi, 0, 0)
    tube(f"tap_{n}_pipe", [Vector((0, y0 - .008, .030)), Vector((0, y0 - .058, .030))], .0085, root, steel, 24, parent=P)
    lathe(f"tap_{n}_body", [(0, -.0360), (.0065, -.0360), (.0085, -.0355), (.0090, -.0150), (.0135, -.0110), (.0140, .0130), (.0120, .0160), (0, .0160)], root, steel, 36, loc=(0, y0 - .058, .030), parent=P, smooth=45)
    V = empty(f"lever_{n}", root, (0, y0 - .058, .0445), P)
    loft(f"lever_{n}_arm", [[Vector((x, y - e * .020, .0038 + e * .052)) for x, y in rounded_rect(.0085 + .0075 * e, .0060, .0026, 4)] for e in (0, .25, .5, .75, .95, 1)], root, black, parent=V, smooth=50)
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=.0050); from_bm(f"lever_{n}_ball", bm, root, black, loc=(0, 0, .0010), parent=V, smooth=80)
    # its name on the front of the tank
    letters(f"word_{n}", word, .0125, root, ink, (X, -.1066, .3950)); box(f"sign_{n}", (.088, .0012, .0220), (X, -.1057, .3950), root, card, bevel=0)
finish(a, {
    "02_closeup_taps": dict(direction=(-.4, -1, .3), box=((-.23, -.21, .16), (.05, -.10, .36)), lens=70),
    "03_drip_tray": dict(direction=(-.4, -1, .7), box=((-.22, -.17, .02), (.10, -.02, .24)), lens=70),
}, hero=(-.45, -1, .35))
