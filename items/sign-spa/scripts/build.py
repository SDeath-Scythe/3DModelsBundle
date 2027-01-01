"""Door sign for the spa: a dark round-cornered plate with a lotus in brass and the word SPA. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from plates import *
a = args()
root, brass = plate("sign-spa")
def petal(L, w, t, z0=-.014):
    P = [(0, 0)] + [(w / 2 * math.sin(math.pi * (i / 10) ** .85), L * i / 10) for i in range(1, 10)] + [(0, L)] + [(-w / 2 * math.sin(math.pi * (i / 10) ** .85), L * i / 10) for i in range(9, 0, -1)]
    c, s = math.cos(math.radians(t)), math.sin(math.radians(t)); return [(x * c - z * s, x * s + z * c + C + z0) for x, z in P]
for i, (L, w, t, up) in enumerate(((.040, .0150, 78, 0), (.040, .0150, -78, 0), (.047, .0175, 47, .0006), (.047, .0175, -47, .0006), (.054, .0200, 20, .0012), (.054, .0200, -20, .0012))): shape(f"petal_{i+1}", petal(L * .8, w, t), root, brass, up)
shape("petal_middle", petal(.046, .017, 0), root, brass, .0020)
shape("water", moved(rounded_rect(.070, .0032, .0015, 4), 0, C - .024), root, brass); shape("water_short", moved(rounded_rect(.040, .0032, .0015, 4), 0, C - .031), root, brass)
word("SPA", root, brass)
done(a)
