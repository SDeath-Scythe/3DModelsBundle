"""A white moulded band that runs along an outside wall between two floors, 2.4 m long. The back is on y = 0 and the foot on z = 0. Sections sit side by side without a break."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("facade-band")
L = 2.40
prism("band", [(.01, 0), (-.075, 0), (-.075, .05), (-.10, .085), (-.10, .12), (-.13, .15), (-.18, .18), (-.20, .20), (-.20, .27), (.01, .30)], -L / 2, L / 2, root, white(), plane="yz", uv=1.2)
prism("strip", [(-.199, .215), (-.209, .215), (-.209, .255), (-.199, .255)], -L / 2, L / 2, root, bronze(), plane="yz", uv=1.2)

finish(a, {
    "02_closeup_end": dict(direction=(-1, -.6, .2), box=((-1.2, -.2, 0), (-.8, 0, .3)), lens=65),
    "03_from_below": dict(direction=(-.4, -1, -.6), lens=60),
}, hero=(-.7, -1, .3), lift=4)
