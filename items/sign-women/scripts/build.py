"""Door sign for the women's toilet: a dark round-cornered plate with a brass figure. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("sign-women")
dark = mat("plate_dark", "#22262b", .38, coat=.3)
brass = mat("brass_brushed", "#c8a45c", .28, metal=1)
W, H = .160, .220
prism("back_box", rounded_rect(W - .012, H - .012, .010, 5), -.0050, 0, root, dark)
prism("plate", rounded_rect(W, H, .016, 8), -.0110, -.0052, root, dark, bevel=.0015, seg=3)
cyl("head", .0130, .0032, (0, -.0140, .068), root, brass, 40, bev=.0006, axis="y")
def soft(half, n=6):
    """Outline from its right half, top to bottom, as (x, z, corner radius); the left half is its mirror image."""
    P = [*half, *[(-x, z, r) for x, z, r in reversed(half) if x > 0]]; P = [p for p in P]; out = []
    for i, (x, z, r) in enumerate(P):
        p, a, b = Vector((x, z)), Vector(P[i - 1][:2]), Vector(P[(i + 1) % len(P)][:2])
        if r <= 0: out.append((x, z)); continue
        u, v = (a - p).normalized(), (b - p).normalized(); s, e = p + u * r, p + v * r
        out += [tuple(s * (1 - t) ** 2 + p * 2 * t * (1 - t) + e * t ** 2) for t in (k / n for k in range(n + 1))]
    return out
prism("figure", soft([(.0225, .046, .0070), (.0408, -.0065, .0042), (.0312, -.0105, .0042), (.0180, .029, .0010), (.0157, .029, .0010), (.0305, -.036, .0040), (.0150, -.036, .0010), (.0150, -.084, .0050), (.0015, -.084, .0050), (.0015, -.036, .0010)]), -.0140, -.0108, root, brass, bevel=.0005)
finish(a, {
    "02_closeup": dict(direction=(-.5, -1, .3), box=((-.05, -.014, -.01), (.05, 0, .09)), lens=80),
    "03_side": dict(direction=(-1, -.4, .2), box=((-.08, -.014, -.11), (.08, 0, .11)), lens=80),
}, hero=(-.5, -1, .2))
