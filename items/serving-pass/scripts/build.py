"""Counter where the cooks hand over the plates: a warm cupboard below, a shelf above with two heat lamps and a rail with order slips. The doors slide. The cooks stand at +Y, the waiters at -Y; the middle is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
import food as F, random
a = args(); root = start("serving-pass"); r = random.Random(6)
steel = mat("steel_brushed", "#c3c6c8", .32, metal=1); dark = mat("metal_dark", "#3a3b3d", .4, metal=.9); black = mat("plastic_black", "#1f1f21", .5); lamp = mat("lamp_warm", "#ffd9a0", .3, emit="#ffb765", estr=3); copper = mat("metal_copper", "#b87445", .25, metal=1); paper = mat("paper_white", "#efece4", .75); ink = mat("ink", "#44484c", .8); china = mat("ceramic_white", "#f6f5f1", .1, coat=.5)
W, D, H = 1.800, .600, .900
for n, b_, c_ in (("front", (W - .010, .012, .620), (0, -.249, .460)), ("left", (.012, D - .070, .620), (-W / 2 + .011, .010, .460)), ("right", (.012, D - .070, .620), (W / 2 - .011, .010, .460)), ("floor", (W - .034, D - .082, .012), (0, .016, .174)), ("roof", (W - .034, D - .082, .012), (0, .016, .764)), ("inner_shelf", (W - .034, D - .130, .012), (0, -.008, .460))): box(f"body_{n}", b_, c_, root, steel, bevel=.002)
box("base", (W - .080, D - .140, .110), (0, .010, .095), root, dark, bevel=.002); box("top", (W, D, .045), (0, 0, H - .0225), root, steel, bevel=.005, seg=3); box("under_top", (W - .030, D - .060, .090), (0, 0, .815), root, steel, bevel=.002)
for i, (x, y) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))): cyl(f"foot_{i + 1}", .024, .042, (x * (W / 2 - .10), y * .16 + .01, 0), root, black, 20)
for y, n in ((.2775, "a"), (.2840, "b")):                    # sliding doors on the cooks' side
    s = -1 if n == "a" else 1; d = empty(f"door_{n}", root, (s * .436, y, .460)); box(f"door_{n}_panel", (.900, .0055, .590), (0, 0, 0), root, steel, bevel=.0012, parent=d); prism(f"door_{n}_grip", rounded_rect(.024, .130, .010, 5, (s * .400, .030)), .0026, .0034, root, black, bevel=.0002, parent=d)
for z in (.160, .762): box(f"door_track_{int(z * 1000)}", (W - .014, .022, .016), (0, .2800, z), root, dark, bevel=.002)
for s, n in ((-1, "left"), (1, "right")):
    for y in (-.150, .150): rod(f"post_{n}_{'ab'[y > 0]}", .0140, .470, (s * (W / 2 - .060), y, H + .234), root, steel, 20)
box("shelf", (W, .400, .028), (0, 0, H + .480), root, steel, bevel=.004, seg=3)
rod("lamp_rail", .0090, W - .100, (0, 0, H + .455), root, steel, 16, axis="x")
for i, x in enumerate((-.420, .420)):
    rod(f"lamp_{i + 1}_stem", .0060, .070, (x, 0, H + .425), root, steel, 14); lathe(f"lamp_{i + 1}_shade", [(.012, .395), (.022, .395), (.030, .380), (.050, .345), (.098, .285), (.100, .280), (.097, .2795), (.047, .341), (.026, .376), (.012, .380)], root, copper, 56, loc=(x, 0, H), smooth=50); lathe(f"lamp_{i + 1}_bulb", [(0, .280), (.030, .284), (.040, .300), (.034, .330), (.018, .352), (0, .356)], root, lamp, 32, loc=(x, 0, H), smooth=60)
box("slip_rail", (.900, .016, .030), (0, .204, H + .470), root, steel, bevel=.003)
for i in range(6):
    x = -.380 + .135 * i + r.uniform(-.01, .01); h = r.choice((.120, .150, .170)); box(f"slip_{i + 1}", (.074, .0006, h), (x, .2130, H + .462 - h / 2), root, paper, bevel=0); bm = bmesh.new()
    for q in range(int(h / .016) - 1): w_ = r.uniform(.030, .058); bm_box(bm, (w_, .0002, .0038), (x + .029 - w_ / 2, .2135, H + .446 - .015 * q))
    from_bm(f"slip_{i + 1}_lines", bm, root, ink)
for i, x in enumerate((-.700, -.440, .440, .700)):
    for q in range(6 if i in (0, 3) else 9): lathe(f"plate_{i + 1}_{q + 1}", [(0, .0030), (.078, .0030), (.080, 0), (.086, 0), (.092, .006), (.119, .013), (.120, .0145), (.118, .0155), (.090, .0090), (.080, .0055), (0, .0055)], root, china, 48, loc=(x, 0, H + .4942 + .0062 * q), smooth=50)
finish(a, {"02_heat_lamps": dict(direction=(.4, 1, .1), box=((-.60, -.15, .90), (.60, .22, 1.50)), lens=55)}, hero=(-.45, 1, .35))
