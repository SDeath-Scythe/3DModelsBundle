"""Hotel double bed: twin divan base in green velvet, white bedding, folded runner with a fan bow.
The bed itself is built by _shared/beds.py. Run from the repo root: python3 items/double-bed/scripts/build.py items/double-bed"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from beds import *

a = args()
bed("double-bed", BW=1.80, BL=2.00, bases=2, knot=(.40, -.62))

finish(a, {
    "02_closeup_bow": dict(direction=(-.25, -1, .75), box=((.0, -.90, .55), (.72, -.35, .72)), lens=70),
    "03_pillows": dict(direction=(-.45, -1, .55), box=((-.85, .45, .60), (.85, 1.0, 1.08)), lens=65),
})
