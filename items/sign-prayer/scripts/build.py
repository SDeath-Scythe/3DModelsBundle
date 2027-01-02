"""Door sign for the prayer room: a dark round-cornered plate with a brass dome and crescent, and the word PRAYER. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from plates import *
a = args()
root, brass = plate("sign-prayer")
z = C - .030; dome = [(-.0290, z), (.0290, z), (.0290, z + .0060), (.0240, z + .0060)]; N = 16
dome += [(.0240 * math.cos(t) * (1 + .10 * math.sin(2 * t)), z + .0060 + .0330 * math.sin(t) ** .9) for t in (math.pi / 2 * i / N for i in range(1, N))] + [(0, z + .0450)]
dome += [(-x, v) for x, v in dome[-2:3:-1]] + [(-.0240, z + .0060), (-.0290, z + .0060)]; shape("dome", dome, root, brass, .0006)
shape("staff", [(-.0011, z + .0440), (.0011, z + .0440), (.0011, z + .0530), (-.0011, z + .0530)], root, brass, .0002)
c = z + .0615; R_, r, o = .0092, .0076, .0040; out = [(R_ * math.sin(t), c + R_ * math.cos(t)) for t in (math.radians(28 + (332 - 28) * i / 40) for i in range(41))]
P0, P1 = Vector(out[0]), Vector(out[-1]); m0 = (P0 + P1) / 2; half = (P0 - P1).length / 2; cy = m0.y - math.sqrt(r * r - half * half); a0 = math.atan2(P0.x, P0.y - cy)
inn = [(r * math.sin(t), cy + r * math.cos(t)) for t in (-a0 - (2 * math.pi - 2 * a0) * i / 40 for i in range(1, 40))]; shape("crescent", out + inn, root, brass, .0002)
word("PRAYER", root, brass); done(a)
