"""The brass bowl that people pour water with in a hammam: ribbed, with a flat rim and a raised button in its middle. 0.21 m across."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from spa import *
a = args()
root = start("hammam-bowl")
br = brass(); d = .0040
lobed("bowl", [(0, 0, 0), (.040, 0, 0), (.046, .0030, 0), (.066, .0150, d * .8), (.086, .0340, d), (.0960, .0520, d * .5), (.0990, .0600, 0), (.1060, .0618, 0), (.1060, .0636, 0), (.0980, .0634, 0), (.0945, .0520, d * .5), (.0842, .0345, d), (.0645, .0165, d * .8), (.046, .0046, 0), (.034, .0044, 0), (.0300, .0085, 0), (.022, .0115, 0), (0, .0120, 0)], 24, root, br, 192)
ring("rim_line", ngon(.1045, 64), ngon(.1030, 64), .0637, .0643, root, br)
lathe("middle", [(0, .0110), (.0150, .0110), (.0160, .0125), (.0120, .0150), (.0060, .0172), (0, .0180)], root, br, 40)
finish(a, {"02_inside": dict(direction=(-.3, -.7, 1.2), box=((-.10, -.10, 0), (.10, .10, .064)), lens=75)}, hero=(-.5, -1, .8))
