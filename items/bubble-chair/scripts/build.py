"""A chunky armchair with no corners: one thick padded white band makes the back and the arms and runs down to the floor as legs."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("bubble-chair")
w = wool(); W, D = .74, .68
P = arc_path(W - .13, D - .17, .590, y0=D / 2 - .065, zf=.560, square=3.0, n=7); T_ = [.062 * math.sin(math.pi / 2 * i / 8) for i in range(1, 9)]
P = [Vector((P[0].x, P[0].y - q, .560)) for q in T_[::-1]] + P + [Vector((P[-1].x, P[-1].y - q, .560)) for q in T_]; M_ = len(P) - 1
def sec(t):
    u = abs(2 * t - 1); k = max(0, min(1, (u - .55) / .40)); k = k * k * (3 - 2 * k); h = .330 - .150 * k; j = min(round(t * M_), M_ - round(t * M_)); e = max(.12, math.cos(math.pi / 2 * max(0, 8 - j) / 8))
    return [(x * e, y * (.35 + .65 * e) - h / 2 + .165) for x, y in rounded_rect(.130, h, .060, 7)]
sweep("back_and_arms", P, sec, root, w, uv=.4, smooth=80)
for s, n in ((-1, "left"), (1, "right")):
    loft(f"leg_{n}", [[Vector((s * (W / 2 - .065) + x, yc + y, z)) for x, y in rounded_rect(.126 * f, d * f, .058 * f, 7)] for z, yc, d, f in ((.0022, -.215, .25, .55), (.008, -.215, .25, .84), (.030, -.213, .25, .98), (.10, -.205, .245, 1), (.24, -.185, .225, 1), (.42, -.188, .215, 1), (.54, -.188, .210, 1), (.61, -.186, .205, .98), (.645, -.180, .190, .80))], root, w, cap=True, dome=.0015, smooth=80, uv=.4)
loft("leg_back", [[Vector((x, .225 + y, z)) for x, y in rounded_rect(.30 * f, .12 * f, .055 * f, 7)] for z, f in ((.0022, .6), (.008, .88), (.030, 1), (.300, 1), (.450, .90))], root, w, cap=True, dome=0, smooth=80, uv=.4)
puff("seat", .505, .560, .245, .440, .065, root, w, n=64, e=4.5, crown=.020, c=(0, -.035), uv=.4)
top("leg_felt", rounded_rect(.10, .04, .015, 4, (0, .225)), 0, .0020, root, black(), bevel=0)
for s, n in ((-1, "left"), (1, "right")): top(f"leg_felt_{n}", rounded_rect(.05, .10, .015, 4, (s * (W / 2 - .066), -.215)), 0, .0020, root, black(), bevel=0)
finish(a, {"02_closeup_arm": dict(direction=(-1, -.9, .5), box=((-.38, -.34, .3), (-.1, .1, .75)), lens=65),
           "03_closeup_back": dict(direction=(.6, 1, .3), box=((-.37, .1, .2), (.37, .34, .76)), lens=60)}, hero=(-.75, -1, .5))
