"""A tall mirror with an arched top and a thin brass frame, 1 m wide and 1.9 m high. It stands on the floor and leans on the wall."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("arch-floor-mirror")
W, H, R, r0 = 1.00, 1.90, .50, .07; t = math.asin(.24 / H)
def line(d, n=36, k=7):
    a, r = W / 2 - d, r0 - d; P = [(a * math.cos(math.pi * i / n), H - R + a * math.sin(math.pi * i / n)) for i in range(n + 1)]
    return P + [(-W / 2 + r0 - r * math.cos(u), r0 - r * math.sin(u)) for u in [math.pi / 2 * i / k for i in range(k + 1)]] + [(W / 2 - r0 + r * math.sin(u), r0 - r * math.cos(u)) for u in [math.pi / 2 * i / k for i in range(k + 1)]]
p = empty("lean", root, (0, -.24, .0006)); p.rotation_euler = (-t, 0, 0)
brass = mat("metal_brass", "#b08d57", .28, metal=1); A, B = line(.011), line(0); bm = bmesh.new()
V = [[bm.verts.new((*q[:1], y, q[1])) for q, y in ((u, -.030), (v, -.030), (v, 0), (u, 0))] for u, v in zip(A, B)]
for i in range(len(V)):
    for j in range(4): bm.faces.new((V[i][j], V[i][(j + 1) % 4], V[(i + 1) % len(V)][(j + 1) % 4], V[(i + 1) % len(V)][j]))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces); from_bm("frame", bm, root, brass, smooth=40, parent=p)
prism("glass", line(.0105), -.0240, -.0180, root, mat("mirror", "#e9eceb", .02, metal=1), plane="xz", parent=p)
prism("back_board", line(.0105), -.0170, -.0030, root, oak("#c9a884"), plane="xz", uv=.9, grain="z", parent=p)
finish(a, {"02_closeup_top": dict(direction=(-.6, -1, .1), box=((-.5, -.1, 1.35), (.2, 0, 1.92)), lens=65),
           "03_closeup_foot": dict(direction=(-.8, -1, .35), box=((-.52, -.28, 0), (-.1, 0, .40)), lens=65)}, hero=(-.6, -1, .1))
