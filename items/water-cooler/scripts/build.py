"""Water cooler: a white floor unit with a blue 19 litre bottle on top, a cold tap and a hot tap over a drip tray.
Front faces -Y. Each tap lever has its own pivot."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
W, D, H = .310, .320, .960                                 # cabinet
Z1, Z2 = .540, .800                                        # bottom and top of the tap bay
a = args()
root = start("water-cooler")
white = mat("plastic_white", "#f1f1ee", .38, coat=.2)
grey = mat("plastic_grey", "#c4c8cb", .45)
dark = mat("plastic_dark", "#3a3d41", .55)
blue = mat("plastic_blue", "#2a6fc0", .35)
red = mat("plastic_red", "#c0352e", .35)
bottle = mat("bottle_blue", "#6f9fe0", .08, alpha=.30, coat=.5)
water = mat("water_blue", "#4f86cf", .05, alpha=.42)
steel = mat("metal_silver", "#cfcfce", .3, metal=1)
glow_g = mat("light_green", "#5fe08a", .4, emit="#4fe07d", estr=1.5)
glow_r = mat("light_red", "#ff6a5c", .4, emit="#ff4a3a", estr=1.5)
F0 = .018
rr = lambda d, z, r=.030: [Vector((x, y, z)) for x, y in rounded_rect(W - 2 * d, D - 2 * d, max(r - d, .004), 7)]
def block(name, z0, z1, m, e=.003): loft(name, [rr(e, z0), rr(0, z0 + e), rr(0, z1 - e), rr(e, z1)], root, m, smooth=40)
block("cabinet", F0, Z1, white)
block("head", Z2, H - .012, white)
# cover on top, rising to the collar that holds the bottle
loft("top_cover", [rr(.004, H - .0116), rr(.002, H - .006), rr(.006, H + .004), rr(.016, H + .010)], root, white, smooth=60)
# tap bay: back and two sides in one piece, open at the front
o = [(x, y) for x, y in rounded_rect(W - .002, D - .002, .029, 7)]
hw, yi = W / 2 - .032, -.020
out = [p for p in o if p[1] > 0]                            # the two back corners, right then left
f_left = [p for p in o if p[1] < 0 and p[0] < -hw]; f_right = [p for p in o if p[1] < 0 and p[0] > hw]
yf = min(p[1] for p in f_right)
poly = out + f_left + [(-hw, yf), (-hw, yi), (hw, yi), (hw, yf)] + f_right
prism("tap_bay", poly, Z1 + .0006, Z2 - .0006, root, white, plane="xy", bevel=0, smooth=35)
box("bay_panel", (2 * hw - .012, .004, Z2 - Z1 - .026), (0, yi - .0021, (Z1 + Z2) / 2 + .006), root, grey, bevel=.0015)
# drip tray: a dark basin with a slotted grid
TY = (yf + yi) / 2 - .012; TW, TD = 2 * hw - .012, yi - yf + .012
box("drip_tray", (TW, TD, .014), (0, TY, Z1 + .0078), root, dark, bevel=.003)
bm = bmesh.new()
for i in range(11): bm_box(bm, (TW - .024, .0045, .003), (0, TY - TD / 2 + .016 + i * (TD - .032) / 10, Z1 + .0162), .0006, 1)
for x in (-TW / 2 + .010, 0, TW / 2 - .010): bm_box(bm, (.005, TD - .016, .0028), (x, TY, Z1 + .0161), .0004, 1)
from_bm("drip_grid", bm, root, grey)
# taps: a body from the bay's back, a spout down and a lever to press
for sx, s, m in ((-1, "cold", blue), (1, "hot", red)):
    x, zt = sx * .058, Z2 - .058
    cyl(f"tap_collar_{s}", .0165, -.006, (x, yi - .0040, zt), root, grey, 28, axis="y")
    cyl(f"tap_body_{s}", .0125, -.050, (x, yi - .0098, zt), root, white, 28, axis="y")
    lathe(f"tap_spout_{s}", [(0, -.040), (.0062, -.040), (.0062, -.0385), (.0095, -.036), (.0115, -.010), (.0125, 0), (.0125, .012), (.0105, .015), (0, .015)], root, white, 28, loc=(x, yi - .052, zt))
    cyl(f"tap_stem_{s}", .0050, .0095, (x, yi - .052, zt + .0140), root, white, 16)
    p = empty(f"tap_lever_{s}", root, (x, yi - .052, zt + .0210))
    pv = [(-.036, .006), (-.030, .0105), (.004, .0105), (.010, .006), (.010, -.0030), (-.010, -.0030), (-.030, .0015)]
    prism(f"tap_lever_{s}_paddle", pv, -.0105, .0105, root, m, plane="yz", bevel=.0016, parent=p)
    if s == "hot": box("child_catch", (.010, .010, .007), (0, -.0045, .0137), root, white, bevel=.0015, parent=p)   # stops small hands, moves with the lever
# head: a badge without a name, three small lights
box("front_panel", (W - .090, .003, .072), (0, -D / 2 - .0008, (Z2 + H) / 2 - .004), root, grey, bevel=.0014)
for i, m in enumerate((glow_g, glow_r, glow_g)): cyl(f"light_{i+1}", .0032, -.0016, (-.022 + .022 * i, -D / 2 - .0022, (Z2 + H) / 2 + .016), root, m, 16, axis="y")
for sx, m, s in ((-1, blue, "cold"), (1, red, "hot")): cyl(f"mark_{s}", .0075, -.0012, (sx * .058, -D / 2 - .0022, (Z2 + H) / 2 - .020), root, m, 24, axis="y")
# lower door, with a finger pull cut out of its top edge
pw, pz0, pz1 = W / 2 - .028, F0 + .027, Z1 - .043
prism("lower_panel", [(-pw, pz0), (pw, pz0), (pw, pz1), (.052, pz1), (.045, pz1 - .018), (-.045, pz1 - .018), (-.052, pz1), (-pw, pz1)], -D / 2 - .0090, -D / 2 + .0006, root, white, bevel=.0022)
box("finger_pull", (.100, .0012, .0190), (0, -D / 2 - .0004, pz1 - .0088), root, dark, bevel=.0004)
for i, (x, y) in enumerate(((-.115, -.12), (.115, -.12), (-.115, .12), (.115, .12))): lathe(f"foot_{i+1}", [(0, 0), (.017, 0), (.018, .003), (.015, .0184), (0, .0184)], root, dark, 24, loc=(x, y, 0))
# back: cooling grid
bm = bmesh.new(); yb = D / 2 + .010
for i in range(18): bm_tube(bm, [(-.115, yb, .120 + i * .024), (.115, yb, .120 + i * .024)], .0018, 6)
for x in (-.108, -.036, .036, .108): bm_tube(bm, [(x, yb + .0024, .108), (x, yb + .0024, .542)], .0014, 6)
from_bm("cooling_grid", bm, root, dark, smooth=60)
for i, (x, z) in enumerate(((-.108, .115), (.108, .115), (-.108, .535), (.108, .535))): cyl(f"grid_post_{i+1}", .004, .0135, (x, D / 2 - .0006, z), root, dark, 12, axis="y")
# bottle, upside down: neck in the collar, shoulders, three ribs, flat base on top
C = H + .0095
loft("collar", [[Vector((r * math.cos(t), r * math.sin(t), z)) for t in [2 * math.pi * i / 56 for i in range(56)]] for r, z in ((.060, C), (.114, C), (.117, C + .003), (.117, C + .018), (.114, C + .024), (.110, C + .0262), (.106, C + .0255), (.085, C + .012), (.060, C + .003))], root, grey, closed=True, smooth=40)
cyl("bottle_seat", .050, .0012, (0, 0, C - .0004), root, dark, 40)
R = .1350; B = C - .0105                                   # the bottle rests in the collar, its neck goes down into the unit
pr = [(0, B - .040), (.0265, B - .040), (.0280, B - .0385), (.0280, B - .004), (.034, B), (.040, B + .010), (.074, B + .018), (.104, B + .034), (.124, B + .060), (R - .002, B + .092), (R, B + .108)]
for z in (.150, .235, .320): pr += [(R, B + z - .024), (R - .003, B + z - .017), (R - .0085, B + z - .008), (R - .0085, B + z + .008), (R - .003, B + z + .017), (R, B + z + .024)]
pr += [(R, B + .388), (R - .004, B + .402), (R - .014, B + .411), (R - .030, B + .413), (R - .046, B + .407), (.030, B + .400), (0, B + .399)]
lathe("bottle", pr, root, bottle, 64, smooth=60)
LV = B + .285                                               # water level
g = .0042; wp = [(0, B + .001)] + [(max(r - g, 0), z + (g if z < B + .06 else 0)) for r, z in pr[4:] if z < LV and r > .001]
rl = R - g
lathe("water", wp + [(rl, LV), (0, LV)], root, water, 64, smooth=60)
finish(a, {
    "02_closeup_taps": dict(direction=(-.45, -1, .30), box=((-.155, -.17, .53), (.155, 0, .90)), lens=65),
    "03_bottle": dict(direction=(-.6, -1, .25), box=((-.15, -.15, .93), (.15, .15, 1.38)), lens=60),
}, hero=(-.6, -1, .35))
