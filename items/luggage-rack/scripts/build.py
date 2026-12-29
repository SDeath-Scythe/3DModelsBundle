"""Luggage rack: folding wood legs with dark straps across the top. Front faces -Y."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("luggage-rack")
wood = mat("wood_walnut", "#c9a98e", .42, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.2, coat=.2)
strap = mat("fabric_strap", "#2b2a2c", .9, normal="linen_n.jpg", nstr=.5)
steel = mat("metal_silver", "#c9ccd0", .3, metal=1)
rubber = mat("rubber_black", "#1a1a1a", .85)
W, H, DT, DB = .600, .480, .400, .400                      # long side, height, spread at the top and the bottom
# two U frames that cross in the middle: the outer one leans back, the inner one leans forward
def bar(name, p, q, w_, t_, side):
    """Flat bar from p to q. side = the way its width runs."""
    p, q = Vector(p), Vector(q); d = (q - p).normalized(); s = Vector(side); n_ = d.cross(s)
    loft(name, [[c + s * u + n_ * v for u, v in rounded_rect(w_, t_, .005, 4)] for c in (p, q)], root, wood, smooth=40, uv=1.0, soft_end=.0015)
LW, LT = .018, .034
for f, sy, xo in (("outer", 1, W / 2 - .009), ("inner", -1, W / 2 - .0285)):
    for sx, s in ((-1, "left"), (1, "right")):
        bar(f"leg_{f}_{s}", (sx * xo, -sy * (DB / 2 - .0035), .0140), (sx * xo, sy * DT / 2, H - .018), LW, LT, (1, 0, 0))
        cyl(f"foot_{f}_{s}", .0095, .0140, (sx * xo, -sy * (DB / 2), 0), root, rubber, 20, bev=.001)
    y = sy * DT / 2
    cyl(f"top_rail_{f}", .0150, 2 * xo + .018 + (.016 if f == "outer" else .0024), (-(xo + .009 + (.008 if f == "outer" else .0012)), y, H - .015), root, wood, 32, bev=.003, axis="x")
    zc = .115; yc = -sy * (DB / 2) + sy * (zc - .010) / (H - .028) * (DT / 2 + DB / 2)
    cyl(f"low_rail_{f}", .0095, 2 * xo - .016, (-(xo - .008), yc, zc), root, wood, 24, axis="x")
zm = (.010 + H - .018) / 2
for sx, s in ((-1, "left"), (1, "right")):
    cyl(f"pivot_{s}", .0050, .0440, (min(sx * (W / 2 - .0420), sx * (W / 2 + .0020)), 0, zm), root, steel, 20, axis="x")
    lathe(f"pivot_cap_{s}", [(0, 0), (.011, 0), (.011, .0022), (.008, .0045), (0, .0045)], root, steel, 28, loc=(sx * (W / 2 - .0003), 0, zm), rot=(0, sx * math.pi / 2, 0))
# straps: round both rails, a little slack in the middle
r = .0150 + .0014
for i, x in enumerate((-.200, -.067, .067, .200)):
    cz = H - .015; Y = DT / 2; top = []
    for k in range(17): t = -1 + 2 * k / 16; top.append((t * Y, cz + r - .010 * (1 - t * t)))
    end = lambda sg: [(sg * Y + sg * r * math.sin(q), cz + r * math.cos(q)) for q in (math.radians(24 * j) for j in range(1, 11))]
    path = end(-1)[::-1] + top + end(1)
    rings = []
    for j, (y, z) in enumerate(path):
        a_, b_ = path[max(0, j - 1)], path[min(len(path) - 1, j + 1)]; t_ = Vector((0, b_[0] - a_[0], b_[1] - a_[1])).normalized(); n_ = Vector((0, -t_.z, t_.y))
        c = Vector((x, y, z)); rings.append([c + Vector((u, 0, 0)) + n_ * v for u, v in ((-.0225, -.0013), (.0225, -.0013), (.0225, .0013), (-.0225, .0013))])
    loft(f"strap_{i+1}", rings, root, strap, smooth=35, uv=2)
finish(a, {
    "02_closeup_strap": dict(direction=(-.6, -1, .8), box=((-.31, -.23, .40), (-.12, -.05, .49)), lens=70),
    "03_closeup_pivot": dict(direction=(-1, -.6, .3), box=((-.31, -.10, .16), (-.24, .10, .32)), lens=70),
}, hero=(-.6, -1, .5))
