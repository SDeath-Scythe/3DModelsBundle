"""Flip chart: a white board with a paper pad on three metal legs, a pen tray and three pens."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("flip-chart")
steel = mat("metal_silver", "#c9ccd0", .3, metal=1)
white = mat("board_white", "#f6f6f3", .18, coat=.5)
paper = mat("paper_white", "#fbfaf5", .85)
grey = mat("plastic_grey", "#8d9196", .45)
black = mat("rubber_black", "#151516", .7)
W, H = .70, 1.02
TILT = math.radians(9)
B = empty("board", root, (0, -.030, .82)); B.rotation_euler = (-TILT, 0, 0)     # leans back; everything on the board hangs from this
box("board_face", (W - .016, .012, H - .016), (0, 0, H / 2), root, white, bevel=.001, parent=B)
for sx, s in ((-1, "left"), (1, "right")): box(f"frame_{s}", (.016, .022, H), (sx * (W / 2 - .0076), 0, H / 2), root, steel, bevel=.003, parent=B)
for z, s in ((.0076, "bottom"), (H - .0076, "top")): box(f"frame_{s}", (W - .0322, .0215, .016), (0, 0, z), root, steel, bevel=.003, parent=B)
box("tray", (W - .10, .060, .004), (0, -.0412, .004), root, grey, bevel=.001, parent=B)
box("tray_lip", (W - .10, .004, .016), (0, -.0732, .010), root, grey, bevel=.001, parent=B)
for i, c in enumerate(("#1c1c1e", "#c0281f", "#1f4fa3")):
    m = mat(f"pen_{i+1}", c, .4); x = -.16 + i * .15
    cyl(f"pen_{i+1}", .0085, .085, (x, -.044, .0147), root, white, 20, axis="x", parent=B)
    cyl(f"pen_cap_{i+1}", .0092, .042, (x + .0852, -.044, .0154), root, m, 20, axis="x", parent=B)
# paper pad under a clamp bar; the front sheet curls a little at the foot
pw, ph, pt = .600, .860, H - .048
box("pad", (pw, .012, ph), (0, -.0123, pt - ph / 2), root, paper, bevel=.0005, parent=B)
bm = bmesh.new(); nx, nz = 10, 24; g = []
for k in range(nz + 1):
    t = k / nz; z = pt - (ph - .004) * t
    g.append([[bm.verts.new((pw * (i / nx - .5), -.0190 - d - .030 * max(0, (t - .55) / .45) ** 2.2 * (.55 + .45 * i / nx), z)) for i in range(nx + 1)] for d in (0, .0006)])
for k in range(nz):
    for i in range(nx):
        bm.faces.new((g[k][0][i], g[k][0][i+1], g[k+1][0][i+1], g[k+1][0][i])); bm.faces.new((g[k][1][i], g[k+1][1][i], g[k+1][1][i+1], g[k][1][i+1]))
    for i in (0, nx): bm.faces.new((g[k][0][i], g[k+1][0][i], g[k+1][1][i], g[k][1][i]))
for i in range(nx):
    for k in (0, nz): bm.faces.new((g[k][0][i], g[k][0][i+1], g[k][1][i+1], g[k][1][i]))
from_bm("front_sheet", bm, root, paper, smooth=60, parent=B)
box("clamp_bar", (W - .04, .010, .034), (0, -.0255, pt - .006), root, steel, bevel=.003, parent=B)
for sx, s in ((-1, "left"), (1, "right")):
    lathe(f"clamp_knob_{s}", [(0, .0285), (.006, .0285), (.006, .0312), (.013, .0312), (.0145, .034), (.0145, .043), (.012, .046), (0, .046)], root, black, 24, loc=(sx * .318, 0, pt - .006), rot=(math.pi / 2, 0, 0), parent=B)
# legs
top = Vector((0, .055, 1.74))
box("leg_head", (.62, .034, .050), (0, .1385, 1.735), root, grey, bevel=.004, rot=(-TILT, 0, 0))
for n, p, q in (("left", (-.27, .1385, 1.725), (-.42, -.13, .0)), ("right", (.27, .1385, 1.725), (.42, -.13, .0)), ("back", (0, .1500, 1.725), (0, .66, .0))):
    p, q = Vector(p), Vector(q); d = (q - p).normalized(); L = (q - p).length
    m = p + d * (L * .56)
    tube(f"leg_{n}_upper", [p, m], .0125, root, steel, 20)
    tube(f"leg_{n}_lower", [m - d * .05, q - d * .012], .0095, root, steel, 20)
    lathe(f"leg_{n}_lock", [(.0127, -.030), (.0165, -.030), (.0165, .012), (.0097, .016), (.0097, .008), (.0127, .004), (.0127, -.030)], root, black, 24, loc=m, rot=d.to_track_quat("Z", "Y").to_euler())
    lathe(f"foot_{n}", [(0, .0005), (.016, .0005), (.017, .006), (.0125, .020), (.0125, .034), (0, .034)], root, black, 24, loc=(q.x - d.x * .012, q.y - d.y * .012, 0))
finish(a, {
    "02_closeup_tray": dict(direction=(-.5, -1, .5), box=((-.30, -.12, .78), (.25, 0, .92)), lens=60),
    "03_clamp": dict(direction=(.6, -1, .3), box=((.1, 0, 1.68), (.36, .2, 1.86)), lens=65),
}, hero=(-.6, -1, .22))
