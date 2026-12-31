"""The outer corner of `facade-band`: the band turns 90 degrees round the corner of a building. The corner of the walls is at x = 0, y = 0; one arm runs 0.30 m to -X, the other 0.30 m to +Y. The foot is on z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("facade-band-corner")
mitre("band", [(.01, 0), (-.075, 0), (-.075, .05), (-.10, .085), (-.10, .12), (-.13, .15), (-.18, .18), (-.20, .20), (-.20, .27), (.01, .30)], .30, .30, root, white())
mitre("strip", [(-.199, .215), (-.209, .215), (-.209, .255), (-.199, .255)], .30, .30, root, bronze())

finish(a, {
    "02_closeup_corner": dict(direction=(.9, -1, .25), box=((-.1, -.21, 0), (.21, .1, .3)), lens=65),
    "03_from_below": dict(direction=(.8, -1, -.7), lens=60),
}, hero=(.7, -1, .35), lift=4)
