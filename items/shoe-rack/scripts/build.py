"""A wooden shoe rack with a bench on top and four pairs of shoes on its shelves. 1.00 m wide. It faces the front."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from people import *

a = args()
root = start("shoe-rack")
SCALE[0] = 1.0; W, D, H = 1.00, .36, .46; wood, seat = mat("wood_honey", "#ffffff", .5, tex="wood_honey.jpg", coat=.1), mat("cushion_green", "#3c5a50", .9, normal="weave_n.jpg", nstr=.4, sheen=.3)
for i, s in enumerate((-1, 1), 1): box(f"side_{i}", (.026, D, H - .0264), (s * (W / 2 - .013), 0, (H - .0264) / 2), root, wood, .003, grain="z")
box("top", (W, D, .026), (0, 0, H - .013), root, wood, .004); cushion_ = prism("cushion", rounded_rect(W - .03, D - .03, .03, 6), 0, .045, root, seat, plane="xy", bevel=.016, seg=4, loc=(0, 0, H)) if False else box("cushion", (W - .03, D - .03, .045), (0, 0, H + .0228), root, seat, .018, 4, uv=.3)
TILT = 0
for j, z in enumerate((.060, .255), 1):
    for i in range(5): box(f"slat_{j}_{i+1}", (W - .0524, .044, .014), (0, -D / 2 + .040 + .070 * i, z), root, wood, .003, grain="x")
box("back_rail", (W - .0524, .014, .07), (0, D / 2 - .012, .40), root, wood, .003)
def pair(n, x, z, kind, up, so, size=1.0, gap=.052):
    """Two empty shoes with their toes to the front."""
    for k, nm in ((-1, "left"), (1, "right")):
        A = At(V(x + k * gap, .075, z), turn(k * 2, 0)); q_ = lambda P: A.to(P) / size
        def out(q, g): return np.minimum(np.hypot(q[:, 0] / (.0450 + g), (q[:, 1] + .100) / (.0980 + g)) - 1, np.hypot(q[:, 0] / (.0360 + g), (q[:, 1] + .010) / (.0560 + g)) - 1) * .04
        def body(P):
            q = q_(P); d = melt(.030, egg(q, (0, -.120, .030), (.0430, .0790, .0330)), egg(q, (0, -.050, .048), (.0370, .0750, .0420)), egg(q, (0, .004, .050), (.0350, .0480, .0500)))
            if kind != "sandal": return smax(smax(d, -melt(.02, egg(q, (0, .004, .078), (.0270, .0390, .0560)), egg(q, (0, -.070, .050), (.0300, .0700, .0270))), .003), .010 - q[:, 2], .002) * size
            s = smax(np.abs(d - .001) - .0026, np.minimum(np.abs(q[:, 1] + .105 + .5 * np.abs(q[:, 0])) - .020, np.abs(q[:, 1] + .060 - .25 * np.abs(q[:, 0])) - .011), .002); return smax(s, .012 - q[:, 2], .002) * size
        lo, hi = A.o + V(-.08, -.24, -.01), A.o + V(.08, .09, .13); skin_of(f"{n}_{nm}", body, lo, hi, .0026, root, up, 900, uv=.3)
        skin_of(f"{n}_sole_{nm}", lambda P: (lambda q: smax(smax(out(q, .002), q[:, 2] - .014, .002), -q[:, 2], .001) * size)(q_(P)), lo, hi, .0032, root, so, 300, uv=.3)
bl, br, gr, rub, wh, tan = mat("leather_black", "#1c1a1b", .35, coat=.3), mat("leather_brown", "#6a4126", .45, coat=.2), mat("canvas_blue", "#36506e", .9, normal="weave_n.jpg", nstr=.4), mat("rubber_dark", "#26282a", .8), mat("rubber_white", "#ecebe6", .7), mat("leather_tan", "#a8743f", .5, coat=.1)
pair("loafers", -.33, .0675, "shoe", br, rub); pair("trainers", .02, .0675, "shoe", gr, wh, .97); pair("sandals", -.16, .2625, "sandal", tan, rub, .98); pair("shoes", .29, .2625, "shoe", bl, rub, .93)
finish(a, {"02_shoes": dict(direction=(-.4, -1, .45), box=((-.3, -.18, .22), (.42, .1, .4)), lens=65)}, hero=(-.5, -1, .4))
