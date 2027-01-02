"""A ramp in dark granite, 1.20 m wide between its kerbs, that climbs 0.40 m over 4.80 m (1 in 12), with rough strips across. The low edge is on y = 0 and it climbs towards y +."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from ramp import *

a = args()
root = start("ramp-run")
run(root, 0)
finish(a, {"02_strips": dict(direction=(-.7, -1, .6), box=((-.66, -.02, 0), (.3, .9, .15)), lens=60), "03_side": dict(direction=(-1, -.25, .2), lens=60)}, hero=(-.9, -1, .55))
