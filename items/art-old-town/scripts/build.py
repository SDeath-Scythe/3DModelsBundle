"""Wide ink drawing of an old town on a hill, in a walnut frame with a thin gold strip and a mount. The picture is our own (tools/make_art.py)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from artframes import *

W, H = 1.40, .82
a = args(); root = start("art-old-town")
walnut = mat("wood_dark", "#6a4c3a", .38, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.25)
framed(root, W, H, walnut, "town", bar=.030, depth=.032, card=(.080, .0825), inner=mat("metal_gold_soft", "#c6a364", .38, metal=1))
finish(a, shots(W, H, .032), hero=(-.45, -1, .12), lift=1.2)
