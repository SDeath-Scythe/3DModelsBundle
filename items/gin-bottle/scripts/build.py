"""A tall round gin bottle in pale blue glass with a silver cap. 0.075 m wide, 0.285 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from bar import *
a = args()
root = start("gin-bottle")
g, d = mat("glass_blue_pale", "#9fc4cf", .03, alpha=.42, coat=.6), mat("drink_clear", "#e6f0ef", .04, alpha=.25, coat=.3)
P = [(.0340, 0), (.0365, .0015), (.0375, .005), (.0375, .168), (.0368, .178), (.0335, .189), (.0270, .198), (.0195, .205), (.0158, .213), (.0150, .225), (.0148, .258)]
bottle_round("glass", P, root, g, d, .150)
bm = bmesh.new()                                                       # upright ribs pressed in the glass at the foot
for i in range(24): t = 2 * math.pi * i / 24; bm_cyl(bm, .0022, .010, .046, 8, (.0372 * math.cos(t), .0372 * math.sin(t), 0), .0008)
from_bm("ribs", bm, root, g, smooth=50)
cyl("cap", .0165, .0320, (0, 0, .2560), root, steel(), 44, bev=.0025); cyl("cap_ring", .0170, .0040, (0, 0, .2530), root, steel(), 44, bev=.0010)
band("label", .0375, .062, .138, root, paper("#f3f3ee"), 200, 340); N = mat("label_ink", "#1f3f4d", .7)
for z, h, w in ((.126, .0014, 50), (.074, .0014, 50), (.112, .0080, 26), (.100, .0026, 40), (.094, .0022, 32), (.083, .0022, 22)): band(f"print_{round(z*1000)}", .0380, z - h / 2, z + h / 2, root, N, 270 - w, 270 + w, t=.0004)
finish(a, {"02_label": dict(direction=(-.3, -1, .15), box=((-.04, -.04, .0), (.04, -.03, .15)), lens=85)}, hero=(-.45, -1, .25))
