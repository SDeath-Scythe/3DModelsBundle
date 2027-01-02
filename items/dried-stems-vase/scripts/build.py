"""A tall slim clay bottle with seven dried pampas plumes."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from dishes import *

a = args()
root = start("dried-stems-vase")
V = [p[:2] for p in smooth_path([(.0420, .0020, 0), (.0470, .0120, 0), (.0480, .0700, 0), (.0440, .1180, 0), (.0270, .1560, 0), (.0165, .1800, 0), (.0150, .2150, 0), (.0172, .2380, 0)], 6)]
lathe("vase", [(0, .0020), (.0370, .0020), (.0385, 0), (.0405, 0)] + V + [(.0170, .2394), (.0154, .2388), (.0128, .2150), (.0130, .1950), (0, .1940)], root, mat("clay_terracotta", "#c98f72", .82, tex="speckle.jpg", normal="paint_n.jpg", nstr=.12), 80, uv=.25)
rnd = random.Random(8); pl, st = bmesh.new(), bmesh.new()
for k in range(7):
    t = k * 2.399 + .3; tilt = (.05, .15, .22, .26, .20, .30, .34)[k]; d = Vector((math.sin(tilt) * math.cos(t), math.sin(tilt) * math.sin(t), math.cos(tilt))); p = Vector((-.0075 * math.cos(t), -.0075 * math.sin(t), .1965)); P = [p.copy()]; L = rnd.uniform(.40, .47) * (1.06 - tilt * .55)
    for i in range(12): d = (d + Vector((math.cos(t), math.sin(t), 0)) * .020 * (i > 5)).normalized(); p = p + d * L / 12; P.append(p.copy())
    bm_tube(st, smooth_path(P, 2), .0013, 6); Q = smooth_path(P, 6); n0 = int(len(Q) * .50)
    for j in range(620):
        u = rnd.random(); i = min(len(Q) - 2, n0 + int(u * (len(Q) - n0 - 1))); q = Vector(Q[i]); f = (Vector(Q[i + 1]) - q).normalized(); e = Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(0, 1))); e = (e - f * e.dot(f)).normalized(); o_ = (f * 1.5 + e * rnd.uniform(.5, 1.0)).normalized()
        l_ = (.020 + .030 * math.sin(math.pi * min(1, .12 + u * .86))) * rnd.uniform(.7, 1.1); s = o_.cross(e).normalized() * .0009; G = []
        for m_, (h, w) in enumerate(((0, 1), (.5, 1.1), (1, 0))): c = q + o_ * l_ * h + (e * .10 - Vector((0, 0, .18))) * l_ * h * h; G.append([pl.verts.new(c + s * w), pl.verts.new(c - s * w)] if w else [pl.verts.new(c)])
        pl.faces.new((G[0][0], G[0][1], G[1][1], G[1][0])); pl.faces.new((G[1][0], G[1][1], G[2][0]))
one_uv(pl, "plumes", root, mat("plume_cream", "#e2cfa9", .9, double=True, sheen=.3), .05, smooth=180); one_uv(st, "stems", root, mat("stem_straw", "#bfa26c", .8), .05, smooth=60)
finish(a, {"02_closeup_plume": dict(direction=(-.3, -1, .15), box=((-.10, -.08, .42), (.08, .08, .62)), lens=65),
           "03_closeup_neck": dict(direction=(-.3, -1, .25), box=((-.05, -.05, .14), (.05, .05, .28)), lens=65)}, hero=(-.45, -1, .25))
