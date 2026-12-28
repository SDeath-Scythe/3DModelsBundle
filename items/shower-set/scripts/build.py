"""Shower set: wall mixer, slide rail, hand shower and hose, all in chrome. Back on y = 0, origin on the floor line below the rail."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

Z_MIX, Z0, Z1 = 1.05, 1.22, 1.92        # mixer height, slide rail from and to
RY = -.055                              # rail stands off the wall
MX = .10                                # mixer sits a little to the right

a = args()
root = start("shower-set")
chrome = mat("metal_chrome", "#dfe1e3", .07, metal=1)
hose = mat("metal_hose", "#c4c7c9", .22, metal=1)
white = mat("plastic_white", "#eceae6", .4)
red = mat("mark_red", "#b5281f", .5); blue = mat("mark_blue", "#2a5f9e", .5)

# thermostat style mixer: bar body with a knob at each end
bm = bmesh.new(); bm_cyl(bm, .0215, -.095, .095, 40, axis="x", bev=.002)
from_bm("mixer_body", bm, root, chrome, loc=(MX, -.062, Z_MIX))
for sx, s in ((-1, "left"), (1, "right")):
    k = empty(f"mixer_knob_{s}", root, (MX + sx * .0965, -.062, Z_MIX))
    o = lathe(f"knob_{s}", [(0, 0), (.0235, 0), (.0245, .002), (.0245, .040), (.0225, .0445), (0, .0450)], root, chrome, 40, axis="x", parent=k)
    if sx < 0: o.rotation_euler = (0, 0, math.pi)
    box(f"knob_{s}_grip", (.034, .009, .010), (sx * .022, -.0265, 0), root, chrome, bevel=.0025, parent=k)
    cyl(f"knob_{s}_mark", .0022, .0008, (sx * .036, 0, .0243), root, blue if sx > 0 else red, 12, parent=k)
    lathe(f"wall_flange_{s}", [(0, 0), (.0310, 0), (.0310, .004), (.0270, .009), (.0140, .012), (.0140, .045), (0, .045)][::1], root, chrome, 40, axis="y", loc=(MX + sx * .070, 0, Z_MIX)).rotation_euler = (0, 0, math.pi)
lathe("hose_outlet", [(0, -.026), (.0100, -.026), (.0110, -.024), (.0110, 0), (0, 0)], root, chrome, 24, loc=(MX, -.062, Z_MIX - .0195))
# slide rail
cyl("rail", .0110, Z1 - Z0, (0, RY, Z0), root, chrome, 32)
for z, s in ((Z0 + .012, "bottom"), (Z1 - .012, "top")):
    o = lathe(f"rail_mount_{s}", [(0, 0), (.0190, 0), (.0190, .010), (.0175, .058), (.0160, .070), (0, .0705)], root, chrome, 32, axis="y", loc=(0, 0, z)); o.rotation_euler = (0, 0, math.pi)
hd = empty("slider", root, (0, RY, 1.74))
lathe("slider_clamp", [(.0112, -.022), (.0200, -.022), (.0215, -.019), (.0215, .019), (.0200, .022), (.0112, .022), (.0112, -.022)], root, white, 32, parent=hd)
o = cyl("slider_arm", .0095, -.030, (0, -.0195, 0), root, white, 24, axis="y", parent=hd, bev=.001)
# hand shower leans out from the slider
hs = empty("hand_shower", root, (0, -.058, .0), parent=hd); hs.rotation_euler = (math.radians(20), 0, 0)
lathe("holder_cone", [(.0128, -.016), (.0165, -.016), (.0185, .016), (.0145, .016), (.0128, -.016)], root, white, 32, parent=hs)
lathe("handle", [(0, -.050), (.0100, -.050), (.0105, -.047), (.0118, .010), (.0125, .080), (.0120, .150), (0, .152)], root, chrome, 32, parent=hs)
h2 = empty("head", root, (0, -.008, .172), parent=hs); h2.rotation_euler = (math.radians(-75), 0, 0)
lathe("head_shell", [(0, -.018), (.046, -.018), (.0505, -.015), (.0510, -.009), (.045, .002), (.028, .013), (.012, .018), (0, .019)], root, chrome, 48, parent=h2)
lathe("head_face", [(0, -.0195), (.0440, -.0195), (.0450, -.0180), (0, -.0180)], root, white, 48, parent=h2)
bm = bmesh.new()
for r, n in ((.008, 6), (.018, 12), (.028, 18), (.038, 24)):
    for i in range(n): bm_cyl(bm, .0012, -.0212, -.0193, 8, c=(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), 0))
from_bm("head_nozzles", bm, root, hose, parent=h2)
# hose: hangs in a loop from the mixer to the handle end
bpy.context.view_layer.update()
e = hs.matrix_world @ Vector((0, 0, -.050)); dn = (hs.matrix_world.to_3x3() @ Vector((0, 0, -1))).normalized()
P = [Vector((MX, -.062, Z_MIX - .044)), Vector((MX, -.064, Z_MIX - .16)), Vector((MX - .02, -.070, Z_MIX - .38)), Vector((MX - .085, -.078, Z_MIX - .47)), Vector((MX - .16, -.085, Z_MIX - .36)),
     Vector((MX - .175, -.090, Z_MIX - .05)), Vector((MX - .150, -.088, 1.35)), Vector((-.034, -.096, 1.50)), e + dn * .055, e - dn * .004]
line = smooth_path(P, 40)
L = [0]
for p, q in zip(line, line[1:]): L.append(L[-1] + (q - p).length)
bm = bmesh.new(); rings = []
for i, p in enumerate(line):
    t = (line[min(i + 1, len(line) - 1)] - line[max(i - 1, 0)]).normalized(); u = t.cross(Vector((0, 1, .01))).normalized(); w = t.cross(u)
    r = .0068 + .0006 * (1 if i % 2 else -1)
    rings.append([p + u * (r * math.cos(b)) + w * (r * math.sin(b)) for b in [2 * math.pi * k / 10 for k in range(10)]])
loft("hose", rings, root, hose, uv=.2, smooth=80)
lathe("hose_nut_low", [(0, -.020), (.0098, -.020), (.0105, -.017), (.0105, 0), (0, 0)], root, chrome, 6 * 4, loc=(MX, -.062, Z_MIX - .0458))

finish(a, {
    "02_closeup_head": dict(direction=(-.8, -1, -.05), box=((-.07, -.20, 1.64), (.07, 0, 1.98)), lens=70),
    "03_mixer": dict(direction=(-.5, -1, .5), box=((-.08, -.12, .97), (.27, 0, 1.12)), lens=70),
}, hero=(-.6, -1, .15))
