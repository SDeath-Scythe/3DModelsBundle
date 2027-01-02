"""A small round light set flush in the paving, with a steel ring and a bright glass."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("ground-uplight")
lathe("ring", [(.046, .0005), (.066, .0005), (.066, .0030), (.062, .0052), (.050, .0052), (.046, .0035), (.046, .0005)], root, steel(), 48)
lathe("glass", [(0, .0006), (.0458, .0006), (.0458, .0030), (.030, .0042), (0, .0046)], root, glow(), 40)
lathe("can", [(0, -.110), (.050, -.110), (.056, -.100), (.056, .0004), (0, .0004)], root, black(), 40)
for i in range(3): t = 2 * math.pi * i / 3; rod(f"screw_{i+1}", .0032, .0012, (.056 * math.cos(t), .056 * math.sin(t), .0057), root, black(), 12)
finish(a, {"02_closeup_glass": dict(direction=(-.5, -1, .9), box=((-.07, -.07, -.005), (.07, .07, .006)), lens=75),
           "03_closeup_can": dict(direction=(-.6, -1, .15), lens=65)}, hero=(-.6, -1, .75))
