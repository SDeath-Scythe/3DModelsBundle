"""A dining chair with a round woolly seat and a round woolly back that has a hole in its middle, on four dark wooden legs."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("doughnut-chair")
m, w = walnut(), wool()
puff("seat", .48, .48, .395, .485, .040, root, w, n=56, e=2, crown=.016)
grain_round(lathe("seat_ring", [(.150, .355), (.224, .355), (.230, .361), (.230, .3945), (.150, .3945), (.150, .355)], root, m, 56))
L = [(-1, -1), (1, -1), (-1, 1), (1, 1)]
for (x, y), n in zip(L, ("front_left", "front_right", "back_left", "back_right")):
    leg(f"leg_{n}", (x * .185, -.180, 0) if y < 0 else (x * .180, .172, 0), (x * .147, -.147, .3930) if y < 0 else (x * .140, .185, .640), .0155, .0200, root, m, n=20)
R0, R1, T = .030, .195, .050; o = []
for i in range(13): t = math.pi * i / 12; o.append((R1 - T + T * math.sin(t), -T * math.cos(t)))
for i in range(9): t = math.pi * i / 8; o.append((R0 + .034 - .034 * math.sin(t), T * .94 * math.cos(t)))
o.append(o[0]); lathe("back", o, root, w, 56, loc=(0, 0, 0), axis="y", uv=.35)
b = bpy.data.objects["back"]; b.data.transform(Matrix.Translation((0, .196, .695)) @ Matrix.Rotation(math.radians(-7), 4, "X"))
finish(a, {"02_closeup_back": dict(direction=(-.7, -1, .25), box=((-.2, .1, .5), (.2, .25, .9)), lens=65),
           "03_closeup_seat": dict(direction=(-.5, -1, .5), box=((-.25, -.25, .3), (.25, .2, .5)), lens=65)}, hero=(-.7, -1, .45))
