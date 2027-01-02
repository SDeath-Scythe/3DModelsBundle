"""A round walnut table on one thick drum of upright wooden ribs."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("ribbed-drum-table")
m = walnut()
grain_round(top("top", circle(.45, 96), .707, .742, root, m, bevel=.009, seg=4, uv=.9))
lathe("drum_core", [(0, .0202), (.222, .0202), (.222, .7068), (0, .7068)], root, mat("wood_shadow", "#3a241a", .8), 48)
bm = bmesh.new(); N = 42
for i in range(N):
    t = 2 * math.pi * i / N; b = bmesh.new(); bm_cyl(b, .0150, .0230, .7040, 12, bev=.003); bm_join(bm, b, Matrix.Translation((.232 * math.cos(t), .232 * math.sin(t), 0)))
from_bm("drum_ribs", bm, root, m, smooth=45, grain="z", uv=.8)
lathe("drum_foot", [(0, 0), (.236, 0), (.240, .003), (.240, .0200), (0, .0200)], root, m, 64)
finish(a, {"02_closeup_ribs": dict(direction=(-.5, -1, .2), box=((-.25, -.25, .3), (.25, .1, .72)), lens=65),
           "03_closeup_top": dict(direction=(-.5, -1, .9), box=((-.45, -.45, .7), (.1, .1, .75)), lens=60)}, hero=(-.7, -1, .45))
