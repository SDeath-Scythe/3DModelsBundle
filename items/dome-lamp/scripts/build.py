"""A wide white hanging lamp, 52 cm across, like a smooth pebble that is open below. Its rim dips on one side."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("dome-lamp")
R, H, L, n = .26, .33, -1.12, 64; shade = mat("shade_plaster", "#f1ece0", .82, normal="paint_n.jpg", nstr=.07); k = black()
def ring(u, d):                                                                          # u: 0 on top, 1 at the rim; d: how far inside the outer face
    a = math.pi * .62 * u; r = max(.004, (R - d) * (math.sin(a) ** .92 if a < math.pi / 2 else 1 - .42 * (a - math.pi / 2) ** 2)); z = L + .05 + (H - .05) * (.5 + .5 * math.cos(a * 1 / .62)) - d * (1 - u)
    return [Vector((r * math.cos(t) * 1.04 + .016 * (1 - u), r * math.sin(t) * .97, z - .055 * u ** 1.5 * math.cos(t - .5))) for t in [2 * math.pi * i / n for i in range(n)]]
U = [.05 + .93 * i / 27 for i in range(28)]
loft("shade", [ring(u, 0) for u in U] + [ring(1, .0005), ring(1.008, .004), ring(1, .0075)] + [ring(u, .008) for u in U[::-1]], root, shade, cap=True, smooth=80)
zt = max(p.z for p in ring(.05, 0))
lathe("neck", [(0, zt - .004), (.020, zt - .004), (.020, zt + .014), (.008, zt + .030), (0, zt + .030)], root, k, 24, (.016, 0, 0))
rod("cord", .0026, -zt - .048, (.016, 0, (zt + .028 - .020) / 2), root, k, 10)
lathe("ceiling_cup", [(0, -.026), (.030, -.026), (.046, -.020), (.050, -.010), (.050, 0), (0, 0)], root, k, 40, (.016, 0, 0))
zb = zt - .085; rod("bulb_holder", .018, zt - zb - .004, (.016, 0, (zt - .004 + zb) / 2), root, k, 20, .002)
lathe("bulb", [(0, zb - .080)] + [(.036 * math.sin(q), zb - .044 - .036 * math.cos(q)) for q in [math.pi * .76 * i / 14 for i in range(1, 15)]] + [(.018, zb + .002), (0, zb + .002)], root, mat("globe_lit", "#fff3df", .25, emit="#ffdcae", estr=4), 32, (.016, 0, 0))
finish(a, {"02_closeup_top": dict(direction=(-.5, -1, .55), box=((-.27, -.26, -1.10), (.27, .26, -.78)), lens=65),
           "03_from_below": dict(direction=(-.4, -1, -.9), box=((-.27, -.26, -1.12), (.27, .26, -.80)), lens=60)}, hero=(-.5, -1, -.12), lift=2.5)
