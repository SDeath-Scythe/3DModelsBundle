"""A round walnut table on three thick round wooden posts that stand close together."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("three-post-table")
m = walnut()
grain_round(top("top", circle(.50, 96), .707, .742, root, m, bevel=.009, seg=4, uv=.9))
lathe("plate", [(0, .6950), (.300, .6950), (.300, .7068), (0, .7068)], root, m, 64)
for i in range(3):
    t = math.radians(90 + 120 * i); x, y = .165 * math.cos(t), .165 * math.sin(t)
    lathe(f"post_{i+1}", [(0, .0042), (.082, .0042), (.086, .0080), (.086, .6948), (0, .6948)], root, m, 48, loc=(x, y, 0), uv=.7, grain="z"); lathe(f"post_felt_{i+1}", [(0, 0), (.076, 0), (.076, .0040), (0, .0040)], root, black(), 32, loc=(x, y, 0))
finish(a, {"02_closeup_posts": dict(direction=(-.5, -1, .1), box=((-.3, -.3, 0), (.3, .3, .74)), lens=60),
           "03_closeup_top": dict(direction=(-.5, -1, .9), box=((-.5, -.5, .7), (.1, .1, .75)), lens=60)}, hero=(-.7, -1, .4))
