"""A wide cocktail glass on a stem with a pink drink and a slice of lime. 0.105 m wide, 0.155 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from bar import *
a = args()
root = start("cocktail-glass")
d = mat("drink_pink", "#cf3f4f", .04, coat=.3)
lathe("foot", [(0, 0), (.0350, 0), (.0362, .0010), (.0355, .0022), (.0220, .0042), (.0080, .0080), (.0042, .0150), (.0036, .0400), (.0036, .0700), (.0046, .0860), (.0078, .0925), (0, .0925)], root, solid(), 64, smooth=60)
P = [(.0060, 0), (.0200, .0030), (.0330, .0105), (.0430, .0230), (.0485, .0380), (.0505, .0520), (.0510, .0600)]
glassware("bowl", P, .0012, root, (0, 0, .0926), 72, base=.0022); fill("drink", P, .0012, .0460, root, d, (0, 0, .0926), 72, base=.0022); tube("rim", circle(.0504, .1527, 72), .0007, root, rim(), 8, closed=True)
o = [cyl("lime_skin", .0190, .0034, (0, 0, -.0017), root, mat("lime_skin", "#5c8f2c", .5), 40, bev=.0006), cyl("lime", .0170, .0048, (0, 0, -.0024), root, mat("lime_flesh", "#cfe08a", .4, coat=.4), 40, bev=.0003)]
for q in o: q.rotation_euler = (math.radians(78), 0, math.radians(30)); q.location = (.0385, -.0240, .1560)
o[1].location += o[1].rotation_euler.to_matrix() @ Vector((0, 0, -.0007))                 # the flesh stands a hair out of the skin on both sides
finish(a, {"02_bowl": dict(direction=(-.3, -1, .7), box=((-.055, -.055, .09), (.055, .055, .17)), lens=85)}, hero=(-.45, -1, .35))
