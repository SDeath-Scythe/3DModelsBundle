"""A black microphone stand with a heavy round foot and a tilting arm that holds a microphone with a steel grille; its cable winds down the stand."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("microphone-stand")
k, s = black(), mat("steel_brushed", "#9a9c9e", .38, metal=1); ch = mat("chrome_tube", "#cfd0d1", .2, metal=1); rb = mat("rubber_black", "#242424", .85); V = Vector; Z = 1.300
lathe("foot", [(0, .006), (.128, .006), (.140, .010), (.142, .016), (.138, .024), (.040, .034), (.024, .046), (.018, .060), (0, .060)], root, k, 64); lathe("foot_rubber", [(.122, 0), (.136, 0), (.136, .0062), (.122, .0062), (.122, 0)], root, rb, 64)
cyl("lower_tube", .0125, .790, (0, 0, .0602), root, k, 24, bev=.001); cyl("upper_tube", .0085, .400, (0, 0, .8900), root, ch, 20)
lathe("clutch", [(0, .8504), (.0150, .8504), (.0190, .8560), (.0190, .9200), (.0150, .9340), (.0088, .9360), (0, .9360)], root, rb, 12, smooth=20)
P = empty("arm", root, (0, 0, Z)); d = V((math.cos(.30), 0, math.sin(.30))); u = V((-d.z, 0, d.x))
rod("joint", .0210, .034, (0, 0, Z), root, k, 32, bev=.002, axis="y"); rod("joint_knob", .0125, .030, (0, -.032, Z), root, rb, 10, bev=.002, axis="y"); box("joint_neck", (.022, .022, .030), (0, 0, Z - .0300), root, k, bevel=.003)
y = .0290; rod("arm_plate", .0200, .020, (0, .0275, 0), root, k, 32, bev=.002, axis="y", parent=P)
E0, E1 = d * -.220 + V((0, y, 0)), d * .560 + V((0, y, 0)); tube("arm_tube", [E0, E1], .0070, root, ch, 16, parent=P)
w = lathe("arm_weight", [(0, 0), (.0130, 0), (.0160, .004), (.0160, .052), (.0130, .058), (0, .058)], root, rb, 24, parent=P); aim(w, E0 - d * .016, d)
c = d.lerp(V((.96, 0, -.28)), .45).normalized(); p = E1 + u * .016                            # the microphone points a little lower than the arm
n_ = lathe("clip_neck", [(0, -.030), (.0095, -.030), (.0105, -.020), (.0105, .004), (0, .004)], root, rb, 20, parent=P); aim(n_, E1 + d * .006, d)
q = lathe("clip", [(.0165, 0), (.0195, 0), (.0205, .004), (.0205, .050), (.0195, .054), (.0165, .054), (.0165, 0)], root, rb, 28, parent=P); aim(q, E1 + d * .008 + c * .002, c)
o = E1 + d * .008 - c * .045; b = lathe("microphone_body", [(0, 0), (.0100, 0), (.0110, .003), (.0160, .060), (.0162, .100), (.0190, .150), (.0190, .1560), (0, .1560)], root, k, 32, parent=P); aim(b, o, c)
core = [(0, .1564), (.0200, .1564), (.0232, .1640), (.0247, .1740), (.0247, .1820), (.0228, .1920), (.0175, .2005), (.0095, .2045), (0, .2055)]; g = lathe("microphone_core", core, root, mat("grille_dark", "#242526", .8), 28, parent=P); aim(g, o, c)
bm = bmesh.new(); W_ = smooth_path([(r + .0006, 0, z) for r, z in core[1:-1]] + [(.0004, 0, .2062)], 2)                   # the crossed wires of the grille
for i in range(28): t = 2 * math.pi * i / 28; bm_tube(bm, [(q.x * math.cos(t), q.x * math.sin(t), q.z) for q in map(V, W_)], .00042, 3)
for i in range(13): z = .1590 + .0036 * i; r = next((A.x + (B.x - A.x) * (z - A.z) / (B.z - A.z) for A, B in zip(map(V, W_), map(V, W_[1:])) if A.z <= z <= B.z), .01); bm_tube(bm, [(r * math.cos(t), r * math.sin(t), z) for t in [2 * math.pi * j / 28 for j in range(28)]], .00042, 3, True)
g = from_bm("microphone_grille", bm, root, s, smooth=80, uv=.03, parent=P); aim(g, o, c)
r = lathe("microphone_ring", [(.0246, .1750), (.0266, .1755), (.0266, .1805), (.0246, .1810), (.0246, .1750)], root, ch, 40, parent=P); aim(r, o, c)
plug = lathe("plug", [(0, -.050), (.0060, -.050), (.0085, -.040), (.0090, -.0003), (0, -.0003)], root, ch, 20, parent=P); aim(plug, o, c)
Q = [o - c * .048, o - c * .064 - u * .0005, o - c * .078 - u * .005, o - c * .090 - u * .014, o - c * .104 - u * .021]; n = 44; L0 = d.dot(o) - .150; s0 = V((0, 1, 0)); J = V((0, .0455, 0))             # both cables end on the joint's axis, so the arm can turn
Q += [d * (L0 * (1 - i / n) + .034) + V((0, y, 0)) + (u * math.cos(1.05 * i + 3.5) + s0 * math.sin(1.05 * i + 3.5)) * .0102 for i in range(n + 1)] + [d * .022 + V((0, .0445, 0)), J]
tube("cable_arm", smooth_path(Q, 6), .0028, root, rb, 6, parent=P)
def far(z):
    """How far the cable runs from the middle of the stand at this height."""
    return .0118 if z > .99 else .0118 + .0106 * (.99 - z) / .05 if z > .94 else .0224 if z > .85 else .0158 + .0066 * (z - .80) / .05 if z > .80 else .0158
C = [J + V((0, 0, Z)), V((0, .0440, Z - .030)), V((-.006, .0250, Z - .065))]; n = 60
for i in range(n + 1): z = Z - .100 - (Z - .170) * i / n; t = math.pi / 2 + .5 + .42 * i; C.append(V((far(z) * math.cos(t), far(z) * math.sin(t), z)))
e = C[-1]; C += [*[V((.382 * q, .924 * q, h)) for q, h in ((.040, .046), (.064, .0360), (.100, .0320), (.134, .0300), (.156, .0130), (.185, .0032))], V((-.02, .25, .0030)), V((-.16, .22, .0030)), V((-.235, .06, .0030)), V((-.30, -.05, .0030))]
tube("cable_stand", smooth_path(C, 3), .0028, root, rb, 6)
finish(a, {"02_closeup_microphone": dict(direction=(-.3, -1, .3), box=((.42, -.04, 1.36), (.76, .08, 1.56)), lens=70),
           "03_closeup_joint": dict(direction=(-.5, -1, .3), box=((-.25, -.06, 1.15), (.15, .06, 1.42)), lens=65)}, hero=(-.35, -1, .18))
