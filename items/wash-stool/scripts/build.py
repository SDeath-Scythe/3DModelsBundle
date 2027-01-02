"""A round stool of pale stone to sit on while washing before prayer, 0.34 m across and 0.40 m high, with a groove for the water."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

a = args()
root = start("wash-stool")
st = mat("marble_cream", "#ffffff", .30, tex="marble_cream.jpg", coat=.3); rub = mat("rubber_dark", "#26282a", .8); b = mat("brass_brushed", "#c8a45c", .28, metal=1)
lathe("foot", [(0, 0), (.130, 0), (.130, .012), (0, .012)], root, rub, 48); lathe("body", [(0, .0124), (.142, .0124), (.148, .020), (.150, .060), (.138, .120), (.122, .200), (.126, .270), (.146, .322), (.154, .340), (0, .340)], root, st, 64)
lathe("band", [(.150, .3404), (.1565, .3404), (.1565, .3500), (.150, .3500)], root, b, 64, closed=True) if False else cyl("band", .1560, .0096, (0, 0, .3404), root, b, 64, .001)
lathe("seat", [(0, .3504), (.160, .3504), (.168, .356), (.170, .376), (.166, .392), (.156, .400), (.140, .398), (.110, .394), (0, .390)], root, st, 64)
finish(a, {"02_seat": dict(direction=(-.4, -1, .8), box=((-.17, -.17, .32), (.17, .17, .4)), lens=65)}, hero=(-.5, -1, .5))
