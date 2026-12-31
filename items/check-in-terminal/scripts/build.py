"""All in one front desk computer with a touch screen on a slanted metal foot. It shows the hotel's rooms by state. The screen faces -Y and the item stands on z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
from artframes import picture

a = args(); root = start("check-in-terminal")
shell = mat("plastic_white", "#e9e8e4", .4); black = mat("plastic_black", "#151515", .35); alu = mat("metal_light", "#b9bcbf", .32, metal=1); dark = mat("plastic_dark", "#2a2b2d", .55)
glass = mat("screen_rooms", "#ffffff", .12, tex="screen_rooms.jpg", emit="#ffffff", estr=0, coat=.5); led = mat("light_on", "#7fd08c", .3, emit="#6fe08a", estr=1.5)
W, H, T, TILT = .500, .318, .016, 14
head = empty("screen_head", root, (0, .012, .118)); head.rotation_euler.x = -math.radians(TILT)
def on(o): o.parent = head; return o
bm = bmesh.new(); bm_prism(bm, rounded_rect(W, H, .012, 6, (0, H / 2)), 0, T); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
bmesh.ops.bevel(bm, geom=[e for e in bm.edges if e.calc_face_angle(0) > .7], offset=.003, segments=3, profile=.5, affect="EDGES", clamp_overlap=True); on(from_bm("shell", bm, root, shell, smooth=40))
on(prism("bezel", rounded_rect(W - .010, H - .010, .008, 6, (0, H / 2)), -.0014, .0004, root, black, bevel=.0005, smooth=40))
on(picture("screen", W - .034, H - .037, -.0019, root, glass, z=.0200))
on(cyl("camera", .0030, -.0008, (0, -.0013, H - .0115), root, dark, 16, axis="y")); on(cyl("light_on", .0014, -.0008, (.020, -.0013, .0115), root, led, 10, axis="y"))
rings = [[Vector((x, y, z)) for x, z in rounded_rect(.34 - 2 * g, .20 - 2 * g, .02, 5, (0, .135))] for y, g in ((T - .001, 0), (T + .012, .004), (T + .017, .014))]
on(loft("housing", rings, root, shell, smooth=35))
bm = bmesh.new()
for i in range(18): bm_box(bm, (.006, .0016, .020), (-.136 + i * .016, T + .0172, .200), bevel=.0005, seg=1)
on(from_bm("vents", bm, root, dark))
# foot: one bent plate with a neck
box("foot", (.230, .190, .007), (0, .040, .0035), root, alu, bevel=.0022, seg=3)
sec = lambda y, z, w, t: [Vector((x, y + v * .97, z + v * .24)) for x, v in rounded_rect(w, t, t * .45, 4)]
loft("neck", [sec(.092, .0068, .110, .012), sec(.084, .040, .098, .012), sec(.068, .090, .088, .012), sec(.050, .150, .044, .012), sec(.042, .185, .044, .012)], root, alu, smooth=45)
tube("cable", [(p[0], p[1], max(p[2], .0031)) for p in smooth_path([(.030, .062, .175), (.045, .105, .120), (.040, .110, .040), (.060, .130, .0035), (.120, .170, .0035)], 7)], .0030, root, dark, 8)
finish(a, {"02_the_screen": dict(direction=(-.25, -1, .25), box=((-.24, -.12, .13), (.24, .02, .42)), lens=60), "03_back": dict(direction=(.6, 1, .35), box=((-.25, -.1, 0), (.25, .2, .43)), lens=60)}, hero=(-.45, -1, .3))
