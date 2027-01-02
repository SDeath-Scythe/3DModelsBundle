"""The side of the white plastered frame, going up beside the glass. Its inner face slopes and carries the line of warm light."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("front-frame-side")
H = 3.40
P = [(0, .20), (0, 0), (-.24, -.55), (-.63, -.55), (-.64, -.54), (-.64, .20)]                              # (x, depth) seen from above
prism("frame", P, 0, H, root, white(), plane="xy", uv=1.2)
box("light_line", (.016, .016, H - .402), (-.0085, -.0295, .401 + (H - .402) / 2), root, glow(), bevel=0)
box("light_rail", (.010, .020, H - .404), (-.0215, -.0605, .401 + (H - .404) / 2), root, steel(), bevel=0)
finish(a, {"02_closeup_light": dict(direction=(.7, -1, .15), box=((-.3, -.5, .3), (.02, 0, .8)), lens=65),
           "03_from_above": dict(direction=(.5, -1, 1.1), box=((-.7, -.6, 2.8), (.05, .2, 3.4)), lens=60)}, hero=(.7, -1, .2), lift=.3)
