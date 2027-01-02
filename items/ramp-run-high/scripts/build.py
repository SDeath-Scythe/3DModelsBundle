"""The second half of a ramp in dark granite: it starts at 0.40 m and climbs to 0.80 m over 4.80 m (1 in 12), 1.20 m wide between its kerbs. The low edge is on y = 0 and it climbs towards y +."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from ramp import *

a = args()
root = start("ramp-run-high")
run(root, RISE)
finish(a, {"02_strips": dict(direction=(-.7, -1, .6), box=((-.66, -.02, .35), (.3, .9, .6)), lens=60), "03_side": dict(direction=(-1, -.25, .2), lens=60)}, hero=(-.9, -1, .55))
