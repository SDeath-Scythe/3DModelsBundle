"""A square table for the terrace: brown teak slats in a wide edge, on a white square post with a flat foot."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("slatted-table")
m, p = teak("#76675c"), paint()
slat_top(.75, .75, .125, .712, .740, 9, root, m)
box("frame_edge", (.730, .730, .020), (0, 0, .7015), root, p, bevel=.002)
box("frame_plate", (.30, .30, .012), (0, 0, .6853), root, p, bevel=.002)
box("post", (.10, .10, .6590), (0, 0, .3497), root, p, bevel=.006, seg=3)
box("foot", (.44, .44, .0140), (0, 0, .0130), root, p, bevel=.004); box("foot_step", (.16, .16, .0060), (0, 0, .0232), root, p, bevel=.002)
for i, (x, y) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))): rod(f"glide_{i+1}", .014, .0060, (x * .19, y * .19, .0030), root, black(), 16)
finish(a, {"02_closeup_top": dict(direction=(-.7, -1, .8), box=((-.38, -.38, .69), (.05, .05, .75)), lens=65),
           "03_closeup_foot": dict(direction=(-.6, -1, .35), box=((-.25, -.25, 0), (.25, .25, .25)), lens=65)}, hero=(-.7, -1, .55))
