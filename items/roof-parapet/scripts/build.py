"""A low wall for the edge of a roof, 2.4 m long and 1 m high, with a sloping cap. The outer face is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("roof-parapet")
W, H = 2.40, 1.00
wall("wall", W, H, root, stone())
prism("cap", [(-.06, H), (T + .06, H), (T + .06, H + .06), (-.06, H + .10)], -W / 2, W / 2, root, white(), plane="yz", uv=1.2)

finish(a, {
    "02_closeup_cap": dict(direction=(-.9, -1, .3), box=((-1.2, -.06, .7), (-.6, .31, 1.1)), lens=65),
    "03_inside": dict(direction=(.6, 1, .4), lens=60),
}, hero=(-.6, -1, .3))
