"""A section of terrace floor, 2.4 m square, in large pale grey tiles with fine joints."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("terrace-tiles")
G, N, J = 2.40, 3, .005; p = G / N; rnd = random.Random(4)
box("joints", (G, G, .020), (0, 0, -.0135), root, grout(), bevel=0)
tones = [stone(), mat("stone_grey_b", "#b6b3ad", .62, normal="paint_n.jpg", nstr=.10), mat("stone_grey_c", "#c4c1bb", .70, normal="paint_n.jpg", nstr=.10)]
for i in range(N):
    for k in range(N): box(f"tile_{i+1}_{k+1}", (p - J, p - J, .012), ((i - 1) * p, (k - 1) * p, -.006), root, tones[(i * 2 + k) % 3], bevel=.0015, uv=rnd.choice((.7, .9, 1.1)))
finish(a, {"02_closeup_joint": dict(direction=(-.5, -1, .7), box=((-.6, -.6, -.02), (-.2, -.2, 0)), lens=70),
           "03_closeup_edge": dict(direction=(-.8, -1, .35), box=((-1.2, -1.2, -.03), (-.8, -.9, 0)), lens=70)}, hero=(-.6, -1, .8))
