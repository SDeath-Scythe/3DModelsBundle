"""Water goblet: a clear glass on a stem, two thirds full of water."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("water-goblet")
glass = mat("glass_clear", "#f4f9f8", .03, alpha=.07, double=True, coat=.6)
stem_m = mat("glass_solid", "#e9f1f0", .03, alpha=.30, coat=.6)
rim_m = mat("glass_rim", "#eef6f5", .03, alpha=.45, coat=.6)
water = mat("water", "#d9ecee", .03, alpha=.10, coat=.4)
lathe("foot", [(0, 0), (.0335, 0), (.0350, .0010), (.0345, .0022), (.0220, .0046), (.0090, .0085), (.0050, .0150), (.0044, .0300), (.0042, .0500), (.0052, .0640), (.0090, .0705), (.0140, .0730), (0, .0730)], root, stem_m, 72, smooth=60)
def bowl(z):                                                 # outer radius of the bowl above its lowest point
    t = z / .095; q = min(1, t / .62); return .0385 * (1 - (1 - q) ** 2.4) ** .62 * (1 - .10 * max(0, (t - .45) / .55) ** 1.7)
zs = [.0006, .0014, .0028, .005, .008, .012, .017, .023, .030, .038, .046, .054, .062, .070, .078, .087, .0945]
out = [(max(bowl(z), .006), z) for z in zs]; T = .0012
inn = [(max(r - T, .002), z + (.0016 if z < .012 else 0)) for r, z in out[::-1]]
lathe("bowl", [(0, 0)] + out + [(out[-1][0] - T * .5, .0950)] + inn + [(0, .0022)], root, glass, 72, loc=(0, 0, .0731), smooth=60)
tube("rim", [Vector((.0341 * math.cos(t), .0341 * math.sin(t), .1679)) for t in (2 * math.pi * i / 72 for i in range(72))], .0006, root, rim_m, 8, closed=True)
W = .060
wp = [(max(r - T - .0004, .0015), z + .0024) for r, z in out if z < W - .004] + [(bowl(W) - T - .0004, W)]
lathe("water", [(0, .0030)] + wp[1:] + [(0, W)], root, water, 72, loc=(0, 0, .0731), smooth=40)
finish(a, {
    "02_closeup_bowl": dict(direction=(-.4, -1, .45), box=((-.04, -.04, .07), (.04, .04, .17)), lens=80),
    "03_foot": dict(direction=(-.5, -1, .5), box=((-.036, -.036, 0), (.036, .036, .06)), lens=80),
}, hero=(-.4, -1, .3))
