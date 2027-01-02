"""A white grab rail for a bathroom wall, 0.60 m long, with two round plates. Turned upright it is a pole to hold on to. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from ramp import *

a = args()
root = start("grab-rail")
w, m = mat("rail_white", "#f4f4f1", .30, coat=.3), steel()
handrail("rail", [(-.30, -.008, 0), (-.30, -.070, 0), (.30, -.070, 0), (.30, -.008, 0)], root, w, .0165)
for i, x in enumerate((-.30, .30), 1): o = lathe(f"plate_{i}", [(0, 0), (.040, 0), (.040, .004), (.036, .009), (.0165, .011)], root, m, 40, axis="y"); o.rotation_euler = (0, 0, math.pi); o.location.x = x
finish(a, {"02_plate": dict(direction=(-.7, -1, .4), box=((-.34, -.09, -.05), (-.15, 0, .05)), lens=70)}, hero=(-.6, -1, .4))
