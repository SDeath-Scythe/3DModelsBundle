"""A long security camera for an outside wall, on an arm, with a sun shade. 0.1 m wide, 0.33 m long."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from plant import *
a = args()
root = start("bullet-camera")
w, bk = mat("shell_white", "#f3f2ee", .35, coat=.3), rubber(); lathe("wall_plate", [(0, 0), (.050, 0), (.050, -.010), (.044, -.018), (0, -.018)], root, w, 44, axis="y"); tube("arm", smooth_path([(0, -.0160, 0), (0, -.060, 0), (0, -.085, .018), (0, -.090, .050)], 6), .0120, root, w, 20)
p = empty("camera", root, (0, -.090, .0620)); p.rotation_euler = (math.radians(14), 0, 0); blob_ = bmesh.new(); bmesh.ops.create_icosphere(blob_, subdivisions=3, radius=.0200); from_bm("joint", blob_, root, zinc(), smooth=80, parent=p)
loft("body", [[(x, y, z + .060) for x, z in rr(.076 * k, .070 * k, .022 * k, n=6)] for k, y in ((.86, .040), (.98, .032), (1, .020), (1, -.190), (.97, -.198))], root, w, smooth=50, parent=p)
lathe("front", [(0, -.1984), (.030, -.1984), (.032, -.2000), (.032, -.2030), (.029, -.2050), (0, -.2050)], root, bk, 44, axis="y", loc=(0, 0, .060), parent=p); lathe("lens", [(0, -.2130), (.010, -.2110), (.014, -.2070), (.014, -.2052), (0, -.2052)], root, mat("lens_blue", "#1c3a66", .05, coat=1), 32, axis="y", loc=(0, 0, .060), parent=p)
g = bmesh.new()
for i in range(10): t = 2 * math.pi * i / 10; bm_cyl(g, .0032, -.2070, -.2052, 10, (.0225 * math.cos(t), 0, .060 + .0225 * math.sin(t)), axis="y")
from_bm("night_lamps", g, root, glow("dim_red", "#7a1a16", .6), parent=p)
o = [(-.046, .030), (-.046, .078), (-.034, .1000), (.034, .1000), (.046, .078), (.046, .030)]; i_ = [(.0430, .030), (.0430, .0770), (.0325, .0972), (-.0325, .0972), (-.0430, .0770), (-.0430, .030)]; prism("sun_shade", o + i_, -.235, .030, root, w, bevel=.0008, parent=p)
tube("cable", smooth_path([(0, -.040, .112), (.0, -.020, .100), (.018, -.008, .070), (.020, -.006, .030)], 6), .0035, root, bk, 8)
finish(a, {"02_lens": dict(direction=(-.6, -1, -.1), box=((-.06, -.34, .0), (.06, -.2, .2)), lens=85)}, hero=(-.7, -1, .2))
