"""A small wooden chair with a back shaped like a bear's head. 0.32 x 0.32 m, 0.56 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from play import *
a = args()
root = start("play-chair")
wd, c = wood(), paint("sky"); H = .28
loft("seat", [[(x * k, y * k, z) for x, y in rounded_rect(.320, .310, .070, 8)] for k, z in ((.97, H - .022), (1, H - .017), (1, H - .006), (.975, H))], root, c, smooth=50)
for i, (x, y) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))): tube(f"leg_{i+1}", [(x * .150, y * .145, .0100), (x * .112, y * .108, H - .0240)], .0150, root, wd, 18); lathe(f"foot_{i+1}", [(0, 0), (.016, 0), (.018, .003), (.0165, .012), (0, .012)], root, dark(), 20, loc=(x * .1508, y * .1458, 0))
b = empty("back", root, (0, .135, H + .0002)); b.rotation_euler = (math.radians(-9), 0, 0); P = [(-.095, 0), (.095, 0)]
for i in range(41):                                                    # a round head with two ears
    t = math.radians(-35 + 250 * i / 40); r_ = .128; 
    for e in (55, 125): r_ = max(r_, (lambda q: .128 * math.cos(q) + math.sqrt(max(0, .046 ** 2 - (.128 * math.sin(q)) ** 2)) if abs(.128 * math.sin(q)) < .046 and math.cos(q) > 0 else 0)(t - math.radians(e)))
    P.append((r_ * math.cos(t), .150 + r_ * math.sin(t)))
holed("back_board", P, [], -.010, .010, root, c, bevel=.005, parent=b)
for s in (-1, 1): lathe(f"ear_{1 if s < 0 else 2}", [(0, 0), (.022, 0), (.022, -.0014), (0, -.0014)], root, paint("cream"), 28, axis="y", loc=(s * .0735, -.0102, .2548), parent=b); lathe(f"eye_{1 if s < 0 else 2}", [(0, 0), (.0075, 0), (.0060, -.0020), (0, -.0026)], root, dark(), 20, axis="y", loc=(s * .040, -.0102, .168), parent=b)
o = lathe("nose_patch", [(0, 0), (.036, 0), (.036, -.0016), (0, -.0016)], root, paint("cream"), 36, axis="y", loc=(0, -.0102, .126), parent=b); lathe("nose", [(0, 0), (.011, 0), (.009, -.0022), (0, -.0030)], root, dark(), 20, axis="y", loc=(0, -.0120, .136), parent=b)
tube("smile", smooth_path([(-.014, -.0124, .118), (-.007, -.0124, .1135), (0, -.0124, .118), (.007, -.0124, .1135), (.014, -.0124, .118)], 4), .0012, root, dark(), 6, parent=b)
finish(a, {"02_back": dict(direction=(-.25, -1, .2), box=((-.14, .1, .3), (.14, .2, .58)), lens=75)}, hero=(-.5, -1, .5))
