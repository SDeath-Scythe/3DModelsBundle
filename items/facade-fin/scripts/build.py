"""An upright bronze blade for an outside wall, one floor high, held off the wall by two brackets. The back is on y = 0. Sections stack without a break."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("facade-fin")
prism("blade", [(-.022, -.06), (-.026, -.205), (-.014, -.225), (-.010, -.24), (.010, -.24), (.014, -.225), (.026, -.205), (.022, -.06)], 0, FL, root, bronze(), plane="xy", bevel=0, uv=1.2)
for i, z in enumerate((FL / 4, FL * 3 / 4)):          # the same distance apart all the way up a stack
    box(f"arm_{i+1}", (.036, .075, .10), (0, -.030, z), root, dark(), bevel=0)
    box(f"plate_{i+1}", (.13, .012, .20), (0, -.004, z), root, dark(), bevel=0)

finish(a, {
    "02_closeup_bracket": dict(direction=(-1, -.7, .3), box=((-.1, -.25, .55), (.1, 0, 1.05)), lens=65),
    "03_from_below": dict(direction=(-.6, -1, -.5), lens=60),
}, hero=(-.9, -1, .2), lift=4)
