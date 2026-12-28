"""Corridor floor section: speckled grey tiles between two dark red marble borders. Sections join end to end along Y. Surface at z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, L = 1.80, 2.40                      # corridor width, section length
BORDER = .150
S = .30
BED = .012

a = args()
root = start("floor-corridor")
tile = mat("tile_speckled", "#ffffff", .18, tex="tile_speckled.jpg", coat=.3)
red = mat("marble_red", "#ffffff", .14, tex="marble_red.jpg", coat=.4)
grout = mat("grout_grey", "#a49c94", .9)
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

NX, NY = round((W - 2 * BORDER) / S), round(L / S)
tiles("tile", -NX * S / 2, -L / 2, NX, NY, S, tile, uv=.9)
for sx, s in ((-1, "left"), (1, "right")):
    for j in range(4):
        o = box(f"border_{s}_{j+1}", (BORDER - .0025, L / 4 - .0025, .010), (sx * (W / 2 - BORDER / 2), -L / 2 + L / 4 * (j + .5), -.005), root, red, bevel=.0009, uv=.8)
        for l in o.data.uv_layers[0].data: l.uv.x += .37 * j + .19 * sx; l.uv.y += .23 * j
box("grout_bed", (W, L, BED), (0, 0, -.0016 - BED / 2), root, grout, bevel=0)

finish(a, {
    "02_closeup_border": dict(direction=(-.5, -1, .7), box=((-.90, -.5, -.01), (-.5, -.2, 0)), lens=70),
    "03_edge": dict(direction=(.8, -1, .3), box=((.55, -1.2, -.014), (.9, -.9, 0)), lens=75),
}, hero=(-.55, -1, .7))
