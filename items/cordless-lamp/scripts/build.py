"""A small white table lamp without a cable: round foot, slim stem and a short drum head that shines down."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("cordless-lamp")
p = paint()
lathe("foot", [(0, 0), (.046, 0), (.049, .002), (.049, .016), (.046, .021), (.034, .026), (.026, .034), (.0215, .050), (.0195, .100), (.0172, .160), (.0160, .1998), (0, .1998)], root, p, 48)
lathe("light", [(0, .2000), (.046, .2000), (.046, .2110), (0, .2110)], root, glow("#ffe2b8", 5), 48)
lathe("head", [(.0464, .1960), (.0500, .1960), (.0525, .1985), (.0525, .2480), (.0500, .2520), (.0440, .2540), (0, .2545), (0, .2112), (.0464, .2112), (.0464, .1960)], root, p, 56)
lathe("button", [(0, .2546), (.007, .2546), (.007, .2556), (.0055, .2562), (0, .2562)], root, steel(), 20)
box("charging_socket", (.010, .0030, .0045), (0, .0488, .0090), root, black(), bevel=.0012)
finish(a, {"02_closeup_head": dict(direction=(-.6, -1, .2), box=((-.055, -.055, .17), (.055, .055, .26)), lens=70),
           "03_from_below": dict(direction=(-.5, -1, -.25), box=((-.055, -.055, .14), (.055, .055, .25)), lens=70)}, hero=(-.6, -1, .35))
