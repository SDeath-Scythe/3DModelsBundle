"""Two seat black leather sofa with button tufted back cushions and slim chrome legs."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

from leather import *
a = args()
root = start("leather-sofa")
leather_seat(root, 2)
finish(a, {
    "02_closeup_buttons": dict(direction=(-.4, -1, .4), box=((-.66, .0, .42), (.0, .3, .86)), lens=65),
    "03_leg": dict(direction=(-.7, -1, .2), box=((-.85, -.43, 0), (-.5, -.1, .35)), lens=65),
}, hero=(-.5, -1, .38))
