"""Hotel single bed: green velvet divan, white bedding, folded runner with a small fan bow.
The bed itself is built by _shared/beds.py. Run from the repo root: python3 items/single-bed/scripts/build.py items/single-bed"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from beds import *

a = args()
bed("single-bed", BW=1.00, BL=2.00, bases=1, knot=(.17, -.62), bow=.72)

finish(a, {
    "02_closeup_bow": dict(direction=(-.25, -1, .75), box=((-.08, -.90, .55), (.45, -.35, .72)), lens=70),
    "03_pillows": dict(direction=(-.45, -1, .55), box=((-.45, .45, .60), (.45, 1.0, 1.08)), lens=65),
})
