"""A section of the white plastered frame that runs along the top of the upper floor, 3.2 m wide. Its inner face slopes, and a line of warm light runs along the inner edge."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("front-frame")
W = 3.20
P = [(.20, 0), (0, 0), (0, .70), (-.55, 1.05), (-.55, 2.25), (-.53, 2.27), (.18, 2.30), (.20, 2.28)]       # (depth, height)
prism("frame", P, -W / 2, W / 2, root, white(), plane="yz", uv=1.2)
box("light_line", (W - .002, .016, .016), (0, -.0085, .6915), root, glow(), bevel=0)
box("light_rail", (W - .004, .020, .010), (0, -.0105, .6780), root, steel(), bevel=0)
finish(a, {"02_closeup_light": dict(direction=(-.6, -1, -.15), box=((-1.62, -.5, .5), (-1.0, 0, 1.1)), lens=65),
           "03_from_below": dict(direction=(-.5, -1, -.35), lens=55)}, hero=(-.7, -1, .1), lift=2.2)
