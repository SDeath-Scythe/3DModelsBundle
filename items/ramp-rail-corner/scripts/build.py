"""The handrail of a ramp's flat part, in satin steel: two rails at 0.90 m and 0.65 m round a corner, 1.50 m one way and 1.32 m the other. The corner is at x = 0, y = 0; it runs to x + and to y +."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from ramp import *

a = args()
root = start("ramp-rail-corner")
m = steel(); A, B = 1.44, 1.29                                      # the two arms, from the middle of the kerb
for i, (x, y) in enumerate(((.10, 0), (.72, 0), (1.34, 0), (0, .10), (0, .66), (0, 1.22)), 1): post(f"post_{i}", x, y, 0, .842, root, m)
handrail("rail_high", [(A, 0, .822), (0, 0, .822), (0, B, .822)], root, m); o = .055
handrail("rail_low", [(A, o, .572), (o, o, .572), (o, B, .572)], root, m, .0190)
for i, (x, y) in enumerate(((.72, 0), (1.34, 0)), 1): rod(f"bracket_{i}", .0070, .050, (x, .030, .572), root, m, 12, axis="y")
for i, (x, y) in enumerate(((0, .66), (0, 1.22)), 3): rod(f"bracket_{i}", .0070, .050, (.030, y, .572), root, m, 12, axis="x")
finish(a, {"02_corner": dict(direction=(.8, 1, .5), box=((-.05, -.05, .5), (.4, .4, .88)), lens=65)}, hero=(.9, 1, .5))
