"""A square whisky bottle with a wooden stopper. 0.085 m wide, 0.245 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from bar import *
a = args()
root = start("whisky-bottle")
g, d, wd = thin(), mat("drink_amber", "#a8540f", .05, coat=.3), walnut()
def body(k, zs): return [[(x, y, z) for x, y in rounded_rect(w * k, w * k, r * k, 7)] for w, r, z in zs]
S = [(.078, .012, 0), (.083, .014, .002), (.085, .015, .006), (.085, .015, .150), (.082, .018, .160), (.070, .022, .170), (.048, .0235, .1775), (.034, .0169, .183), (.0300, .0149, .190), (.0290, .0144, .2160)]
loft("glass", body(1, S), root, g, smooth=45)
loft("drink", [[(x, y, z) for x, y in rounded_rect(w - .006, w - .006, max(r - .003, .002), 7)] for w, r, z in ((.082, .014, .0085), (.085, .015, .012), (.085, .015, .138))], root, d, smooth=45)
lathe("lip", [(.0142, .2120), (.0172, .2120), (.0178, .2145), (.0172, .2175), (.0142, .2175), (.0142, .2120)], root, g, 40)
cyl("cork", .0118, .0100, (0, 0, .2162), root, mat("cork", "#c79f6c", .9), 28); cyl("stopper", .0180, .0200, (0, 0, .2264), root, wd, 40, bev=.003); cyl("stopper_ring", .0184, .0030, (0, 0, .2262), root, brass(), 40, bev=.0006)
for s, k in ((-1, "front"), (1, "back")):
    prism(f"label_{k}", rounded_rect(.064, .074, .003, 4), s * .0426, s * .0431, root, paper(), loc=(0, 0, .078))
L = mat("label_ink", "#5a2c18", .7); G = mat("label_gold", "#b48a3c", .35, metal=.8)
for z, w, h, m in ((.104, .050, .0016, G), (.052, .050, .0016, G), (.088, .034, .0070, L), (.0765, .044, .0026, L), (.0705, .038, .0022, L), (.0600, .026, .0022, L)): box(f"print_{round(z*10000)}", (w, .0004, h), (0, -.04332, z), root, m, bevel=0)
finish(a, {"02_label": dict(direction=(-.3, -1, .15), box=((-.045, -.045, .03), (.045, -.03, .13)), lens=85), "03_stopper": dict(direction=(-.4, -1, .5), box=((-.03, -.03, .17), (.03, .03, .25)), lens=85)}, hero=(-.45, -1, .25))
