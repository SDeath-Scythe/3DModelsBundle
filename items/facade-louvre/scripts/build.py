"""Outside wall section of white horizontal boards, 1.2 m wide and one floor high. The outer face of the boards is just in front of y = 0. Sections stack without a break."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("facade-louvre")
W, N = 1.20, 10
P = FL / N
wall("wall", W, FL, root, grey(), y0=.05)
for i in range(N):                                # each board leans out at its foot, so it throws a shadow on the next one
    z = P * i + .02
    prism(f"board_{i+1}", [(.0505, z), (-.10, z), (-.10, z + .035), (-.02, z + P - .055), (.0505, z + P - .055)], -W / 2, W / 2, root, white(), plane="yz", uv=1.2)

finish(a, {
    "02_closeup_boards": dict(direction=(-.8, -1, .15), box=((-.6, -.1, 1.2), (.1, .1, 2.0)), lens=65),
    "03_from_below": dict(direction=(-.4, -1, -.5), box=((-.6, -.1, 1.8), (.6, .1, 3.2)), lens=60),
}, hero=(-.6, -1, .15))
