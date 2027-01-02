"""A matt white vase, round and wide with a thin neck, filled with dried white blossom and a few wine-red sprigs."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from dishes import *

a = args()
root = start("bulb-vase")
V = [p[:2] for p in smooth_path([(.0720, .0030, 0), (.0860, .0200, 0), (.0850, .0480, 0), (.0640, .0860, 0), (.0330, .1080, 0), (.0170, .1230, 0), (.0135, .1400, 0), (.0140, .1560, 0), (.0178, .1660, 0)], 6)]
lathe("vase", [(0, .0020), (.0640, .0020), (.0660, 0), (.0690, 0)] + V + [(.0172, .1672), (.0160, .1664), (.0122, .1560), (.0115, .1400), (.0130, .1290), (0, .1280)], root, mat("ceramic_matt", "#efece5", .72, normal="paint_n.jpg", nstr=.12), 96, uv=.25)
rnd = random.Random(12); wh, rd, st = bmesh.new(), bmesh.new(), bmesh.new()
def sprig(p0, d, L, B, r, red):
    """One stem with side twigs and small blossoms all round them."""
    p = Vector(p0); d = Vector(d).normalized(); P = [p.copy()]
    for i in range(7): d = (d + Vector((rnd.uniform(-.10, .10), rnd.uniform(-.10, .10), rnd.uniform(-.02, .08)))).normalized(); p = p + d * L / 7; P.append(p.copy())
    bm_tube(st, smooth_path(P, 3), r, 5); T = []
    for i in range(3, 8):
        q = P[i]; f = (P[i] - P[i - 1]).normalized(); T.append((q, f))
        for j in range(3 if i < 7 else 2):
            e = Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-.1, .9))).normalized(); e = (e + f * .8).normalized(); l_ = rnd.uniform(.030, .058) * (1.25 - .08 * i); bm_tube(st, [q, q + e * l_], r * .6, 4, cap=True)
            for u in (.45, .72, 1): T.append((q + e * l_ * u, e))
    for q, f in T:
        for j in range(11 if not red else 9):
            o_ = (Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(0, 1))).normalized() + f * .5).normalized(); l = rnd.uniform(.006, .010) * (1 if not red else .85); s_ = o_.cross(Vector((rnd.gauss(0, 1), rnd.gauss(0, 1), rnd.gauss(0, 1)))).normalized() * l * .25; B.faces.new([B.verts.new(v) for v in ((q, q + o_ * l * .38 + s_, q + o_ * l * .82 + s_ * .8, q + o_ * l, q + o_ * l * .82 - s_ * .8, q + o_ * l * .38 - s_) if not red else (q, q + o_ * l * .5 + s_ * .6, q + o_ * l, q + o_ * l * .5 - s_ * .6))])
        if not red: b_ = bmesh.new(); bmesh.ops.create_icosphere(b_, subdivisions=1, radius=.0011); bm_join(B, b_, Matrix.Translation(q + f * .0012))
for k in range(17):
    t = k * 2.399; tilt = .08 + .36 * math.sqrt(k / 17); sprig((-.008 * math.cos(t), -.008 * math.sin(t), .130), (math.sin(tilt) * math.cos(t), math.sin(tilt) * math.sin(t), math.cos(tilt)), rnd.uniform(.20, .27) * (1.28 - tilt * .8), wh, .0010, False)
for k in range(9): t = k * 2.1 + .6; tilt = .14 + .045 * (k % 5); sprig((-.006 * math.cos(t), -.006 * math.sin(t), .130), (math.sin(tilt) * math.cos(t), math.sin(tilt) * math.sin(t), math.cos(tilt)), rnd.uniform(.17, .22), rd, .0010, True)
one_uv(wh, "blossom", root, mat("blossom_white", "#f4f0e8", .85, double=True), .05, smooth=180); one_uv(rd, "red_sprigs", root, mat("sprig_wine", "#6b2f36", .8, double=True), .05, smooth=180); one_uv(st, "stems", root, mat("stem_brown", "#8b7358", .85), .05, smooth=60)
finish(a, {"02_closeup_blossom": dict(direction=(-.3, -1, .2), box=((-.08, -.08, .22), (.06, .06, .36)), lens=65),
           "03_closeup_neck": dict(direction=(-.3, -1, .3), box=((-.06, -.06, .09), (.06, .06, .20)), lens=65)}, hero=(-.45, -1, .30))
