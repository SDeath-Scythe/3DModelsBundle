"""Chrome toilet roll holder with a lid and a roll of paper, the first sheet folded to a point as hotels do. The back is on y = 0; the middle of the roll is at z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args(); root = start("toilet-roll-holder")
chrome = mat("metal_chrome", "#dfe1e3", .07, metal=1); paper = mat("tissue", "#f6f4ee", .95, normal="linen_n.jpg", nstr=.35); card = mat("cardboard", "#b99b74", .9)
Y, R = -.068, .053
lathe("wall_plate", [(0, -.0085), (.0220, -.0080), (.0240, -.005), (.0240, 0), (0, 0)], root, chrome, 40, axis="y", loc=(.078, 0, .040))
tube("arm", smooth_path([(.078, -.006, .040), (.078, -.050, .040), (.078, Y, .034), (.078, Y, .010), (.076, Y, .001), (.066, Y, 0), (-.060, Y, 0)], 7), .0058, root, chrome, 14); lathe("arm_end", [(0, -.0660), (.0060, -.0655), (.0085, -.0630), (.0085, -.0590), (0, -.0585)], root, chrome, 20, loc=(0, Y, 0), axis="x")
lid = empty("lid", root, (.078, Y + .010, .0635)); n = 16
pts = [(math.cos(t), math.sin(t)) for t in (math.radians(80 + 106 * i / n) for i in range(n + 1))]
bm = bmesh.new(); L = []
for u in (-.134, -.020):
    for r in (R + .010, R + .0115): L.append([bm.verts.new((u, r * c - .010, r * s - .0635)) for c, s in pts])
for p, q in ((0, 2), (3, 1)):
    for i in range(n): bm.faces.new((L[p][i], L[p][i + 1], L[q][i + 1], L[q][i]))
for i in range(n): bm.faces.new((L[0][i], L[1][i], L[1][i + 1], L[0][i + 1])); bm.faces.new((L[2][i], L[2][i + 1], L[3][i + 1], L[3][i]))
for i in (0, n): bm.faces.new((L[0][i], L[2][i], L[3][i], L[1][i]))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces); from_bm("lid_shell", bm, root, chrome, smooth=40, parent=lid); rod("lid_hinge", .0045, .125, (-.0640, 0, 0), root, chrome, 14, axis="x", parent=lid)
box("lid_arm", (.010, .012, .030), (.078, Y + .012, .050), root, chrome, bevel=.003)
C = R - .0200 + .0058                                       # the roll hangs on the bar, so its middle is lower
zc = -(.0200 - .0058)
o = lathe("roll", [(.0205, -.050), (R - .001, -.050), (R, -.049), (R, .049), (R - .001, .050), (.0205, .050)], root, paper, 72, loc=(0, Y, zc), axis="x", smooth=35)
lathe("core", [(.0200, -.0502), (.0206, -.0502), (.0206, .0502), (.0200, .0502), (.0200, -.0502)], root, card, 40, loc=(0, Y, zc), axis="x", smooth=35)
bm = bmesh.new(); yf = Y - R - .0004; zt = zc                # the sheet that hangs in front, folded to a point
for d, poly in ((0, [(-.0495, zt + .010), (.0495, zt + .010), (.0495, zt - .062), (0, zt - .106), (-.0495, zt - .062)]), (.0010, [(-.0490, zt - .0625), (.0010, zt - .0625), (0, zt - .1055)]), (.0018, [(.0490, zt - .0625), (-.0010, zt - .0625), (0, zt - .1050)])): bm_prism(bm, poly, yf - d - .0007, yf - d, plane="xz")
from_bm("first_sheet", bm, root, paper)
finish(a, {"02_folded_point": dict(direction=(-.5, -1, .1), box=((-.06, -.13, -.13), (.06, -.05, .02)), lens=80)}, hero=(-.6, -1, .3))
