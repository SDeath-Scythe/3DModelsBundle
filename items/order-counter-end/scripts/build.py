"""The rounded corner that joins two lines of the order counter: a quarter round with the same upright ribs and stone top."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("order-counter-end")
R, H = .70, 1.05; m = paint("#ece6da"); st = mat("stone_grey", "#d9d4ca", .35, tex="marble_cream.jpg"); r = R - .030; n = 21
def quarter(q, k=32): return [(-q * math.cos(math.pi / 2 * i / k), -q * math.sin(math.pi / 2 * i / k)) for i in range(k + 1)]
P = []
for i in range(n):
    for j in range(8 + (i == n - 1)):
        t = math.pi * j / 8; w = math.pi / 2 * (i + .5 - .485 * math.cos(t)) / n; q = r - .0248 * (1 - math.sin(t)); P.append((-q * math.cos(w), -q * math.sin(w)))
prism("ribs", P + quarter(r - .070)[::-1], .0802, H - .0402, root, m, plane="xy", smooth=40)
prism("foot", quarter(r - .0475) + quarter(r - .0925)[::-1], 0, .080, root, mat("foot_dark", "#4b4742", .7), plane="xy", smooth=40)
o = oak()
for i, z in enumerate((.090, .400, .720)): top(f"shelf_{i+1}", quarter(r - .0706) + [(-.0004, -.0406), (-.0406, -.0406), (-.0406, -.0004)], z - .011, z + .011, root, o, bevel=0)
box("post", (.040, .040, H - .0404), (-.0202, -.0202, (H - .0404) / 2), root, o, bevel=.001)
top("stone_top", quarter(R + .020, 48) + [(0, 0)], H - .040, H, root, st, bevel=.004)
finish(a, {"02_closeup_ribs": dict(direction=(-1, -1, .6), box=((-.70, -.70, .75), (-.35, -.35, 1.05)), lens=60),
           "03_staff_side": dict(direction=(1, .8, .45), box=((-.70, -.70, 0), (0, 0, 1.05)), lens=50)}, hero=(-1, -.95, .45))
