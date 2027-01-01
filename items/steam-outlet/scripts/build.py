"""The place where the steam comes in: a steel box low on the wall with slots and a brass cup on top for oils. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from spa import *
a = args()
root = start("steam-outlet")
s, dk, br = steel(), dark(), brass(); W, D, H = .36, .15, .26
prism("case", [(0, 0), (0, H), (-D + .04, H), (-D, H - .05), (-D, 0)], -W / 2, W / 2, root, s, plane="yz", bevel=.006, seg=3)
box("slot_back", (W - .09, .0010, .1260), (0, -D - .0006, .0930), root, dk, bevel=0)
boards("slots", 6, (W - .084, .010, .0100), (0, 0, .0220), (0, -D - .0050, .0380), root, s, .002)
ring("slot_frame", rounded_rect(W - .060, .156, .012, 4, (0, .093)), rounded_rect(W - .088, .128, .004, 4, (0, .093)), -D - .0080, -D - .0001, root, s, "xz", .0015)
lathe("cup", [(0, 0), (.030, 0), (.034, .004), (.046, .018), (.050, .026), (.047, .026), (.041, .016), (.028, .006), (0, .005)], root, br, 36, loc=(0, -.055, H - .0005))
bm = bmesh.new()
for i in range(7): leaf(bm, .050, .017, (.012 * math.cos(i * 2.1), -.055 + .012 * math.sin(i * 2.1), H + .012), (0, -28 - 9 * (i % 3), i * 51), i)
from_bm("eucalyptus", bm, root, mat("leaf_eucalyptus", "#8fae98", .6), smooth=60)
finish(a, {"02_cup": dict(direction=(-.4, -1, .8), box=((-.08, -.12, .24), (.08, 0, .33)), lens=75)}, hero=(-.55, -1, .5))
