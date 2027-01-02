"""A thick oblong of brioche toast with chopped pistachio, cream, a scoop of ice cream and berries on a white plate."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from dishes import *

a = args()
root = start("french-toast")
Z = white_plate(root); bm = bmesh.new(); M = Matrix.Translation((-.045, -.022, Z + .0213)) @ Matrix.Rotation(-.62, 4, "Z"); bm_lump(bm, (.112, .046, .043), M, .16, .0011, 130, 22, 3); t = box_uv(from_bm("toast", bm, root, mat("toast_golden", "#f2b878", .75, tex="bread_crumb.jpg"), smooth=50, uv=.16), M, (.112, .046, .043), .11)
zt = over(t); ins = lambda x, y, g=.005: (lambda q: abs(q.x) < .056 - g and abs(q.y) < .023 - g)(M.inverted() @ Vector((x, y, 0)))
rnd = random.Random(3); P = []
while len(P) < 130:
    q = M @ Vector((rnd.uniform(-.052, .052), rnd.uniform(-.019, .019), 0)); P.append((q.x, q.y, zt(q.x, q.y)))
nut = mat("pistachio", "#8c9a3c", .75); scatter("pistachio_top", P, root, nut, .0042, 4); scatter("pistachio_plate", [p for p in spread(95, .098, lambda x, y: Z, 7, (-.01, -.01)) if not ins(p[0], p[1], -.006) and math.hypot(p[0] - .045, p[1] - .030) > .047], root, nut, .0032, 5)
o = Vector((2, 1, 0)); cr = lambda a: .046 * (1 + .10 * math.sin(3 * a + 1) + .05 * math.sin(7 * a)); cu = lambda x, y: math.hypot(x - .047, y - .028) / cr(math.atan2(y - .028, x - .047)); cz = lambda x, y: Z - .0010 + .0165 * max(0, 1 - cu(x, y) ** 2.6) * (1 + .5 * noise.noise(Vector((x, y, 0)) * 55 + o))
field("cream", cr, cz, root, cream(), 20, 72, (.047, .028))
scoop("ice_cream", (.046, .034, Z + .0110), .0225, root, mat("ice_vanilla", "#f6e8c4", .50), 2)
rb = bmesh.new(); B = [(.022, -.050), (.043, -.046), (.006, -.072)]; [bm_berry(rb, (x, y, Z - .0005), .0098, i, .12) for i, (x, y) in enumerate(B)]; one_uv(rb, "raspberries", root, mat("berry_red", "#b3203a", .38, coat=.2), .05, smooth=180)
bb = bmesh.new()
for i, (x, y) in enumerate(((.031, -.066), (.058, -.062), (.066, -.041), (.025, -.083))):
    r = .0074 + .0006 * (i % 2); b = bmesh.new(); bmesh.ops.create_uvsphere(b, u_segments=18, v_segments=12, radius=r); T = Matrix.Translation((x, y, Z + r - .0003)) @ Matrix.Rotation(.5 + i, 4, (1, .4, 0))
    for v in b.verts: q = math.hypot(v.co.x, v.co.y) / r; v.co.z -= (v.co.z > 0) * r * .34 * math.exp(-(q / .30) ** 4) - (v.co.z > 0) * r * .06 * math.exp(-((q - .42) / .10) ** 2)
    bm_join(bb, b, T)
one_uv(bb, "blueberries", root, mat("berry_blue", "#39436e", .55), .05, smooth=180)
L = bmesh.new(); [bm_leaf(L, (.043, -.046, Z + .0140), (math.cos(t_), math.sin(t_), .5), .017, [(0, 0), (.15, .22), (.45, .32), (.80, .18), (1, 0)], .15, .2) for t_ in (.9, 2.2, 3.5)]; one_uv(L, "mint", root, herb("#5b8f3a"), .05, smooth=40)
finish(a, {"02_closeup_toast": dict(direction=(-.6, -1, .6), box=((-.10, -.08, 0), (.01, .03, .055)), lens=70),
           "03_closeup_berries": dict(direction=(.3, -1, .6), box=((0, -.09, 0), (.095, .05, .05)), lens=70)}, hero=(-.45, -1, .80))
