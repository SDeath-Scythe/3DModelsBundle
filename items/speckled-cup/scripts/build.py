"""A round stoneware cup without a handle: pale speckled glaze above, bare clay below, and coffee inside."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from dishes import *

a = args()
root = start("speckled-cup")
O = smooth_path([(.0265, .0016, 0), (.0345, .0120, 0), (.0415, .0270, 0), (.0418, .0330, 0), (.0385, .0500, 0), (.0335, .0650, 0), (.0318, .0715, 0)], 6)
I = smooth_path([(.0286, .0712, 0), (.0302, .0650, 0), (.0350, .0500, 0), (.0382, .0330, 0), (.0375, .0260, 0), (.0310, .0130, 0), (.0230, .0068, 0)], 6)
P = [(0, .0018), (.0215, .0018), (.0230, 0), (.0252, 0)] + [p[:2] for p in O] + [(.0316, .0727), (.0302, .0734), (.0289, .0726)] + [p[:2] for p in I] + [(0, .0062)]
b = lathe("cup", P, root, clay("#e3d8c3"), 80, uv=.12); paint_rim(b, bare("#c9b290"), lambda x, y, z: z < .0270 and math.hypot(x, y) > .0372 * min(1, .62 + z * 14) - .0016 and not (math.hypot(x, y) < .0385 and z > .0262))
for v in b.data.vertices: a_ = math.atan2(v.co.y, v.co.x); k = 1 + .006 * math.sin(2 * a_ + .7); v.co.x *= k; v.co.y *= k
lathe("coffee", [(0, .0500), (.0352, .0500), (.0340, .0562), (.0320, .0555), (0, .0555)], root, mat("coffee_black", "#21120b", .22), 48)
finish(a, {"02_closeup_rim": dict(direction=(-.3, -1, .62), box=((-.036, -.036, .040), (.036, .036, .075)), lens=70),
           "03_closeup_clay": dict(direction=(-.5, -1, .15), box=((-.04, -.04, 0), (.02, .0, .05)), lens=75)}, hero=(-.5, -1, .55))
