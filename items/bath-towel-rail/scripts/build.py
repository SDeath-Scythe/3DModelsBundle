"""Chrome towel rail with two bath towels, each folded lengthways and hung over it. Back on y = 0. The towels are two separate pieces."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, OUT, ROD = .66, .085, .0095                                     # length of the rail, its distance from the wall, its radius

a = args()
root = start("bath-towel-rail")
chrome = mat("metal_chrome", "#dfe1e3", .07, metal=1)
towel = mat("fabric_towel", "#f1efe9", .95, normal="linen_n.jpg", nstr=.8, sheen=.3)
band = mat("fabric_towel_band", "#d8d0bf", .8, normal="linen_n.jpg", nstr=.4, sheen=.2)

for i, s in enumerate((-1, 1)):                                    # wall plates, arms and end caps
    o = lathe(f"wall_plate_{i+1}", [(0, 0), (.0250, 0), (.0250, .005), (.0225, .0085), (.0115, .0110), (.0095, OUT - .016), (.0140, OUT - .010), (.0150, OUT), (.0140, OUT + .010), (.0090, OUT + .015), (0, OUT + .016)], root, chrome, 40, axis="y")
    o.rotation_euler = (0, 0, math.pi); o.location.x = s * (W / 2 - .026)
rod("rail", ROD, W - .052, (0, -OUT, 0), root, chrome, axis="x")


def hung(n, x, w, front, back, seed):
    """One towel: `front` and `back` are how far it hangs down on either side."""
    r, th = ROD + .0075, .0135; prof = []; NZ = 30
    for i in range(NZ): prof.append((-r, -front + front * i / NZ))
    for i in range(9): prof.append((-r * math.cos(math.pi * i / 8), r * math.sin(math.pi * i / 8)))
    for i in range(1, NZ): prof.append((r, -back * i / (NZ - 1)))
    N, NX = len(prof), 24
    def ring(u, g=0, lo=0, hi=None):
        out = []; hi = N if hi is None else hi
        for sgn, seq in ((1, range(lo, hi)), (-1, range(hi - 1, lo - 1, -1))):
            for i in seq:
                y, z = prof[i]; y0, z0 = prof[max(i - 1, 0)]; y1, z1 = prof[min(i + 1, N - 1)]
                t = Vector((0, y1 - y0, z1 - z0)).normalized(); nn = Vector((0, -t.z, t.y)); down = max(0, -z)
                sway = down * (.018 * math.sin(u * 4.2 + seed) + .012 * noise.noise(Vector((u * 1.6, z * 3, seed))))            # soft long folds, wider towards the hem
                e = min(1, (1 - abs(u)) * 9 + .55); two = .0022 * math.exp(-(u * 14) ** 2)                                      # rounded sides, and the dent of the fold in the middle
                out.append(Vector((x + u * w / 2 * (1 - .05 * math.exp(-down * 9)), -OUT + y - (sway if y < 0 else sway * .3), z)) + nn * (sgn * (th / 2 * e + g) - two))
        return out
    p = empty(f"towel_{n}", root, (0, 0, 0))
    us = [2 * k / NX - 1 for k in range(NX + 1)]
    loft(f"towel_{n}_cloth", [ring(u) for u in us], root, towel, uv=.06, smooth=70, parent=p)
    for j, (lo, hi) in enumerate(((3, 6), (7, 8))):                   # two woven stripes near the hem
        loft(f"towel_{n}_stripe_{j+1}", [ring(u * 1.002, .0006, lo, hi + 1) for u in us], root, band, uv=.06, smooth=70, parent=p)


hung(1, -.148, .262, .56, .50, .6)
hung(2, .140, .262, .53, .50, 3.1)

finish(a, {
    "02_rail": dict(direction=(-.7, -1, .35), box=((-.34, -.12, -.16), (.05, 0, .03)), lens=70),
    "03_hem": dict(direction=(.4, -1, .1), box=((-.30, -.13, -.60), (.0, -.05, -.36)), lens=70),
}, hero=(-.55, -1, .15), lift=.9)
