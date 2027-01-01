"""A sauna board for the wall: a sand timer that turns over and a round thermometer. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from spa import *
a = args()
root = start("sauna-timer")
pn, br, wh, bk, rd = pine(), brass(), mat("dial_white", "#f6f2e8", .6), mat("print_dark", "#2c2a28", .7), mat("needle_red", "#b4402c", .5)
W, H = .170, .460
prism("board", rounded_rect(W, H, .018, 6, (0, H / 2)), -.0160, 0, root, pn, bevel=.004, grain="z")
rod("dial_rim", .068, .0160, (0, -.0242, .105), root, br, 56, bev=.003, axis="y")
rod("dial", .060, .0008, (0, -.0327, .105), root, wh, 56, axis="y")
bm = bmesh.new()
for i in range(25):
    t = math.radians(220 - 260 * i / 24); big = i % 4 == 0; r0, r1 = (.046 if big else .050), .056; w = .0011 if big else .0006; c, s = math.cos(t), math.sin(t)
    bm_prism(bm, [(r0 * c - w * s, .105 + r0 * s + w * c), (r1 * c - w * s, .105 + r1 * s + w * c), (r1 * c + w * s, .105 + r1 * s - w * c), (r0 * c + w * s, .105 + r0 * s - w * c)], -.0336, -.0330)
from_bm("dial_marks", bm, root, bk, smooth=0)
t = math.radians(62); c, s = math.cos(t), math.sin(t)
prism("needle", [(-.012 * c - .0022 * s, .105 - .012 * s + .0022 * c), (.046 * c, .105 + .046 * s), (-.012 * c + .0022 * s, .105 - .012 * s - .0022 * c)], -.0352, -.0342, root, rd); rod("needle_hub", .0050, .0040, (0, -.0346, .105), root, br, 20, axis="y")
from lettering import letters
for v, k in (("40", 220 - 260 * 4 / 24), ("80", 220 - 260 * 12 / 24 ), ("120", 220 - 260 * 20 / 24)):
    q = math.radians(k); letters(f"mark_{v}", v, .0095, root, bk, (.037 * math.cos(q), -.0332, .105 + .037 * math.sin(q)), res=4)
Z = .315
rod("axle", .0070, .0200, (0, -.0262, Z), root, br, 20, axis="y")
pv = empty("sand_glass", root, (0, -.0620, Z))
for k, z in (("top", .092), ("foot", -.092)): prism(f"holder_{k}", rounded_rect(.084, .050, .010, 5), z - .0060, z + .0060, root, pn, plane="xy", bevel=.002, parent=pv)
for i, x in enumerate((-.036, .036)): rod(f"holder_rod_{i+1}", .0035, .1716, (x, .0, 0), root, br, 14, parent=pv)
box("holder_back", (.060, .0060, .172), (0, .0216, 0), root, pn, bevel=.001, grain="z", parent=pv)
P = [(0, -.084), (.017, -.084), (.022, -.076), (.022, -.045), (.016, -.022), (.0045, -.004), (.0038, 0), (.0045, .004), (.016, .022), (.022, .045), (.022, .076), (.017, .084), (0, .084)]
lathe("glass", P, root, mat("glass_clear", "#dcebea", .05, alpha=.28), 32, parent=pv)
sand = mat("sand_rose", "#c97f58", .9)
lathe("sand_low", [(0, -.0825), (.016, -.0825), (.0205, -.0755), (.0205, -.058), (.006, -.044), (0, -.042)], root, sand, 28, parent=pv); lathe("sand_high", [(0, .0045), (.0032, .0055), (.0145, .024), (.0178, .034), (0, .031)], root, sand, 28, parent=pv)
finish(a, {"02_dial": dict(direction=(-.3, -1, .2), box=((-.07, -.04, .03), (.07, 0, .18)), lens=80), "03_glass": dict(direction=(-.5, -1, .2), box=((-.06, -.1, .2), (.06, 0, .42)), lens=75)}, hero=(-.55, -1, .25))
