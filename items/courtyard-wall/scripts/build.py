"""Plain plaster wall for the gallery round the courtyard, 1.80 m wide and 3.60 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from moorish import *
a = args()
root = start("courtyard-wall")
bm = bmesh.new(); bm_box(bm, (BAY, .12, WALL_H), (0, .06, WALL_H / 2)); from_bm("wall", bm, root, mat("lime_plaster", "#dcc3a0", .55, normal="paint_n.jpg", nstr=.15), uv=.9)
box("carved_line", (BAY, .020, .050), (0, -.010, WALL_H - .025), root, plaster(), bevel=.005)
finish(a, {"02_plaster": dict(direction=(-.5, -1, .2), box=((-.5, 0, 3.0), (.3, .1, 3.6)), lens=70)}, hero=(-.5, -1, .15))
