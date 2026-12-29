"""Cross trainer (elliptical): silver tubes, black wheel cover, two long pedals and two moving handles."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

a = args()
root = start("cross-trainer")
silver = mat("metal_silver", "#a9acb0", .34, metal=.85)
black = mat("plastic_black", "#1d1e21", .48)
grey = mat("plastic_grey", "#3a3d43", .5)
foam = mat("grip_black", "#141416", .78)
screen = mat("screen", "#33423c", .15, coat=.4)
red = mat("button_red", "#c81e1e", .4)
def V(*p): return Vector(p)
# base: two running rails with a cross bar at each end
for n, y, L in (("back", -.78, .56), ("front", .74, .56)):
    cyl(f"foot_bar_{n}", .028, L, (-L / 2, y, .0405), root, silver, 28, axis="x")
    for sx, s in ((-1, "left"), (1, "right")): cyl(f"foot_cap_{n}_{s}", .040, .045, (sx * L / 2 - .0225, y, .0405), root, black, 28, bev=.006, axis="x")
prism("base_beam", [(-.765, .040), (.725, .040), (.725, .092), (-.765, .092)], -.030, .030, root, silver, plane="yz", bevel=.004)
for sx, s in ((-1, "left"), (1, "right")):
    prism(f"track_{s}", [(sx * .155 + x, .052 + z) for x, z in rounded_rect(.085, .030, .005, 3)], -.77, -.02, root, silver, bevel=0)
    box(f"track_end_{s}", (.092, .016, .050), (sx * .155, -.012, .062), root, black, bevel=.003)
    box(f"track_strut_{s}", (.100, .040, .024), (sx * .078, -.030, .052), root, silver, bevel=.003)
# wheel cover: a rounded shape seen from the side
side = [(.02, .10), (.60, .10), (.665, .20), (.67, .36), (.60, .52), (.47, .60), (.36, .74), (.28, .74), (.24, .58), (.10, .44), (.02, .28)]
sm = smooth_path([V(y, z, 0) for y, z in side], 5, closed=True)
def shell(x, k):
    c = V(.35, .34, 0); return [V(x, c.x + (p.x - c.x) * k, c.y + (p.y - c.y) * k) for p in sm]
loft("wheel_cover", [shell(-.078, .92), shell(-.068, .97), shell(-.050, 1), shell(.050, 1), shell(.068, .97), shell(.078, .92)], root, black, smooth=55)
AX = V(0, .385, .345)
for sx, s in ((-1, "left"), (1, "right")):
    lathe(f"wheel_plate_{s}", [(0, .001), (.175, .001), (.175, .007), (.165, .012), (0, .012)], root, grey, 56, loc=(sx * .078, AX.y, AX.z), rot=(0, math.radians(90 * sx), 0))
cyl("crank_axle", .014, .236, (-.118, AX.y, AX.z), root, silver, 20, axis="x")
# column
def col(y, z, d=.075, w=.05): return [V(x, y + q, z) for x, q in rounded_rect(w, d, .012, 4)]
loft("column", [col(.330, .66), col(.300, 1.00), col(.262, 1.42)], root, silver, smooth=40, uv=.4)
PV = V(0, .300, 1.02)                                        # the two handles swing on this pin
cyl("handle_axle", .016, .250, (-.125, PV.y, PV.z), root, silver, 24, axis="x")
CR = .125
for sx, s, ph in ((-1, "left", math.radians(200)), (1, "right", math.radians(20))):
    pin = V(sx * .118, AX.y + CR * math.cos(ph), AX.z + CR * math.sin(ph))
    d = (pin - V(sx * .118, AX.y, AX.z)); u = V(0, -d.z, d.y).normalized(); d.normalize()
    loft(f"crank_{s}", [[V(sx * .110 + q, AX.y, AX.z) + d * t + u * p for q, p in rounded_rect(.012, w, .004, 3)] for t, w in ((-.014, .036), (CR + .014, .028))], root, silver, soft_end=.003, smooth=40)
    cyl(f"crank_pin_{s}", .010, .052, (min(sx * .106, sx * .158), pin.y, pin.z), root, silver, 16, axis="x")
    # pedal arm: from the crank pin back to a roller on the track
    x = sx * .155
    roll = V(x, pin.y - math.sqrt(1.02 ** 2 - (pin.z - .102) ** 2), .1025)
    e = (roll - V(x, pin.y, pin.z)).normalized(); n = V(0, -e.z, e.y); n = n if n.z > 0 else -n
    L = (roll - V(x, pin.y, pin.z)).length
    p0 = V(x, pin.y, pin.z)
    loft(f"pedal_arm_{s}", [[p0 + e * t + n * q + V(p, 0, 0) for p, q in rounded_rect(.036, .050, .008, 4)] for t in (-.025, L * .5, L - .005)], root, silver, smooth=40, uv=.4)
    cyl(f"roller_{s}", .035, .030, (x - .015, roll.y, roll.z), root, black, 32, bev=.004, axis="x")
    for k_, o in (("in", -1), ("out", 1)): box(f"roller_fork_{s}_{k_}", (.005, .050, .058), (x + o * .0205, roll.y + .012, roll.z + .012), root, silver, bevel=.002)
    # foot plate with a raised edge
    m = p0 + e * (L * .72) + n * .060; yaw = math.atan2(e.z, -e.y)
    F = Matrix.Translation(m) @ Matrix.Rotation(-yaw, 4, "X")
    foot = [(px * (1 if py < .05 else .86), py) for px, py in rounded_rect(.150, .370, .060, 8)]
    prism(f"foot_plate_{s}", foot, -.036, -.010, root, black, plane="xy", bevel=.006, loc=m, rot=F.to_euler())
    rim = [V(px * .95, py * .975, -.004) for px, py in foot]; tube(f"foot_rim_{s}", rim, .009, root, black, 10, closed=True, loc=m, rot=F.to_euler())
    for i in range(7): box(f"foot_grip_{s}_{i+1}", (.098, .012, .006), F @ V(0, -.120 + .038 * i, -.0085), root, grey, bevel=.002, rot=F.to_euler())
    # swinging handle: grip, bend, sleeve on the pin, and the rod down to the pedal arm
    lk = p0 + e * (L * .36) + n * .036
    HX = sx * .150
    dn = (V(0, lk.y, lk.z) - V(0, PV.y, PV.z)); sw = math.atan2(dn.y, -dn.z)       # how far the rod leans
    S = Matrix.Translation(PV) @ Matrix.Rotation(sw * .55, 4, "X")
    cyl(f"handle_sleeve_{s}", .026, .060, (HX - .030, PV.y, PV.z), root, black, 28, bev=.004, axis="x")
    P = [S @ V(HX, 0, .004), S @ V(HX, .010, .10), S @ V(sx * .185, -.080, .20), S @ V(sx * .225, -.095, .31), S @ V(sx * .232, .000, .40), S @ V(sx * .225, .020, .47)]
    hp = smooth_path(P, 8); tube(f"handle_{s}", hp, .0150, root, silver, 16)
    g = [S @ V(sx * .2265, .0165, .455), S @ V(sx * .216, .005, .53), S @ V(sx * .198, -.055, .66)]
    tube(f"handle_grip_{s}", smooth_path(g, 6), .0200, root, foam, 18)
    rod = [V(HX, PV.y, PV.z), V(sx * .172, PV.y + (lk.y - PV.y) * .30, PV.z + (lk.z - PV.z) * .30), V(sx * .190, PV.y + (lk.y - PV.y) * .75, PV.z + (lk.z - PV.z) * .75), V(sx * .190, lk.y, lk.z)]
    tube(f"rod_{s}", smooth_path(rod, 8), .0140, root, silver, 16)
    cyl(f"rod_joint_{s}", .020, .052, (min(sx * .150, sx * .202), lk.y, lk.z), root, black, 24, bev=.003, axis="x")
    box(f"rod_bracket_{s}", (.030, .050, .036), (x, *(p0 + e * (L * .36) + n * .030).yz), root, silver, bevel=.003, rot=(-yaw, 0, 0))
# fixed handle and console
tube("fixed_handle", smooth_path([V(-.150, .075, 1.335), V(-.155, .15, 1.330), V(-.10, .235, 1.300), V(0, .262, 1.290), V(.10, .235, 1.300), V(.155, .15, 1.330), V(.150, .075, 1.335)], 8), .0130, root, silver, 16)
for sx, s in ((-1, "left"), (1, "right")): tube(f"fixed_grip_{s}", [V(sx * .1495, .068, 1.3355), V(sx * .1535, .11, 1.3335), V(sx * .1548, .150, 1.330)], .0185, root, foam, 18)
C = Matrix.Translation((0, .255, 1.440)) @ Matrix.Rotation(math.radians(48), 4, "X"); rot = C.to_euler()
box("console", (.250, .165, .040), C.translation, root, black, bevel=.014, seg=4, rot=rot)
box("console_screen", (.150, .070, .002), C @ V(0, .024, .0205), root, screen, bevel=.0006, rot=rot)
for i, x in enumerate((-.06, 0, .06)): cyl(f"console_key_{i+1}", .010, .003, C @ V(x, -.044, .0195), root, red if i == 1 else grey, 16, bev=.001, rot=rot)
finish(a, {
    "02_closeup_pedals": dict(direction=(-.9, -1, .7), box=((-.26, -.75, .04), (.26, .1, .45)), lens=60),
    "03_console": dict(direction=(-.5, -1, .6), box=((-.27, 0, 1.0), (.27, .4, 1.62)), lens=60),
}, hero=(-1, -.7, .35))
