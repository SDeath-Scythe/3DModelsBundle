"""Gym treadmill: silver frame, black belt, wide console and curved handles. You step on from the front."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

a = args()
root = start("treadmill")
silver = mat("metal_silver", "#a9acb0", .34, metal=.85)
black = mat("plastic_black", "#1d1e21", .48)
grey = mat("plastic_grey", "#3a3d43", .5)
belt = mat("rubber_belt", "#19191b", .82, normal="linen_n.jpg", nstr=.25)
foam = mat("grip_black", "#141416", .78)
screen = mat("screen", "#0b1116", .12, coat=.5)
lit = mat("display_red", "#ff3b22", .5, emit="#ff3b22", estr=1.2)
red = mat("button_red", "#c81e1e", .4)
key = mat("button_grey", "#8d9298", .5)
Z = .175                                                   # top of the belt
Y0, Y1 = -.90, .60                                         # roller centres
R = .042
# belt: one closed loop round the two rollers
loop = [(Y0 - (R) * math.sin(math.pi * i / 14), Z - R + R * math.cos(math.pi * i / 14)) for i in range(15)]
loop += [(Y1 + (R) * math.sin(math.pi * i / 14), Z - R - R * math.cos(math.pi * i / 14)) for i in range(15)]
rings = []
N = len(loop)
for i, (y, z) in enumerate(loop):
    c = (Y0 if i < 15 else Y1, Z - R); n = Vector((y - c[0], z - c[1])).normalized() * .003
    rings.append([Vector((-.255, y, z)), Vector((.255, y, z)), Vector((.255, y - n.x, z - n.y)), Vector((-.255, y - n.x, z - n.y))])
loft("belt", rings, root, belt, closed=True, smooth=40, uv=.10)
box("deck_board", (.50, Y1 - Y0 - .10, .024), (0, (Y0 + Y1) / 2, Z - .0155), root, black, bevel=.002)
for n, y in (("back", Y0), ("front", Y1)): cyl(f"roller_{n}", R - .0035, .56, (-.28, y, Z - R), root, silver, 28, axis="x")
for sx, s in ((-1, "left"), (1, "right")):
    prism(f"side_rail_{s}", [(sx * x, z) for x, z in ((.264, .085), (.372, .085), (.372, .172), (.350, .200), (.264, .194))][::sx], -.93, .60, root, silver, bevel=.004, uv=.4)
    for k in range(5): box(f"foot_grip_{s}_{k+1}", (.0035, 1.26, .002), (sx * (.277 + .014 * k), -.20, .1953 + .0009 * k), root, grey, bevel=0)
    box(f"end_cap_{s}", (.122, .062, .130), (sx * .318, -.955, .142), root, grey, bevel=.014, seg=4)
    box(f"base_rail_{s}", (.05, 1.62, .040), (sx * .318, .02, .066), root, silver, bevel=.004)
    cyl(f"rear_foot_{s}", .024, .0455, (sx * .318, -.70, .0005), root, black, 20, bev=.004)
    k = cyl(f"front_wheel_{s}", .034, .030, (sx * .318 - .015, .72, .0345), root, black, 28, bev=.004, axis="x")
cyl("tie_bar", .011, .52, (-.26, -.965, .120), root, silver, 16, axis="x")
# motor cover
def ring(y, w, h, r=.03): return [Vector((x, y, .100 + h / 2 + z)) for x, z in rounded_rect(w, h, r, 6)]
loft("motor_cover", [ring(.560, .640, .096, .02), ring(.60, .700, .130), ring(.68, .730, .172, .04), ring(.82, .735, .185, .045), ring(.92, .715, .165, .04), ring(.950, .68, .13)], root, grey, dome=.006, smooth=50)
box("motor_cover_badge", (.17, .055, .004), (0, .740, .2788), root, silver, bevel=.0018, rot=(math.radians(5.3), 0, 0))
# uprights, console and handles
TOP = 1.10
for sx, s in ((-1, "left"), (1, "right")):
    def U(y, z, d=.085, w=.034): return [Vector((sx * .392 + x, y + q, z)) for x, q in rounded_rect(w, d, .008, 4)]
    loft(f"upright_{s}", [U(.800, .050), U(.800, .30), U(.725, .75), U(.660, TOP + .06)], root, silver, smooth=40, uv=.4)
    box(f"upright_bracket_{s}", (.075, .070, .050), (sx * .355, .800, .066), root, silver, bevel=.003)
    box(f"upright_foot_{s}", (.040, .190, .0555), (sx * .392, .800, .02825), root, grey, bevel=.006)
    P = [(sx * .392, .640, 1.075), (sx * .410, .54, 1.085), (sx * .425, .40, 1.070), (sx * .425, .345, 1.00), (sx * .420, .370, .90), (sx * .405, .50, .845), (sx * .392, .665, .860)]
    tube(f"handle_{s}", smooth_path([Vector(p) for p in P], 8), .0165, root, foam, 16)
    box(f"console_clamp_{s}", (.008, .09, .10), (sx * .372, .690, .985), root, grey, bevel=.003)
cyl("cross_bar", .017, .764, (-.382, .680, 1.040), root, foam, 18, axis="x")
C = Matrix.Translation((0, .665, 1.20)) @ Matrix.Rotation(math.radians(38), 4, "X")   # console: x across, y up the face, z towards the runner
rot = C.to_euler()
def on(x, y, z): return C @ Vector((x, y, z))
body = [(-.445, -.150), (.445, -.150), (.445, -.060), (.330, .150), (-.330, .150), (-.445, -.060)]
prism("console", body, -.055, 0, root, grey, plane="xy", bevel=.012, seg=4, loc=C.translation, rot=rot)
box("console_face", (.62, .200, .004), on(0, .010, .0015), root, black, bevel=.0015, rot=rot)
box("console_screen", (.30, .070, .003), on(0, .060, .0045), root, screen, bevel=.001, rot=rot)
for i, x in enumerate((-.10, -.0333, .0333, .10)): box(f"display_{i+1}", (.042, .014, .001), on(x, .066, .0062), root, lit, bevel=0, rot=rot)
for r_, y in enumerate((-.005, -.040)):
    for i in range(6): cyl(f"key_{r_+1}_{i+1}", .0095, .004, on(-.125 + .05 * i, y, .0030), root, key, 16, bev=.001, rot=rot)
cyl("stop_button", .022, .012, on(.235, -.010, .0030), root, red, 28, bev=.003, rot=rot)
cyl("start_button", .016, .006, on(-.235, -.010, .0030), root, key, 24, bev=.002, rot=rot)
finish(a, {
    "02_closeup_console": dict(direction=(-.3, -1, .75), box=((-.45, .45, .95), (.45, .85, 1.32)), lens=65),
    "03_belt": dict(direction=(-.7, -1, .7), box=((-.4, -1.0, .02), (.4, -.4, .25)), lens=65),
}, hero=(-.75, -1, .55))
