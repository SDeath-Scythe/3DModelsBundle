"""A round gold arch with flowers and leaves down one side and at the foot of the other. 2.1 m wide, 2.35 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from party import *
a = args()
root = start("flower-arch")
g = gold(); R0, Z = 1.02, 1.28; r = random.Random(3)
for k, y in ((1, -.10), (2, .10)): tube(f"hoop_{k}", [(R0 * math.cos(t), y, Z + R0 * math.sin(t)) for t in (2 * math.pi * i / 120 for i in range(120))], .0160, root, g, 16, closed=True)
for i in range(16): t = 2 * math.pi * (i + .5) / 16; rod(f"rung_{i+1}", .0070, .168, (R0 * math.cos(t), 0, Z + R0 * math.sin(t)), root, g, 14, axis="y")
for s in (-1, 1):
    box(f"foot_{'left' if s < 0 else 'right'}", (.060, .62, .022), (s * .55, 0, .0112), root, g, bevel=.004)
    for q in (-1, 1): h = Z - math.sqrt(R0 ** 2 - .55 ** 2) - .012; cyl(f"foot_post_{1 if s < 0 else 2}_{1 if q < 0 else 2}", .0140, h - .0230, (s * .55, q * .10, .0226), root, g, 20)
def run(a0, a1, n, w0, w1):
    P = []
    for i in range(n):
        u = i / (n - 1); t = math.radians(a0 + (a1 - a0) * u + r.uniform(-2, 2)); w = (w0 + (w1 - w0) * u) * r.uniform(.5, 1); f = r.uniform(-2.0, 2.0)
        o = Vector((math.cos(t), 0, math.sin(t))); d = (o * math.cos(f) * .9 + Vector((0, -1, 0)) * abs(math.sin(f) + .5)).normalized()
        P.append((Vector((R0 * math.cos(t), -.06, Z + R0 * math.sin(t))) + d * w, d))
    return P
flowers("big_side", run(82, 205, 72, .05, .24), root, 2, (.10, .17), green=1.8, leafs=(.10, .19)); flowers("low_side", run(-62, -18, 24, .20, .06), root, 5, (.09, .15), green=1.8, leafs=(.10, .17))
finish(a, {"02_flowers": dict(direction=(-.3, -1, .1), box=((-1.25, -.3, 1.3), (-.5, .1, 2.2)), lens=70)}, hero=(-.45, -1, .15))
