"""A small dark chocolate cake with vanilla ice cream and a shard of chocolate on a speckled plate."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from dishes import *

a = args()
root = start("chocolate-fondant")
Z = speckled_plate(root, .125); p = smooth_path([(.0340, 0, 0), (.0375, .0040, 0), (.0365, .0200, 0), (.0350, .0290, 0), (.0310, .0330, 0), (.0200, .0335, 0), (.0080, .0320, 0), (.0004, .0315, 0)], 9); k_ = mat("cake_dark", "#38221a", .92)
c = lathe("cake", [(0, 0)] + [(q[0], q[1]) for q in p[:-1]] + [(0, .0315)], root, k_, 150, (0, 0, Z - .0004), smooth=70, uv=.1)
for v in c.data.vertices:
    q = v.co.copy(); r = math.hypot(q.x, q.y)
    if r > .004 and q.z > .0005: d = Vector((q.x / r, q.y / r, .5)); v.co = q + d * (.0013 * noise.noise(q * 260) + .0016 * noise.noise(q * 90) + .0008 * noise.noise(q * 620))
zc = soft_over(over(c), .003); ch = mat("chocolate_warm", "#3b1a0c", .16, coat=.5); puddle("melted", (-.012, -.050), .0205, lambda x, y: Z, root, ch, .0026, 5, .12, 12, 72, front=.35); sweep("melted_run", smooth_path([(-.0085, -.0290, Z + .0265), (-.0088, -.0345, Z + .0245), (-.0092, -.0372, Z + .0180), (-.0100, -.0385, Z + .0100), (-.0106, -.0402, Z + .0030), (-.0114, -.0440, Z + .0008), (-.0120, -.0490, Z - .0020)], 7), lambda t: [(x * (1.1 + .55 * t * t + .18 * math.sin(t * 9)), y * (.55 + .1 * t)) for x, y in circle(.0052, 16)], root, ch, smooth=80, uv=.1)
s_ = scoop("ice_cream", (.004, .003, Z + .0318), .0185, root, mat("ice_vanilla", "#f6e8c4", .5), 4)
sh = mat("chocolate_shard", "#472516", .34, coat=.25); ob = prism("shard", [(-.030, 0), (.006, -.004), (.030, .010), (.022, .046), (-.004, .030)], -.0011, .0011, root, sh, plane="xz", bevel=.0004); ob.data.transform(Matrix.Translation((.006, .0235, Z + .0300)) @ Matrix.Rotation(-.30, 4, "Z") @ Matrix.Rotation(math.radians(9), 4, "X"))
scatter("crumbs", [p_ for p_ in spread(150, .092, lambda x, y: Z, 3) if math.hypot(p_[0], p_[1]) > .042 and math.hypot(p_[0] + .012, p_[1] + .050) > .026], root, k_, .0026, 2); scatter("crumbs_on_ice", [q for q in spread(14, .012, over(s_), 8, (.004, .003))], root, k_, .0018, 6)
finish(a, {"02_closeup_cake": dict(direction=(-.5, -1, .35), box=((-.045, -.04, 0), (.045, .04, .085)), lens=70),
           "03_closeup_melt": dict(direction=(-.2, -1, .8), box=((-.045, -.078, 0), (.02, -.02, .03)), lens=70)}, hero=(-.45, -1, .62))
