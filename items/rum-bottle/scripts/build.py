"""A short round rum bottle with a cork and a wax seal. 0.1 m wide, 0.225 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from bar import *
a = args()
root = start("rum-bottle")
g, d = thin(), mat("drink_rum", "#4a1a08", .05, coat=.3)
P = [(.0420, 0), (.0470, .002), (.0495, .008), (.0500, .030), (.0500, .085), (.0492, .100), (.0455, .116), (.0385, .130), (.0290, .141), (.0205, .149), (.0168, .158), (.0160, .170), (.0160, .196)]
bottle_round("glass", P, root, g, d, .106)
lathe("lip", [(.0160, .190), (.0195, .190), (.0200, .194), (.0195, .1985), (.0160, .1985), (.0160, .190)], root, g, 40)
cyl("cork", .0140, .0240, (0, 0, .1975), root, mat("cork", "#c79f6c", .9), 32, bev=.002)
wx = mat("wax_red", "#8c1d1a", .38, coat=.3)
lathe("wax", [(0, .2250), (.0125, .2250), (.0160, .2230), (.0172, .2190), (.0168, .2120), (.0172, .2060), (.0160, .2030), (.0150, .2090), (.0144, .2217), (0, .2217)], root, wx, 40)
band("label", .0500, .030, .088, root, paper("#e9dcc0"), 195, 345); K = mat("label_ink", "#3a1f14", .7); G = mat("label_gold", "#b48a3c", .35, metal=.8)
for z, h, w, m in ((.0825, .0016, 62, G), (.0355, .0016, 62, G), (.068, .0100, 34, K), (.056, .0026, 46, K), (.050, .0022, 38, K), (.0425, .0022, 24, K)): band(f"print_{round(z*10000)}", .0505, z - h / 2, z + h / 2, root, m, 270 - w, 270 + w, t=.0004)
finish(a, {"02_label": dict(direction=(-.3, -1, .15), box=((-.05, -.05, .01), (.05, -.03, .1)), lens=85)}, hero=(-.45, -1, .25))
