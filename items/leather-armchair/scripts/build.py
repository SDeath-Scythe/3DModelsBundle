"""Black leather armchair with a button tufted back cushion and slim chrome legs. It matches the leather sofa."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

from leather import *
a = args()
root = start("leather-armchair")
leather_seat(root, 1)
finish(a, {
    "02_closeup_buttons": dict(direction=(-.4, -1, .4), box=((-.3, .0, .42), (.3, .3, .86)), lens=65),
    "03_leg": dict(direction=(-.7, -1, .2), box=((-.46, -.43, 0), (-.1, -.1, .35)), lens=65),
}, hero=(-.55, -1, .38))
