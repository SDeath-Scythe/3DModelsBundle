"""A five-pointed star of thin white frame with a glowing front edge, hanging on a fine cord."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("star-lamp")
m, lit, k = paint(), glow("#fff1d6", 5), mat("cord_white", "#dedbd3", .7); C = -.60; R = .165
def star(name, r0, r1, y0, y1, mt):
    """A band between two stars of the same shape: r1 is the tip of the outer one and r0 of the inner one."""
    bm = bmesh.new(); S = []
    for i in range(10):
        t = math.pi / 2 + math.pi * i / 5; q = 1 if i % 2 == 0 else .43; P = [(r * q * math.cos(t), C + r * q * math.sin(t)) for r in (r0, r1)]
        S.append([bm.verts.new(v) for v in ((P[0][0], y0, P[0][1]), (P[1][0], y0, P[1][1]), (P[1][0], y1, P[1][1]), (P[0][0], y1, P[0][1]))])
    for p, q in zip(S, S[1:] + S[:1]):
        for i in range(4): bm.faces.new((p[i], p[(i + 1) % 4], q[(i + 1) % 4], q[i]))
    return from_bm(name, bm, root, mt, smooth=0)
star("frame", R - .026, R, -.0100, .0100, m)
for n, s in (("front", -1), ("back", 1)): star(f"light_{n}", R - .021, R - .005, *sorted((s * .0101, s * .0150)), lit)
lathe("ceiling_cup", [(0, -.028), (.030, -.028), (.036, -.022), (.038, 0), (0, 0)], root, m, 36)
tube("cord", [(0, 0, -.027), (0, 0, C + R + .010)], .0014, root, k, 6)
tube("loop", [(.0065 * math.cos(t), 0, C + R + .0045 + .0065 * math.sin(t)) for t in [2 * math.pi * i / 20 for i in range(20)]], .0014, root, steel(), 6, closed=True)
finish(a, {"02_closeup_star": dict(direction=(-.5, -1, .1), box=((-.17, -.02, C - .15), (.17, .02, C + .18)), lens=65),
           "03_closeup_tip": dict(direction=(.6, -1, .3), box=((-.06, -.02, C + .06), (.06, .02, C + .20)), lens=70)}, hero=(-.45, -1, -.1), lift=3.2)
