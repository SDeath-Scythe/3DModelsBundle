"""Two white ledges, one above the other, that run along an outside wall between floors. 3 m long. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("facade-ledge")
L = 3.00
def ledge(n, d, z, t, m): prism(n, [(.02, z), (-d, z), (-d - .03, z + .03), (-d - .03, z + t), (.02, z + t + .03)], -L / 2, L / 2, root, m, plane="yz", uv=1.2)
ledge("ledge_low", .30, 0, .13, white())
prism("neck", [(.010, .159), (-.12, .148), (-.12, .32), (.010, .32)], -L / 2, L / 2, root, taupe(), plane="yz", uv=1.2)
ledge("ledge_high", .46, .32, .13, white())

finish(a, {
    "02_closeup_end": dict(direction=(-1, -.7, .25), box=((-1.5, -.5, 0), (-1.0, 0, .5)), lens=65),
    "03_from_below": dict(direction=(-.5, -1, -.6), lens=60),
}, hero=(-.7, -1, .3), lift=1.6)
