"""Big blue exercise ball with shallow rings."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

a = args()
root = start("exercise-ball")
R = .325
rub = mat("rubber_blue", "#1f6fb5", .42, coat=.15)
plug = mat("plug_white", "#d9dde0", .5)
N = 180
pr = []
for i in range(N + 1):
    t = math.pi * i / N - math.pi / 2
    r = R - (.0022 * max(0, math.cos(t * 26)) ** 6 if abs(t) < math.radians(62) else 0)
    z = r * math.sin(t)
    pr.append((max(0, r * math.cos(t)) if 0 < i < N else 0, max(z, -R + .006) + R - .006))        # it sits a little flat on the floor
pr = [p for i, p in enumerate(pr) if i == 0 or p[1] > .0001 or pr[i + 1][1] > .0001]
lathe("ball", pr, root, rub, 96, smooth=60)
lathe("plug", [(0, -.002), (.009, -.002), (.009, .0012), (.007, .0025), (0, .0025)], root, plug, 24, loc=(0, -math.cos(math.radians(25)) * R, R - .006 + math.sin(math.radians(25)) * R), rot=(math.radians(65), 0, 0))
finish(a, {
    "02_closeup_rings": dict(direction=(-.4, -1, .5), box=((-.15, -.33, .30), (.15, -.1, .55)), lens=75),
    "03_floor": dict(direction=(-.5, -1, .15), box=((-.2, -.25, 0), (.2, .1, .12)), lens=75),
}, hero=(-.5, -1, .4))
