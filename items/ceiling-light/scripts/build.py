"""Round ceiling light with a frosted cover and a chrome rim. It hangs from the ceiling at z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

R = .165

a = args()
root = start("ceiling-light")
chrome = mat("metal_chrome", "#dfe1e3", .07, metal=1)
glow = mat("light_cover", "#fff6e6", .5, emit="#ffeccd", estr=1.6)
white = mat("metal_white", "#e9e8e5", .4)
lathe("back_plate", [(0, -.0002), (R - .010, -.0002), (R - .010, -.012), (0, -.012)], root, white, 64)
lathe("rim", [(R - .0098, -.0002), (R, -.0010), (R + .002, -.006), (R + .002, -.022), (R - .002, -.027), (R - .0098, -.027), (R - .0098, -.0002)], root, chrome, 72)
lathe("cover", [(0, -.0125), (R - .0100, -.0125), (R - .0100, -.030)] + [((R - .010) * math.cos(t), -.030 - .048 * math.sin(t)) for t in [math.radians(9 * i) for i in range(1, 10)]] + [(0, -.078)], root, glow, 72)

finish(a, {
    "02_closeup_rim": dict(direction=(-.6, -1, -.4), box=((-.17, -.17, -.08), (0, 0, 0)), lens=70),
    "03_low": dict(direction=(-.2, -1, -.15), box=((-.17, -.17, -.08), (.17, .17, 0)), lens=65),
}, hero=(-.5, -1, -.6), lift=5)
