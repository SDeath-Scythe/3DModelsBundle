"""A small black pan with two gold loop handles, each held by two rivets."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from dishes import *

a = args()
root = start("gold-pan")
lathe("pan", [(0, .0010), (.0690, .0010), (.0700, 0), (.0730, .0008), (.0765, .0040), (.0790, .0100), (.0880, .0385), (.0905, .0400), (.0905, .0416), (.0880, .0420), (.0862, .0408), (.0768, .0112), (.0740, .0058), (.0700, .0040), (0, .0038)], root, matt(), 112, uv=.2)
g = brass()
for s, n in ((-1, "left"), (1, "right")):
    pts = smooth_path([(s * x, y, z) for x, y, z in ((.0795, -.0316, .0297), (.0960, -.0345, .0320), (.1130, -.0300, .0365), (.1215, -.0120, .0385), (.1215, .0120, .0385), (.1130, .0300, .0365), (.0960, .0345, .0320), (.0795, .0316, .0297))], 7); tube(f"handle_{n}", pts, .0042, root, g, 16)
    for q, y in (("front", -.0330), ("back", .0330)):
        t = math.atan2(y, s * .083); d = Vector((math.cos(t), math.sin(t), -.30)).normalized(); p = Vector((.0846 * math.cos(t), .0846 * math.sin(t), .0300)); ob = lathe(f"plate_{n}_{q}", [(0, -.0010), (.0082, -.0010), (.0092, .0010), (.0080, .0026), (.0050, .0032), (0, .0034)], root, g, 24); aim(ob, p, d)
        ob = lathe(f"rivet_{n}_{q}", [(0, 0), (.0034, 0), (.0030, .0014), (.0016, .0022), (0, .0024)], root, g, 14); aim(ob, p - d * .0016, -d)
finish(a, {"02_closeup_handle": dict(direction=(.8, -1, .7), box=((.06, -.045, .01), (.126, .045, .045)), lens=70),
           "03_closeup_inside": dict(direction=(-.3, -1, 1.1), box=((-.09, -.06, 0), (.0, .06, .042)), lens=65)}, hero=(-.5, -1, .6), exposure=0)
