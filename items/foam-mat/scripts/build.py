"""A soft floor mat of nine foam squares that lock together, in four quiet colors. 1.5 x 1.5 m, 15 mm thick."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from play import *
a = args()
root = start("foam-mat")
S, n, T = .50, 3, .015; ks = ("cream", "sage", "rose", "sky", "cream", "sage", "mustard", "sky", "cream")
def side(x0, y0, x1, y1, f):                                           # one side with round teeth; f = 1 out, -1 in, 0 straight
    L = math.hypot(x1 - x0, y1 - y0); tx, ty = (x1 - x0) / L, (y1 - y0) / L; nx_, ny_ = ty, -tx; P = [(x0, y0)]
    if f:
        for k in range(5):
            m = L * (k + .5) / 5; w = .020; g = .0006
            for i in range(9): t = math.radians(215 - 250 * i / 8); u = m + (w + (-g if f > 0 else g)) * math.cos(t); v = .014 + w * math.sin(t) * .9; P.append((x0 + tx * u + nx_ * v * f, y0 + ty * u + ny_ * v * f))
    return P
for j in range(n):
    for i in range(n):
        x, y = -S * n / 2 + S * i, -S * n / 2 + S * j; g = .0008; a0, b0, a1, b1 = x + g, y + g, x + S - g, y + S - g
        P = side(a0, b0, a1, b0, 0 if j == 0 else -1) + side(a1, b0, a1, b1, 0 if i == n - 1 else 1) + side(a1, b1, a0, b1, 0 if j == n - 1 else 1) + side(a0, b1, a0, b0, 0 if i == 0 else -1)
        holed(f"square_{j * n + i + 1}", P, [], 0, T, root, foam(ks[j * n + i]), plane="xy", bevel=.002)
finish(a, {"02_teeth": dict(direction=(-.3, -1, 1.2), box=((-.45, -.45, 0), (.0, .0, .02)), lens=65)}, hero=(-.6, -1, .9))
