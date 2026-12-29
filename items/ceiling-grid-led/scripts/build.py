"""Office ceiling section, 2.4 x 2.4 m, with two lights. The visible face is z = 0 and looks down."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from grid import *
a = args()
root = start("ceiling-grid-led")
grid_ceiling(root, "panel")
finish(a, {
    "02_closeup_light": dict(direction=(-.4, -1, -1.0), box=((-1.2, -.6, -.01), (-.6, 0, .02)), lens=60),
    "03_edge": dict(direction=(-.8, -1, -.4), box=((-1.2, -1.2, -.005), (-.8, -.9, .015)), lens=70),
}, hero=(-.55, -1, -.42), lift=2.4)
