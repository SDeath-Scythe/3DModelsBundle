"""Honey wood plank floor section, 2.4 x 2.4 m. The walking surface is z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

import random
S, PW, T = 2.40, .20, .009                                # section, plank width, plank thickness
a = args()
root = start("floor-wood")
tones = [mat(f"wood_honey_{i+1}", c, .34, tex="wood_honey.jpg", normal="wood_orange_n.jpg", nstr=.12, coat=.15) for i, c in enumerate(("#f6f0e8", "#ebe0d2", "#ffffff"))]
dark = mat("joint_brown", "#8a6236", .8)
rnd = random.Random(4)
n = round(S / PW)
for i in range(n):
    y = -S / 2 + PW * (i + .5)
    cut = [-S / 2, *sorted([-S / 2 + S * (((i * .37) % 1) * .5 + .02 + .0), -S / 2 + S * (((i * .37) % 1) * .5 + .52)]), S / 2]
    cut = [c for j, c in enumerate(cut) if j in (0, 3) or .15 < c + S / 2 < S - .15]
    pieces = list(zip(cut, cut[1:])); look = [(rnd.randrange(3), rnd.random(), rnd.random()) for _ in pieces]
    # the last plank of a row runs on into the first one of the next section: same tone, same grain
    (t0, u0, v0), first, last = look[0], pieces[0], pieces[-1]
    look[-1] = (t0, u0, v0 - (first[1] - first[0] + last[1] - last[0]) / 2)
    for j, (x0, x1) in enumerate(pieces):
        tone, du, dv = look[j]
        e0, e1 = (0 if x0 == -S / 2 else .0006), (0 if x1 == S / 2 else .0006)
        o = box(f"plank_{i+1}_{j+1}", (x1 - x0 - e0 - e1, PW - .0012, T), ((x0 + e0 + x1 - e1) / 2, y, -T / 2), root, tones[tone], bevel=0, uv=1.0, grain="x")
        for l in o.data.uv_layers[0].data: l.uv.x += du; l.uv.y += dv
box("underlay", (S - .002, S, .012), (0, 0, -.0014 - .006), root, dark, bevel=0)
finish(a, {
    "02_closeup_planks": dict(direction=(-.5, -1, .7), box=((-.25, -.25, -.01), (.25, .25, 0)), lens=70),
    "03_edge": dict(direction=(-.8, -1, .3), box=((-1.2, -1.2, -.014), (-.8, -.9, 0)), lens=75),
}, hero=(-.6, -1, .7))
