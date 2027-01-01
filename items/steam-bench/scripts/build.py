"""A bench with two steps for a steam room, covered in small glass mosaic, with warm light under both seats. 2.40 m long. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from spa import *
a = args()
root = start("steam-bench")
m = mosaic(); W = 2.40
def curve(y, z, r, a0, a1, n=6): return [(y + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), z + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
low = [(0, 0), (0, .440)] + curve(-.995, .400, .040, 90, 180) + curve(-1.020, .360, .015, 180, 270, 3) + [(-.970, .342), (-.950, 0)]
prism("seat_low", low, -W / 2, W / 2, root, m, plane="yz", uv=.40)
up = [(0, .4402), (0, .880)] + curve(-.490, .840, .040, 90, 180) + curve(-.515, .800, .015, 180, 270, 3) + [(-.465, .782), (-.445, .4402)]
prism("seat_high", up, -W / 2, W / 2, root, m, plane="yz", uv=.40)
glow = mat("light_warm", "#ffe0a8", .5, emit="#ffc873", estr=3.0)
box("light_low", (W - .04, .010, .010), (0, -.9790, .3340), root, glow, bevel=0); box("light_high", (W - .04, .010, .010), (0, -.4730, .7740), root, glow, bevel=0)
for i in range(2):
    s = 1 if i else -1; prism(f"head_rest_{i+1}", [(-.0002, .8802), (-.0002, 1.000), (-.030, 1.000), (-.120, .8802)], s * .62 - .20, s * .62 + .20, root, m, plane="yz", bevel=.008, uv=.40)
finish(a, {"02_edges": dict(direction=(-.6, -1, .5), box=((-.5, -1.03, .2), (.1, -.3, .95)), lens=65)}, hero=(-.7, -1, .5))
