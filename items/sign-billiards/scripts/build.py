"""Door sign for the billiard room: a dark round-cornered plate with an eight ball and a cue in brass and the word BILLIARDS. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from plates import *
a = args()
root, brass = plate("sign-billiards")
frame("ball", circle(.0290, -.006, C + .006), circle(.0165, -.006, C + .006), root, brass)
letters("eight", "8", .0270, root, brass, (-.006, -.0113, C + .006), res=6)
t = math.radians(38); u, n = Vector((math.cos(t), math.sin(t))), Vector((-math.sin(t), math.cos(t))); o = Vector((.009, C - .031))
shape("cue", [tuple(o + u * s + n * w) for s, w in ((-.058, -.0032), (.062, -.0014), (.062, .0014), (-.058, .0032))], root, brass)
word("BILLIARDS", root, brass, .0175)
done(a)
