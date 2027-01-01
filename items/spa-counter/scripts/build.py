"""The reception desk of the spa: a front of round pale wood strips, a marble top and a brass line. 1.60 m wide. The guest stands at the front."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from spa import *
a = args()
root = start("spa-counter")
wd, st, br, dk = mat("wood_light", "#fff2e2", .6, tex="wood_spruce.jpg"), marble(), brass(), dark(); W, D, H = 1.60, .58, 1.05; R = .16
def half(w, d, r, n=10):                                               # a plan with round front corners and a straight back
    P = [(w / 2, d / 2), (-w / 2, d / 2)]
    for cx, a0 in ((-w / 2 + r, 180), (w / 2 - r, 270)):
        for i in range(n + 1): t = math.radians(a0 + 90 * i / n); P.append((cx + r * math.cos(t), -d / 2 + r + r * math.sin(t)))
    return P
prism("plinth", half(W - .10, D - .05, R - .03), 0, .0800, root, dk, plane="xy"); prism("core", half(W - .060, D - .030, R - .015), .0802, H - .0402, root, wd, plane="xy")
prism("line", half(W - .020, D - .010, R - .005), .0804, .1000, root, br, plane="xy", bevel=.002); prism("line_top", half(W - .020, D - .010, R - .005), H - .0620, H - .0404, root, br, plane="xy", bevel=.002)
prism("top", half(W, D, R), H - .0400, H, root, st, plane="xy", bevel=.008, seg=3)
P = half(W - .050, D - .025, R - .0125)[1:] + [(W / 2 - .025, D / 2 - .0125)]; seg = [(Vector(p), Vector(q)) for p, q in zip(P, P[1:])]; total = sum((q - p).length for p, q in seg); n = round(total / .034); bm = bmesh.new()
for i in range(n):
    s = (i + .5) * total / n
    for p, q in seg:
        l = (q - p).length
        if s <= l: c = p.lerp(q, s / l if l else 0); break
        s -= l
    bm_cyl(bm, .0150, .1002, H - .0628, 12, (c.x, c.y, 0), .004)
from_bm("strips", bm, root, wd, grain="z", smooth=40)
finish(a, {"02_strips": dict(direction=(-.7, -1, .4), box=((-.82, -.31, .6), (-.3, 0, 1.06)), lens=65)}, hero=(-.55, -1, .35))
