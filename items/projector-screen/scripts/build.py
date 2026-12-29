"""Pull-down projector screen, 2.4 m wide, in a white case on the wall. The back is on y = 0 and the lower bar hangs at z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("projector-screen")
white = mat("metal_white", "#eeeeea", .4)
pic = mat("print_welcome", "#ffffff", .6, tex="screen_welcome.jpg", emit="#ffffff", estr=0)
edge = mat("fabric_black", "#141415", .9)
back = mat("fabric_grey", "#d6d6d2", .9)
grey = mat("plastic_grey", "#a7a9ab", .5)
W, H = 2.40, 1.35                                           # the picture, 16 to 9
Y = -.052; Z0 = .032; B = .045
sheet = lambda n_, x0, x1, z0, z1, y0, y1, m: box(n_, (x1 - x0, y1 - y0, z1 - z0), ((x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2), root, m, bevel=0)
zt = Z0 + 2 * B + H + .16
sheet("sheet_back", -W / 2 - B, W / 2 + B, Z0 - .010, zt + .03, Y, Y + .0008, back)
sheet("border", -W / 2 - B, W / 2 + B, Z0 - .010, zt + .03, Y - .0008, Y, edge)
bm = bmesh.new(); lay = bm.loops.layers.uv.new("UVMap"); z = Z0 + B
f = bm.faces.new([bm.verts.new(p) for p in ((-W / 2, Y - .0016, z), (W / 2, Y - .0016, z), (W / 2, Y - .0016, z + H), (-W / 2, Y - .0016, z + H))])
for l, uv_ in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))): l[lay].uv = uv_
from_bm("picture", bm, root, pic, keep_uv=True)
# case with a slot below, end caps, wall brackets
cz = zt + .045
rr = lambda x, w, h, r: [Vector((x, Y + p, cz + q)) for p, q in rounded_rect(w, h, r, 6)]
prism("case_front", [(Y - .048, cz - .048), (Y - .010, cz - .048), (Y - .010, cz - .044), (Y - .0445, cz - .044), (Y - .0445, cz + .0445), (Y + .0445, cz + .0445), (Y + .0445, cz - .044), (Y + .010, cz - .044), (Y + .010, cz - .048), (Y + .048, cz - .048), (Y + .048, cz + .040), (Y + .040, cz + .048), (Y - .040, cz + .048), (Y - .048, cz + .040)], -W / 2 - .085, W / 2 + .085, root, white, plane="yz", bevel=0)
cyl("roller", .030, W + .172, (-W / 2 - .086, Y, cz), root, grey, 32, axis="x")
for sx, s in ((-1, "left"), (1, "right")):
    x = sx * (W / 2 + .0852)
    loft(f"case_end_{s}", [rr(x, .098, .098, .010), rr(x + sx * .012, .098, .098, .010), rr(x + sx * .015, .090, .090, .008)], root, grey, smooth=40)
    box(f"wall_bracket_{s}", (.050, .0035, .13), (sx * .95, -.0019, cz), root, white, bevel=.0005)
box("lower_bar", (W + 2 * B + .03, .022, .030), (0, Y, .0155), root, white, bevel=.005, seg=3)
for sx, s in ((-1, "left"), (1, "right")): lathe(f"lower_bar_end_{s}", [(0, 0), (.0095, 0), (.0095, .008), (.006, .012), (0, .012)], root, grey, 20, loc=(sx * (W / 2 + B + .0148), Y, .0155), axis="x", rot=None) if sx > 0 else cyl(f"lower_bar_end_{s}", .0095, .010, (-(W / 2 + B + .0248), Y, .0155), root, grey, 20, bev=.002, axis="x")
tube("pull_loop", [(.018 * math.cos(t), Y, -.012 + .012 * math.sin(t)) for t in [2 * math.pi * i / 20 for i in range(20)]], .0022, root, grey, 8, closed=True)
finish(a, {
    "02_closeup_case": dict(direction=(-.8, -1, .15), box=((-1.32, -.11, 1.3), (-.8, 0, 1.78)), lens=60),
    "03_lower_bar": dict(direction=(-.6, -1, .2), box=((-.3, -.1, -.03), (.3, 0, .25)), lens=60),
}, hero=(-.45, -1, .12), lift=1)
