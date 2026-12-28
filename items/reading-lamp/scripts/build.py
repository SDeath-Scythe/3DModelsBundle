"""Reading lamp for the headboard: white cylinder head on a swivel arm, round wall plate, push switch.
The back of the plate is on y = 0 and its centre is the origin. The head turns on the pivot "lamp_head"."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

R_PLATE, R_HEAD, L_HEAD = .045, .029, .125
ARM = .075

a = args()
root = start("reading-lamp")
white = mat("metal_white", "#efeeea", .35)
steel = mat("metal_silver", "#cfcfce", .22, metal=1)
glow = mat("light_warm", "#fff3dc", .4, emit="#ffd9a0", estr=2.2)
dark = mat("plastic_dark", "#2a2826", .5)

lathe("wall_plate", [(0, 0), (R_PLATE, 0), (R_PLATE, -.013), (R_PLATE - .0012, -.0158), (R_PLATE - .004, -.017), (R_PLATE - .006, -.017), (0, -.017)], root, white, 48, axis="y")
cyl("switch_ring", .0085, -.0025, (0, -.0172, -.026), root, steel, 48, axis="y", bev=0)
cyl("switch_button", .0062, -.0045, (0, -.0172, -.026), root, white, 24, axis="y", bev=0)
lathe("arm_collar", [(0, -.0172), (.0105, -.0172), (.0105, -.024), (.0085, -.026), (0, -.026)], root, steel, 48, loc=(0, 0, .010), axis="y")
tube("arm", smooth_path([(0, -.022, .010), (0, -.040, .010), (0, -.056, .014), (0, -.064, .026), (0, -.066, .040), (0, -.066, .052)], 6), .0052, root, steel, 16)
p = empty("lamp_head", root, (0, -.066, .058))
bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=28, v_segments=16, radius=.0115)
from_bm("swivel_ball", bm, root, steel, parent=p, smooth=60)
hd = empty("head_axis", root, (0, 0, .0095 + R_HEAD), parent=p)
hd.rotation_euler = (math.radians(24), math.radians(0), math.radians(14))
# open tube with a wall, a reflector set back inside and a diffuser
t = .0018; y0, y1 = .042, .042 - L_HEAD
lathe("head_tube", [(0, y0), (R_HEAD - .004, y0), (R_HEAD - .001, y0 - .0012), (R_HEAD, y0 - .004), (R_HEAD, y1 + .001), (R_HEAD - .0009, y1), (R_HEAD - t, y1 + .0008),
                    (R_HEAD - t, y1 + .026), (0, y1 + .026)], root, white, 56, axis="y", parent=hd, smooth=40)
lathe("reflector", [(0, y1 + .0245), (.017, y1 + .0245), (R_HEAD - t - .0010, y1 + .010), (R_HEAD - t - .0002, y1 + .010), (.018, y1 + .0257), (0, y1 + .0257)], root, steel, 48, axis="y", parent=hd)
lathe("led", [(0, y1 + .0200), (.012, y1 + .0208), (.0155, y1 + .0242), (0, y1 + .0242)], root, glow, 32, axis="y", parent=hd)
bm = bmesh.new()                                   # cooling slots near the back
for i in range(16):
    an = 2 * math.pi * i / 16
    r = bm_box(bm, (.0022, .014, .0008), (0, 0, 0))
    vs = {v for f in r for v in f.verts}
    M = Matrix.Translation((0, y0 - .018, 0)) @ Matrix.Rotation(an, 4, "Y") @ Matrix.Translation((0, 0, R_HEAD + .0001))
    for v in vs: v.co = M @ v.co
from_bm("head_slots", bm, root, dark, parent=hd, smooth=0)

finish(a, {
    "02_closeup_light": dict(direction=(.45, -1, -.25), lens=80, box=((-.03, -.16, .04), (.05, -.05, .13))),
    "03_plate_and_arm": dict(direction=(1, -.7, .25), lens=80, box=((-.03, -.07, -.045), (.03, 0, .07))),
}, hero=(-.75, -1, .25), lift=1.6)
