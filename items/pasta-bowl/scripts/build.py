"""A deep round well in a wide, slightly raised rim, in white speckled stoneware."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from dishes import *

a = args()
root = start("pasta-bowl")
wide_bowl(root)
finish(a, {"02_closeup_rim": dict(direction=(-.6, -1, .5), box=((-.138, -.13, .01), (-.02, 0, .056)), lens=70),
           "03_closeup_side": dict(direction=(-.3, -1, .06), box=((-.138, -.14, 0), (.03, 0, .056)), lens=65)}, hero=(-.45, -1, .70))
