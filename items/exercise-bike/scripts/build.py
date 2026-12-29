"""Upright gym bike: white body, black saddle, pedals that turn. The handlebar is at the front."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

a = args()
root = start("exercise-bike")
white = mat("body_white", "#dfe1e2", .32, coat=.3)
silver = mat("metal_silver", "#a9acb0", .34, metal=.85)
black = mat("plastic_black", "#1d1e21", .48)
foam = mat("grip_black", "#141416", .78)
seatm = mat("saddle_black", "#18181a", .62, normal="paint_n.jpg", nstr=.3)
red = mat("accent_red", "#c9342b", .4)
screen = mat("screen", "#33423c", .15, coat=.4)
# base
for n, y in (("front", -.46), ("back", .44)):
    cyl(f"foot_bar_{n}", .030, .44, (-.22, y, .0405), root, silver, 28, axis="x")
    for sx, s in ((-1, "left"), (1, "right")): cyl(f"foot_cap_{n}_{s}", .040, .045, (sx * .222 - .0225, y, .0405), root, black, 28, bev=.006, axis="x")
prism("base_beam", [(-.445, .030), (.425, .030), (.425, .078), (-.445, .078)], -.026, .026, root, silver, plane="yz", bevel=.004)
# body: shell seen from the side, rounded
side = [(-.36, .075), (.20, .075), (.27, .16), (.275, .30), (.235, .50), (.17, .585), (.11, .58), (-.005, .485), (-.10, .46), (-.20, .52), (-.27, .56), (-.335, .55), (-.40, .40), (-.415, .22)]
sm = [Vector((p.x, p.y, 0)) for p in smooth_path([Vector((y, z, 0)) for y, z in side], 5, closed=True)]
def shell(x, k):
    c = Vector((-.07, .31, 0)); return [Vector((x, c.x + (p.x - c.x) * k, c.y + (p.y - c.y) * k)) for p in sm]
loft("body", [shell(-.074, .90), shell(-.066, .965), shell(-.050, .995), shell(0, 1.0), shell(.050, .995), shell(.066, .965), shell(.074, .90)], root, white, smooth=55)
for sx, s in ((-1, "left"), (1, "right")):
    lathe(f"flywheel_cover_{s}", [(0, 0), (.150, 0), (.150, .006), (.138, .012), (.05, .015), (0, .015)][::1], root, black, 48, loc=(sx * .0725, -.16, .29), rot=(0, math.radians(90 * sx), 0))
    # red swoosh lying on the shell
    arc = [(.195 - .20 * t, .165 + .27 * t ** 1.6, .003 + .011 * math.sin(math.pi * min(1, .06 + t * .94))) for t in [i / 16 for i in range(17)]]
    poly = [(y + w * .5, z + w) for y, z, w in arc] + [(y - w * .5, z - w) for y, z, w in arc[::-1]]
    prism(f"stripe_{s}", poly, sx * .0735, sx * .0752, root, red, plane="yz")
# cranks and pedals
k = empty("cranks", root, (0, .02, .285))
cyl("crank_axle", .013, .196, (-.098, 0, 0), root, silver, 20, axis="x", parent=k)
for sx, s, d in ((-1, "left", 1), (1, "right", -1)):
    A = math.radians(28); dy, dz = -math.cos(A) * d, math.sin(A) * d
    v = Vector((0, dy, dz)); u = Vector((0, -dz, dy)); x = sx * .104
    lathe(f"crank_hub_{s}", [(0, -.007), (.026, -.007), (.026, .007), (0, .007)], root, black, 28, loc=(x, 0, 0), axis="x", parent=k)
    loft(f"crank_arm_{s}", [[v * t + u * p + Vector((x + q, 0, 0)) for q, p in rounded_rect(.012, w, .004, 3)] for t, w in ((.012, .032), (.165, .024))], root, silver, soft_end=.003, smooth=40, parent=k)
    p = v * .150
    cyl(f"pedal_pin_{s}", .007, .10, (min(x, x + sx * .10) + sx * .002, p.y, p.z), root, silver, 14, axis="x", parent=k)
    box(f"pedal_{s}", (.088, .092, .022), (sx * .160, p.y, p.z), root, black, bevel=.005, parent=k)
    st = [Vector((sx * .160, p.y - .046, p.z)), Vector((sx * .160, p.y - .048, p.z + .040)), Vector((sx * .160, p.y, p.z + .062)), Vector((sx * .160, p.y + .048, p.z + .040)), Vector((sx * .160, p.y + .046, p.z))]
    q = smooth_path(st, 6); loft(f"pedal_strap_{s}", [[c + Vector((e, 0, 0)) + (c - p).normalized() * o for e, o in ((-.013, 0), (.013, 0), (.013, .0025), (-.013, .0025))] for c in q], root, foam, smooth=50, parent=k)
# saddle
prism("seat_post_sleeve", [(x, y + .135) for x, y in rounded_rect(.062, .062, .008, 4)], .560, .640, root, black, plane="xy", bevel=.003)
prism("seat_post", [(x, y + .135) for x, y in rounded_rect(.044, .044, .006, 4)], .600, .835, root, silver, plane="xy", bevel=.002)
cyl("seat_knob", .020, .045, (.030, .135, .610), root, black, 20, bev=.004, axis="x")
prism("seat_slide", [(y, z) for y, z in ((.04, .830), (.25, .830), (.25, .884), (.04, .884))], -.022, .022, root, silver, plane="yz", bevel=.003)
def sd(y, w, z, h): return [Vector((x, y, z + q)) for x, q in rounded_rect(w, h, min(w, h) * .47, 7)]
loft("saddle", [sd(-.075, .030, .897, .030), sd(-.055, .050, .901, .050), sd(.02, .068, .903, .062), sd(.09, .120, .905, .070), sd(.15, .200, .910, .078), sd(.21, .235, .918, .076), sd(.25, .205, .924, .064), sd(.268, .13, .926, .040)], root, seatm, dome=.006, smooth=70)
# front post, handlebar and console
def fp(y, z, d, w): return [Vector((x, y + q, z)) for x, q in rounded_rect(w, d, .012, 4)]
loft("front_post", [fp(-.290, .50, .060, .056), fp(-.315, .80, .056, .052), fp(-.349, 1.165, .050, .046)], root, silver, smooth=40)
lathe("post_collar", [(0, 0), (.050, 0), (.046, .05), (0, .05)], root, black, 32, loc=(0, -.292, .535), rot=(math.radians(5), 0, 0))
H = [(-.205, -.02, 1.150), (-.225, -.10, 1.155), (-.215, -.24, 1.125), (-.12, -.325, 1.085), (0, -.345, 1.075), (.12, -.325, 1.085), (.215, -.24, 1.125), (.225, -.10, 1.155), (.205, -.02, 1.150)]
hp = smooth_path([Vector(p) for p in H], 8); tube("handlebar", hp, .0130, root, silver, 16)
for sx, s in ((-1, "left"), (1, "right")):
    seg = hp[-1:-20:-1] if sx > 0 else hp[:19]
    g = tube(f"grip_{s}", [seg[0] + (seg[0] - seg[1]).normalized() * .006] + seg[:17], .0185, root, foam, 18)
C = Matrix.Translation((0, -.345, 1.185)) @ Matrix.Rotation(math.pi, 4, "Z") @ Matrix.Rotation(math.radians(55), 4, "X"); rot = C.to_euler()
box("console", (.190, .145, .036), C.translation, root, black, bevel=.012, seg=4, rot=rot)
box("console_screen", (.130, .062, .002), C @ Vector((0, .022, .0185)), root, screen, bevel=.0006, rot=rot)
for i, x in enumerate((-.045, 0, .045)): cyl(f"console_key_{i+1}", .009, .003, C @ Vector((x, -.038, .0175)), root, red if i == 1 else silver, 16, bev=.001, rot=rot)
finish(a, {
    "02_closeup_pedals": dict(direction=(-1, -.55, .3), box=((-.2, -.30, .06), (.2, .28, .56)), lens=65),
    "03_handlebar": dict(direction=(-.5, 1, .8), box=((-.25, -.4, 1.0), (.25, 0, 1.26)), lens=65),
}, hero=(-1, .75, .35))
