"""A low bowl of flowers with three candles in glass for the middle of a round table. 0.5 m wide, 0.26 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from party import *
a = args()
root = start("table-flowers")
g = gold(); gl = mat("glass_clear", "#f4f9f8", .03, alpha=.14, double=True, coat=.6); wx = mat("wax_ivory", "#f6ecd6", .5); fl = mat("flame", "#ffd58a", .5, emit="#ffb84d", estr=8)
lathe("bowl", [(0, 0), (.050, 0), (.055, .004), (.085, .030), (.105, .066), (.108, .080), (.100, .083), (0, .083)], root, g, 56)
flowers("posy", [(Vector((d.x * .105, d.y * .105, .085 + d.z * .085)), d) for _, d in on_ball(1, 40, zmin=-.05)], root, 8, (.065, .095), green=1.5, leafs=(.05, .09), sink=.1)
for i in range(3):
    t = math.radians(90 + 120 * i); x, y, h = .205 * math.cos(t), .205 * math.sin(t), (.150, .120, .180)[i]
    lathe(f"glass_{i+1}", [(0, 0), (.036, 0), (.038, .002), (.038, h), (.0372, h + .0008), (.0364, h), (.0364, .005), (0, .005)], root, gl, 44, loc=(x, y, 0)); cyl(f"candle_{i+1}", .0260, h - .060, (x, y, .0052), root, wx, 36, bev=.003)
    cyl(f"wick_{i+1}", .0010, .0100, (x, y, h - .0550), root, mat("wick", "#2a2320", .9), 8); lathe(f"flame_{i+1}", [(0, 0), (.0035, .004), (.0045, .009), (.0025, .018), (0, .026)], root, fl, 16, loc=(x, y, h - .0480))
finish(a, {"02_candle": dict(direction=(-.6, -1, .5), box=((-.26, -.2, 0), (-.05, 0, .2)), lens=75)}, hero=(-.45, -1, .5))
