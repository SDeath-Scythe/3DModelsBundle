"""A low round stool covered in white looped wool, on a short oak base."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("round-stool")
m, w = oak(), wool()
lathe("base", [(0, .0042), (.150, .0042), (.155, .008), (.155, .0498), (0, .0498)], root, m, 56); grain_round(bpy.data.objects["base"]); lathe("base_felt", [(0, 0), (.145, 0), (.145, .0040), (0, .0040)], root, black(), 40)
puff("seat", .42, .42, .0500, .430, .075, root, w, n=64, e=2, crown=.008, uv=.35)
P = [(.2100 * math.cos(2 * math.pi * i / 64), .2100 * math.sin(2 * math.pi * i / 64), .340) for i in range(64)]; tube("seam", P, .0042, root, w, 8, closed=True, uv=.35)
finish(a, {"02_closeup_wool": dict(direction=(-.5, -1, .5), box=((-.2, -.21, .25), (.1, .1, .45)), lens=65),
           "03_closeup_base": dict(direction=(-.5, -1, .15), box=((-.2, -.2, 0), (.2, .2, .18)), lens=65)}, hero=(-.7, -1, .45))
