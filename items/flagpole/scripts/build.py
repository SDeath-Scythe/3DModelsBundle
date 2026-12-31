"""A 7 m white flagpole with a gold ball, a rope and a plain flag that waves. Put any flag or logo on the cloth."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *

a = args()
root = start("flagpole")
import numpy as np
pole = mat("metal_white", "#f1f0ec", .35, metal=.2)
gold = mat("metal_gold", "#d9a441", .28, metal=1)
box("base", (.50, .50, .12), (0, 0, .06), root, granite(), bevel=.008)
lathe("flange", [(.049, .120), (.120, .120), (.120, .136), (.112, .142), (.062, .146), (.056, .190), (.049, .196)], root, galv(), 40)
lathe("pole", [(0, .120), (.050, .120), (.050, 1.6), (.028, 6.93), (0, 6.94)], root, pole, 32, smooth=40)
lathe("ball", [(0, 6.92), (.030, 6.92), (.034, 6.94)] + [(.075 * math.sin(math.radians(t)), 7.01 - .075 * math.cos(math.radians(t))) for t in range(30, 181, 15)], root, gold, 28, smooth=60)
tube("rope", [(.058, -.012, 1.15), (.050, -.010, 3.0), (.040, -.008, 5.0), (.034, -.006, 6.84)], .004, root, mat("rope", "#e6dfcf", .9), 6)
box("cleat", (.016, .026, .14), (.060, -.006, 1.15), root, galv(), bevel=.004)
# the cloth: held along the pole, and the wave grows towards its free end
W, H, X0, Z0, nx, ny = 1.65, 1.05, .045, 5.72, 40, 14
bm = bmesh.new(); V = []
for k in range(2):
    G = []
    for j in range(ny + 1):
        r = []
        for i in range(nx + 1):
            u, v = i / nx, j / ny; amp = .20 * u ** .7; ph = 9.0 * u - .9 * v
            y = amp * math.sin(ph) + .05 * u * math.sin(4.1 * u + 2 * v); x = X0 + W * (u - .055 * u * (1 - math.cos(ph)) * .5); z = Z0 + H * v - .16 * u ** 1.6 * (1 - .35 * v)
            r.append(bm.verts.new((x, y + (k - .5) * .004, z)))
        G.append(r)
    V.append(G)
for G in V:
    for j in range(ny):
        for i in range(nx): bm.faces.new([G[j][i], G[j][i + 1], G[j + 1][i + 1], G[j + 1][i]])
edge = [(0, i) for i in range(nx)] + [(j, nx) for j in range(ny)] + [(ny, i) for i in range(nx, 0, -1)] + [(j, 0) for j in range(ny, 0, -1)]
for p, q in zip(edge, edge[1:] + edge[:1]): bm.faces.new([V[0][p[0]][p[1]], V[0][q[0]][q[1]], V[1][q[0]][q[1]], V[1][p[0]][p[1]]])
from_bm("flag", bm, root, mat("flag_cloth", "#8c2f39", .85, normal="linen_n.jpg", nstr=.25), smooth=60, uv=.25)
for i, z in enumerate((Z0 + .03, Z0 + H - .03)): lathe(f"clip_{i+1}", [(.030, z - .008), (.052, z - .008), (.052, z + .008), (.030, z + .008)], root, galv(), 20)

finish(a, {
    "02_closeup_flag": dict(direction=(-.4, -1, .1), box=((-.1, -.2, 5.5), (1.7, .2, 7.1)), lens=60),
    "03_foot": dict(direction=(-.6, -1, .4), box=((-.25, -.25, 0), (.25, .25, .5)), lens=65),
}, hero=(-.5, -1, .1))
