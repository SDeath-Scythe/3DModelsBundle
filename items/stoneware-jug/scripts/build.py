"""A tall speckled stoneware jug with a pinched spout and a square handle."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from dishes import *

a = args()
root = start("stoneware-jug")
H = .142; P = [(0, .0020), (.0410, .0020), (.0425, 0), (.0450, 0), (.0468, .0020), (.0472, .0100), (.0470, .0300)] + [(.0470 - .0030 * i / 14, .0300 + (H - .0315) * i / 14) for i in range(1, 15)] + [(.0434, H - .0004), (.0420, H), (.0407, H - .0006)] + [(.0402 + .0030 * (1 - i / 14), .0300 + (H - .0330) * i / 14) for i in range(14, -1, -1)] + [(.0428, .0140), (.0390, .0090), (.0300, .0078), (0, .0076)]
b = lathe("jug", P, root, clay("#e0d4bd"), 112, uv=.12); paint_rim(b, bare("#cbb694"), lambda x, y, z: z < .0300 and math.hypot(x, y) > .0440)
for v in b.data.vertices:
    a_ = math.atan2(v.co.y, v.co.x); r_ = math.hypot(v.co.x, v.co.y); da = abs(abs(a_) - math.pi); s = max(0, (v.co.z - .104) / (H - .104)); s = s * s * (3 - 2 * s)
    if r_ > .03: v.co.x -= .0190 * s * math.exp(-(da / .20) ** 2); v.co.y *= 1 - .10 * s * math.exp(-((da - .42) / .22) ** 2); v.co.z += .0035 * s * math.exp(-(da / .25) ** 2)
pts = smooth_path([(.0425, 0, .1120), (.0560, 0, .1145), (.0705, 0, .1120), (.0750, 0, .1030), (.0750, 0, .0700), (.0730, 0, .0480), (.0640, 0, .0420), (.0450, 0, .0420)], 7)
sweep("handle", pts, [(x, y) for x, y in rounded_rect(.0090, .0150, .0040, 5)], root, clay("#e0d4bd"), up=(0, 1, 0), uv=.12, smooth=70)
finish(a, {"02_closeup_spout": dict(direction=(-.9, -1, .7), box=((-.066, -.04, .095), (.03, .04, .148)), lens=70),
           "03_closeup_handle": dict(direction=(.6, -1, .3), box=((.02, -.03, .03), (.082, .03, .125)), lens=70)}, hero=(-.5, -1, .40))
