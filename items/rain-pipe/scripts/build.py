"""A red painted pipe that runs up the side of the building, one floor high, held by three brackets, with a coupling and a valve."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("rain-pipe")
H, Y, R_ = RISE, -.096, .038; red = mat("paint_red", "#b5322a", .38, coat=.25)
cyl("pipe", R_, H, (0, Y, 0), root, red, 32)
for z in (.55, 2.10, 3.70):
    n = {.55: "low", 2.10: "middle", 3.70: "high"}[z]
    lathe(f"clamp_{n}", [(R_ + .0004, -.018), (R_ + .006, -.018), (R_ + .006, .018), (R_ + .0004, .018), (R_ + .0004, -.018)], root, steel(), 32, loc=(0, Y, z))
    box(f"bracket_{n}", (.024, -Y - R_ - .0100, .024), (0, (Y + R_) / 2 + .0000, z), root, steel(), bevel=.002); prism(f"wall_plate_{n}", rounded_rect(.070, .090, .008, 3, (0, z)), -.0054, 0, root, steel(), bevel=.001)
for z in (1.28, 2.92): lathe(f"coupling_{'low' if z < 2 else 'high'}", [(R_ + .0004, -.045), (R_ + .010, -.045), (R_ + .012, -.040), (R_ + .012, .040), (R_ + .010, .045), (R_ + .0004, .045), (R_ + .0004, -.045)], root, red, 32, loc=(0, Y, z))
lathe("valve_body", [(0, -.030), (.030, -.030), (.030, -.125), (.040, -.126), (.040, -.150), (0, -.150)][::-1], root, red, 24, loc=(0, Y, .95), axis="y")
lathe("valve_wheel", [(.046, -.172), (.056, -.178), (.066, -.172), (.066, -.164), (.056, -.158), (.046, -.164), (.046, -.172)], root, black(), 32, loc=(0, Y, .95), axis="y"); rod("valve_stem", .008, .036, (0, Y - .164, .95), root, steel(), 14, axis="y")
for i in range(4): t = math.pi / 2 * i; tube(f"valve_spoke_{i+1}", [(.006 * math.cos(t), Y - .168, .95 + .006 * math.sin(t)), (.050 * math.cos(t), Y - .168, .95 + .050 * math.sin(t))], .0045, root, black(), 8)
finish(a, {"02_closeup_valve": dict(direction=(-.7, -1, .3), box=((-.1, -.32, .8), (.1, 0, 1.1)), lens=70),
           "03_closeup_bracket": dict(direction=(-1, -.6, .3), box=((-.08, -.16, 1.95), (.08, 0, 2.25)), lens=70)}, hero=(-.6, -1, .2))
