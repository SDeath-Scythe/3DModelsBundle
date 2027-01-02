"""A low speckled stoneware plate with an upright edge, its lip left iron brown."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from dishes import *

a = args()
root = start("speckled-plate")
speckled_plate(root)
finish(a, {"02_closeup_rim": dict(direction=(-.5, -1, .45), box=((-.138, -.13, 0), (-.03, 0, .020)), lens=70),
           "03_closeup_side": dict(direction=(.5, -1, .08), box=((0, -.14, 0), (.136, .0, .018)), lens=70)}, hero=(-.45, -1, .75))
