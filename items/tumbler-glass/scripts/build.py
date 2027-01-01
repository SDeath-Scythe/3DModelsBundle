"""A short heavy glass with whisky and two ice cubes. 0.082 m wide, 0.09 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from bar import *
a = args()
root = start("tumbler-glass")
d = mat("drink_amber", "#a85c08", .04, alpha=.94, coat=.3)
P = [(.0330, 0), (.0355, .0010), (.0365, .004), (.0372, .020), (.0392, .060), (.0408, .0895)]
glassware("glass", P, .0022, root, base=.0130, m=thin()); fill("drink", P, .0022, .0420, root, d, base=.0130); tube("rim", circle(.0397, .0900), .0011, root, rim(), 10, closed=True)
bm = bmesh.new()                                                       # cut lines round the foot
for i in range(20): t = 2 * math.pi * i / 20; bm_cyl(bm, .0012, .006, .034, 8, (.0372 * math.cos(t), .0372 * math.sin(t), 0), .0004)
from_bm("cuts", bm, root, clear(), smooth=50)
bm = bmesh.new(); ice(bm, (-.010, .006, .0395), .024, 2); ice(bm, (.014, -.008, .0420), .022, 5); from_bm("ice", bm, root, mat("ice", "#eef6f8", .08, alpha=.5, coat=.5), smooth=40)
finish(a, {"02_ice": dict(direction=(-.3, -1, .9), box=((-.04, -.04, .02), (.04, .04, .09)), lens=85)}, hero=(-.45, -1, .5))
