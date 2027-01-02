"""A flat matt black plate with a low upright edge."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from dishes import *

a = args()
root = start("black-plate")
b = lathe("plate", dish_prof(.130, .019, .117, .0052, .0135), root, matt(), 112, uv=.2)
finish(a, {"02_closeup_rim": dict(direction=(-.5, -1, .45), box=((-.133, -.13, 0), (-.03, 0, .021)), lens=70),
           "03_closeup_side": dict(direction=(-.3, -1, .05), box=((-.133, -.14, 0), (.0, 0, .021)), lens=70)}, hero=(-.45, -1, .75), exposure=.1)
