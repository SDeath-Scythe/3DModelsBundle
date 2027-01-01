"""A tall glass of beer with a head of foam. 0.084 m wide, 0.175 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from bar import *
a = args()
root = start("beer-glass")
d = mat("beer", "#d99400", .04, coat=.3); fm = mat("foam", "#fbf6e8", .8)
P = [(.0300, 0), (.0318, .0012), (.0322, .005), (.0318, .030), (.0330, .070), (.0365, .115), (.0405, .145), (.0418, .160), (.0415, .1695)]
glassware("glass", P, .0018, root, base=.0100, m=thin()); fill("beer", P, .0018, .1500, root, d, base=.0100); tube("rim", circle(.0406, .1700), .0009, root, rim(), 10, closed=True)
lathe("foam", [(0, .1504), (.0390, .1504), (.0395, .158), (.0394, .170), (.0385, .1765), (.0340, .1815), (.0200, .1845), (0, .1850)], root, fm, 64, smooth=60)
bm = bmesh.new(); import random; r = random.Random(3)
for i in range(70): t = r.uniform(0, 6.28); q = .0300; z = r.uniform(.02, .145); s = r.uniform(.0005, .0011); k = .0270 / .0385 if z < .08 else 1; blob(bm, (s * 2, s * 2, s * 2), (q * k * math.cos(t), q * k * math.sin(t), z), lump=0, sub=1)
from_bm("bubbles", bm, root, mat("bubbles", "#ffd98a", .2), smooth=60)
finish(a, {"02_foam": dict(direction=(-.3, -1, .5), box=((-.045, -.045, .12), (.045, .045, .185)), lens=85)}, hero=(-.45, -1, .3))
