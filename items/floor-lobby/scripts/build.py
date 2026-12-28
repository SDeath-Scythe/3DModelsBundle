"""Lobby floor section: large polished cream marble tiles. The walking surface is z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

S = .80                                # tile size
NX, NY = 3, 3                          # 2.4 x 2.4 m section
BED = .012                             # grout bed under the tiles

a = args()
root = start("floor-lobby")
tile = mat("marble_cream", "#ffffff", .08, tex="marble_cream.jpg", coat=.5)
grout = mat("grout_light", "#c9c4ba", .9)
def tiles(prefix, x0, y0, nx, ny, s, m, joint=.0025, t=.010, uv=1.2, seed=1, skip=None):
    """Loose tiles with real joints; each one is cut from another part of the stone picture."""
    import random
    rnd = random.Random(seed)
    for i in range(nx):
        for j in range(ny):
            o = box(f"{prefix}_{i+1}_{j+1}", (s - joint, s - joint, t), (x0 + s * (i + .5), y0 + s * (j + .5), -t / 2), root, m, bevel=.0009, uv=uv)
            du, dv, r = rnd.random(), rnd.random(), rnd.randrange(4)
            for l in o.data.uv_layers[0].data:
                u, v = l.uv
                for _ in range(r): u, v = -v, u
                l.uv = (u + du, v + dv)

tiles("tile", -NX * S / 2, -NY * S / 2, NX, NY, S, tile)
box("grout_bed", (NX * S, NY * S, BED), (0, 0, -.0016 - BED / 2), root, grout, bevel=0)

finish(a, {
    "02_closeup_joint": dict(direction=(-.5, -1, .7), box=((-.12, -.12, -.01), (.12, .12, 0)), lens=75),
    "03_edge": dict(direction=(-.8, -1, .3), box=((-1.2, -1.2, -.014), (-.8, -.9, 0)), lens=75),
}, hero=(-.6, -1, .7))
