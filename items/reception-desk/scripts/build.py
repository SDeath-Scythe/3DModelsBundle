"""Hotel reception desk: vertical warm wood panels with dark seams, stone work top and a raised stone counter. Guests stand at the front (-Y)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, D = 3.00, .80
H_WORK, H_TOP = .76, 1.12              # staff side work top, raised guest counter
PANEL = .30                            # panel pitch
KICK = .08

a = args()
root = start("reception-desk")
teak = mat("wood_orange", "#e2cdbb", .40, tex="wood_orange.jpg", normal="wood_orange_n.jpg", nstr=.3)
seam = mat("seam_dark", "#1c1613", .7)
stone = mat("stone_top", "#d9d3c8", .22, tex="marble_cream.jpg", coat=.3)
inner = mat("laminate_inside", "#8b7f74", .6)
kick = mat("metal_kick", "#6d6a66", .35, metal=1)

FT = .040                               # front build-up
def shift(o, k):
    for l in o.data.uv_layers[0].data: l.uv.x += .237 * k; l.uv.y += .41 * k
# carcass behind the panels
box("front_core", (W - .044, FT - .018, H_TOP - KICK - .034), (0, -D / 2 + .018 + (FT - .018) / 2 + .0005, KICK + (H_TOP - KICK - .034) / 2), root, seam, bevel=0)
n = round(W / PANEL)
for i in range(n):
    o = box(f"front_panel_{i+1}", (PANEL - .006, .018, H_TOP - KICK - .036), (-W / 2 + PANEL * (i + .5), -D / 2 + .009, KICK + (H_TOP - KICK - .036) / 2 + .001), root, teak, bevel=.0012, grain="z"); shift(o, i)
for sx, s in ((-1, "left"), (1, "right")):
    box(f"side_core_{s}", (.022, D - .060, H_TOP - KICK - .034), (sx * (W / 2 - .0295), .018, KICK + (H_TOP - KICK - .034) / 2), root, seam, bevel=0)
    for k in range(2):
        w = (D - .024) / 2
        o = box(f"side_panel_{s}_{k+1}", (.018, w - .006, H_TOP - KICK - .036), (sx * (W / 2 - .0092), -D / 2 + .021 + w * (k + .5), KICK + (H_TOP - KICK - .036) / 2 + .001), root, teak, bevel=.0012, grain="z"); shift(o, 3 + k + sx)
box("kick_front", (W - .10, .012, KICK), (0, -D / 2 + .0503, KICK / 2), root, kick, bevel=.001)
for sx, s in ((-1, "left"), (1, "right")): box(f"kick_{s}", (.012, D - .0965, KICK - .0006), (sx * (W / 2 - .056), .0085, KICK / 2), root, kick, bevel=.001)
# stone: raised counter in front, lower work top behind
box("counter_top", (W + .04, .34, .034), (0, -D / 2 - .020 + .17, H_TOP - .017), root, stone, bevel=.004, seg=3, uv=1.6)
box("counter_back", (W - .084, .018, H_TOP - H_WORK - .037), (0, -D / 2 + .295, (H_TOP + H_WORK) / 2 - .0165), root, teak, bevel=.0012, grain="x")
box("work_top", (W - .084, D - .305 - .002, .030), (0, -D / 2 + .305 + (D - .305) / 2, H_WORK - .015), root, stone, bevel=.003, seg=2, uv=1.6)
for sx, s in ((-1, "left"), (1, "right")): box(f"side_cap_{s}", (.040, D - .322, .020), (sx * (W / 2 - .0215), .160, H_TOP - .0335), root, stone, bevel=.003, uv=1.6)
# staff side: two drawer pedestals and a shelf between them
def pedestal(x, s):
    w, d, y0 = .44, .46, -D / 2 + .312
    box(f"pedestal_{s}", (w, d - .022, H_WORK - .032 - .06), (x, y0 + (d - .022) / 2, .06 + (H_WORK - .092) / 2), root, inner, bevel=.0015)
    zs = [.063, .063 + .300, .063 + .300 + .182, H_WORK - .036]
    for i in range(3):
        h = zs[i + 1] - zs[i] - .003
        box(f"pedestal_{s}_drawer_{i+1}", (w - .004, .018, h), (x, y0 + d - .022 + .0095, zs[i] + h / 2), root, teak, bevel=.0012, grain="x")
        box(f"pedestal_{s}_pull_{i+1}", (.12, .010, .010), (x, y0 + d + .0020, zs[i] + h - .030), root, kick, bevel=.002)
    box(f"pedestal_{s}_plinth", (w - .03, d - .06, .0595), (x, y0 + (d - .04) / 2, .0300), root, seam, bevel=0)
pedestal(-W / 2 + .29, "left"); pedestal(W / 2 - .29, "right")
box("shelf", (W - 1.104, .18, .022), (0, -D / 2 + .306 + .09, .42), root, inner, bevel=.0015)
for sx, s in ((-1, "left"), (1, "right")): box(f"shelf_support_{s}", (.022, .30, H_WORK - .032), (sx * (W / 2 - .562), -D / 2 + .306 + .15, (H_WORK - .032) / 2), root, inner, bevel=.0015)

finish(a, {
    "02_closeup_counter": dict(direction=(-.8, -1, .45), box=((-1.52, -.42, .7), (-.7, -.1, 1.13)), lens=65),
    "03_staff_side": dict(direction=(.45, 1, .5), box=((-1.5, -.1, 0), (1.5, .4, 1.12)), lens=50),
}, hero=(-.5, -1, .32))
