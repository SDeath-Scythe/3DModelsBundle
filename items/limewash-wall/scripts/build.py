"""A section of inside wall, 2.4 m wide and 3.9 m high, with a soft cloudy coat of grey-green limewash. Sections join without a visible line."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("limewash-wall")
lime_wall(2.40, root)
finish(a, {"02_closeup_limewash": dict(direction=(-.5, -1, .1), box=((-.6, 0, 1.1), (.6, .1, 2.1)), lens=60),
           "03_closeup_foot": dict(direction=(-.9, -1, .35), box=((-1.2, 0, 0), (-.4, .12, .6)), lens=60)}, hero=(-.55, -1, .12))
