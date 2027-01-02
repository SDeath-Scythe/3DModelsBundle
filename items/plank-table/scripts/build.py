"""A round outdoor table with a top of six wide light boards, on a white post with a flat round foot."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("plank-table")
m, p = oak(), paint(); R, N, g = .55, 6, .005; w = 2 * R / N
for i in range(N):
    y0, y1 = -R + i * w + g / 2 * (i > 0), -R + (i + 1) * w - g / 2 * (i < N - 1); Y = [y0 + (y1 - y0) * k / 14 for k in range(15)]; X = [math.sqrt(max(0, R * R - y * y)) for y in Y]
    o = [(x, y) for x, y in zip(X, Y)] + [(-x, y) for x, y in list(zip(X, Y))[::-1]]; o = [q for j, q in enumerate(o) if (Vector(q) - Vector(o[j - 1])).length > 1e-4]
    top(f"board_{i+1}", o, .715, .742, root, m, bevel=.003, uv=.9)
for i, x in enumerate((-.27, .27)): box(f"bearer_{i+1}", (.045, .86, .020), (x, 0, .7048), root, p, bevel=.002)
box("bearer_cross", (.4946, .060, .020), (0, 0, .7048), root, p, bevel=.002)
lathe("post", [(0, .0260), (.040, .0260), (.040, .6900), (.085, .6900), (.085, .6946), (0, .6946)], root, p, 40)
lathe("foot", [(0, .0042), (.270, .0042), (.275, .0075), (.272, .0120), (.060, .0200), (.055, .0258), (0, .0258)], root, p, 72)
lathe("foot_felt", [(0, 0), (.250, 0), (.250, .0040), (0, .0040)], root, black(), 48)
finish(a, {"02_closeup_boards": dict(direction=(-.6, -1, .9), box=((-.5, -.55, .7), (.1, .0, .75)), lens=60),
           "03_from_below": dict(direction=(-.5, -1, -.18), box=((-.55, -.55, .3), (.55, .55, .75)), lens=55)}, hero=(-.7, -1, .55))
