"""One thick oak wall shelf on two hidden steel pins, with a slim wall plate that shows from below."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("open-shelf")
import facade
W, D, T = 1.20, .250, .040; o, k = oak(), steel(); P = empty("board_part", root, (0, 0, 0)); xs = (-.40, .40); r = .0075
b = box("board", (W, D - .0062, T), (0, -D / 2 - .0031, -T / 2), root, o, bevel=.002, grain="x", parent=P)
facade.cut(b, [[(x - r, -T / 2 - r), (x + r, -T / 2 - r), (x + r, -T / 2 + r), (x - r, -T / 2 + r)] for x in xs], -.190, .010)            # room for the two pins
box("wall_plate", (W - .100, .0060, T - .010), (0, -.0030, -T / 2), root, k, bevel=.0008)
for i, x in enumerate(xs): rod(f"pin_{i+1}", .0070, .170, (x, -.0910, -T / 2), root, k, 16, bev=.001, axis="y")
for i, x in enumerate((-.50, 0, .50)): rod(f"screw_{i+1}", .0045, .0016, (x, -.0067, -T / 2), root, k, 14, axis="y")
finish(a, {"02_closeup_end": dict(direction=(-1, -.8, .3), box=((-.6, -.25, -.04), (-.4, 0, 0)), lens=65),
           "03_board_slid_off": dict(direction=(-.7, -1, .9), box=((-.6, -.45, -.04), (.25, 0, 0)), lens=50, pose=(0,))}, hero=(-.5, -1, .30), lift=1.5)
