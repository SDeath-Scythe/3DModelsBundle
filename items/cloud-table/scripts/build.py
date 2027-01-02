"""A white dining table with a soft wavy outline like a cloud, on three thick round legs."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("cloud-table")
p = paint(); K = [(.79, .06), (.68, .36), (.40, .45), (.08, .315), (-.22, .44), (-.50, .42), (-.635, .265), (-.77, .10), (-.74, -.18), (-.50, -.34), (-.14, -.275), (.14, -.43), (.46, -.46), (.70, -.33), (.715, -.12)]
o = [(v.x, v.y) for v in smooth_path([(x, y, 0) for x, y in K], 9, closed=True)]
top("top", o, .695, .745, root, p, bevel=.018, seg=5)
for i, (x, y) in enumerate(((-.44, .05), (.36, .17), (.36, -.20))):
    lathe(f"leg_{i+1}", [(0, .0042), (.082, .0042), (.088, .0100), (.088, .6800), (.096, .6948), (0, .6948)], root, p, 48, loc=(x, y, 0)); lathe(f"leg_felt_{i+1}", [(0, 0), (.078, 0), (.078, .0040), (0, .0040)], root, black(), 32, loc=(x, y, 0))
finish(a, {"02_closeup_edge": dict(direction=(-.6, -1, .6), box=((-.5, -.45, .6), (.3, -.1, .75)), lens=65),
           "03_closeup_legs": dict(direction=(-.5, -1, .12), box=((.1, -.35, 0), (.6, .3, .74)), lens=60)}, hero=(-.7, -1, .6))
