"""One pale stone step, 1.2 m wide and 15 cm high. Its tread stands out a little over the riser. Set them in a row and on top of each other."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("terrace-step")
W = 1.20
box("riser", (W - .0030, .300, .1196), (0, -.150, .0598), root, stone(), bevel=.001, uv=1.1)
box("tread", (W - .0030, .324, .030), (0, -.162, .1350), root, stone(), bevel=.004, seg=3, uv=.8)
for i in range(3): box(f"grip_{i+1}", (W - .100, .006, .0012), (0, -.276 - .016 * i, .15055), root, mat("grip_dark", "#4a4844", .8), bevel=0)
finish(a, {"02_closeup_edge": dict(direction=(-.8, -1, .45), box=((-.6, -.33, 0), (-.3, 0, .16)), lens=70),
           "03_closeup_grip": dict(direction=(-.4, -1, .9), box=((-.3, -.33, .1), (.1, -.1, .16)), lens=70)}, hero=(-.6, -1, .5))
