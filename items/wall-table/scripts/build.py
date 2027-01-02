"""A square table of thick dark walnut that is fixed to the wall or window on one side and stands on one thin black post."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("wall-table")
m, b = walnut("#ffffff"), black(); W, D = .78, .90
box("top", (W, D, .050), (0, -D / 2 - .0005, .7200), root, m, bevel=.006, seg=3, uv=.9)
box("wall_rail", (W - .10, .005, .100), (0, -.0030, .6447), root, b, bevel=.001); box("wall_rail_ledge", (W - .10, .060, .005), (0, -.0358, .6922), root, b, bevel=.001)
for i, x in enumerate((-.26, 0, .26)): lathe(f"screw_{i+1}", [(0, -.0030), (.0060, -.0022), (.0065, 0), (0, 0)], root, steel(), 16, loc=(x, -.0057, .630), axis="y")
rod("post", .019, .6720, (0, -.60, .3530), root, b, 28); lathe("post_head", [(0, .6892), (.065, .6892), (.065, .6946), (0, .6946)], root, b, 40, loc=(0, -.60, 0)); lathe("post_foot", [(0, 0), (.085, 0), (.085, .0060), (.030, .0110), (.0240, .0168), (0, .0168)], root, b, 48, loc=(0, -.60, 0))
finish(a, {"02_closeup_edge": dict(direction=(-.8, -1, .4), box=((-.39, -.9, .6), (0, -.5, .75)), lens=65),
           "03_from_below": dict(direction=(-.6, -1, -.22), box=((-.39, -.9, .35), (.39, 0, .75)), lens=55)}, hero=(-.8, -1, .45), lift=1.2)
