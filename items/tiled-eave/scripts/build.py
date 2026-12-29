"""Green tiled eave on carved cedar brackets that runs round the courtyard, 1.80 m wide."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from moorish import *
a = args()
root = start("tiled-eave")
eave("", -.9, .9, root, (-.675, -.225, .225, .675))
finish(a, {"02_tiles": dict(direction=(-.5, -1, .5), box=((-.5, -.9, .1), (.1, -.4, .5)), lens=70), "03_brackets": dict(direction=(-.6, -1, -.35), box=((-.8, -.9, 0), (0, 0, .4)), lens=60)}, hero=(-.6, -1, .45), lift=1.0)
