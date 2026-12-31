"""Chrome towel ring on a wall plate, with a folded hand towel. Back on y = 0. The ring hangs on its own pivot."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

R = .085

a = args()
root = start("towel-ring")
chrome = mat("metal_chrome", "#dfe1e3", .07, metal=1)
towel = mat("fabric_towel", "#f1efe9", .95, normal="linen_n.jpg", nstr=.8, sheen=.3)

o = lathe("wall_plate", [(0, 0), (.0260, 0), (.0260, .005), (.0235, .0085), (.0120, .0110), (.0100, .040), (.0135, .046), (.0140, .056), (.0115, .060), (0, .061)], root, chrome, 40, axis="y"); o.rotation_euler = (0, 0, math.pi)
rg = empty("ring", root, (0, -.051, -.004))
tube("ring_bar", [(R * math.sin(t), 0, -R - .0095 + R * math.cos(t)) for t in [2 * math.pi * i / 64 for i in range(64)]], .0050, root, chrome, 14, closed=True, parent=rg)
# towel folded over the bottom of the ring
zb = -2 * R - .0095
w = .165
def fold(name, r, lf, lb, th, w, seed):
    prof = []                                         # centre line in (y, z): front edge up, over the bar, down the back
    for i in range(18): prof.append((-r, zb - lf + lf * i / 18))
    for i in range(9): prof.append((-r * math.cos(math.pi * i / 8), zb + r * math.sin(math.pi * i / 8)))
    for i in range(1, 18): prof.append((r, zb - lb * i / 17))
    n, NX = len(prof), 26
    rings = []
    for k in range(NX + 1):
        u = 2 * k / NX - 1
        ring = []
        for sgn, seq in ((1, range(n)), (-1, range(n - 1, -1, -1))):
            for i in seq:
                y, z = prof[i]
                y0, z0 = prof[max(i - 1, 0)]; y1, z1 = prof[min(i + 1, n - 1)]
                t = Vector((0, y1 - y0, z1 - z0)).normalized(); nn = Vector((0, t.z, -t.y)) * -1
                hang = max(0, zb - z)
                gather = 1 - .20 * math.exp(-hang * 16)              # pinched where it passes through the ring
                wav = .0045 * math.sin(u * 7 + seed) * math.exp(-hang * 7) + .0035 * noise.noise(Vector((u * 2, z * 9, seed)))
                e = min(1, (1 - abs(u)) * 9 + .45)
                p = Vector((u * w / 2 * gather, y + (wav if y < 0 else -wav), z)) + nn * (sgn * th / 2 * e)
                ring.append(p)
        rings.append(ring)
    return loft(name, rings, root, towel, uv=.06, smooth=70, parent=rg)
fold("towel", .0140, .26, .22, .0120, w, 1)

both_sides("towel")
finish(a, {
    "02_closeup_ring": dict(direction=(-.6, -1, .3), box=((-.10, -.08, -.20), (.10, 0, .03)), lens=75),
    "03_side": dict(direction=(1, -.35, .1), box=((-.05, -.09, -.46), (.05, 0, .03)), lens=70),
}, hero=(-.5, -1, .12), lift=1.2)
