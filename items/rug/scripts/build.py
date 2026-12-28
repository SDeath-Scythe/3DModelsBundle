"""Bedroom rug with a beige zigzag weave, bound edges and a slightly uneven lie."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, D, T = 2.40, 1.70, .011
BIND = .018

a = args()
root = start("rug")
weave = mat("fabric_rug", "#ffffff", .92, tex="rug_zigzag.jpg", normal="rug_zigzag_n.jpg", nstr=.6)
bind = mat("fabric_rug_edge", "#a8957a", .85, normal="linen_n.jpg", nstr=.5)
under = mat("fabric_rug_back", "#8d8273", .95)

def lie(x, y): return max(0, noise.noise(Vector((x * 1.7, y * 1.7, 2))) * .0035 + noise.noise(Vector((x * 5, y * 4, 5))) * .0012)
nx, ny = 72, 52
bm = bmesh.new(); lay = bm.loops.layers.uv.new("UVMap")
IW, ID = W - 2 * BIND, D - 2 * BIND
top = [[bm.verts.new((x, y, T + lie(x, y) - .0004)) for y in [-ID / 2 + ID * j / ny for j in range(ny + 1)]] for x in [-IW / 2 + IW * i / nx for i in range(nx + 1)]]
bot = [[bm.verts.new((v.co.x, v.co.y, max(0, v.co.z - T + .0006) )) for v in c] for c in top]
def F(q, mi):
    f = bm.faces.new(q); f.material_index = mi
    for l in f.loops: l[lay].uv = (l.vert.co.x / .32, l.vert.co.y / .32)
for i in range(nx):
    for j in range(ny):
        F([top[i][j], top[i + 1][j], top[i + 1][j + 1], top[i][j + 1]], 0)
        F([bot[i][j + 1], bot[i + 1][j + 1], bot[i + 1][j], bot[i][j]], 1)
rim = [(i, 0) for i in range(nx)] + [(nx, j) for j in range(ny)] + [(i, ny) for i in range(nx, 0, -1)] + [(0, j) for j in range(ny, 0, -1)]
for p, q in zip(rim, rim[1:] + rim[:1]):
    F([bot[p[0]][p[1]], bot[q[0]][q[1]], top[q[0]][q[1]], top[p[0]][p[1]]], 0)
from_bm("rug_field", bm, root, [weave, under], keep_uv=True, smooth=60)
# bound edge: a flattened roll all the way round, following the same lie
pts = [Vector(p) for p in rounded_rect(W - BIND, D - BIND, .020, 5)]
line = []
for p, q in zip(pts, pts[1:] + pts[:1]):
    k = max(1, int((q - p).length / .05)); line += [p.lerp(q, i / k) for i in range(k)]
bm = bmesh.new(); N = 14; R_ = []
for i, p in enumerate(line):
    t = (line[(i + 1) % len(line)] - line[i - 1]).normalized(); n = Vector((t.y, -t.x)); z = lie(p.x, p.y)
    R_.append([bm.verts.new((p.x + n.x * math.cos(b) * BIND / 2 * 1.08, p.y + n.y * math.cos(b) * BIND / 2 * 1.08, z + T / 2 + .0006 + math.copysign(abs(math.sin(b)) ** .7, math.sin(b)) * (T / 2 + .0004))) for b in [2 * math.pi * k / N for k in range(N)]])
for i in range(len(R_)):
    A, B = R_[i], R_[(i + 1) % len(R_)]
    for k in range(N): bm.faces.new([A[k], A[(k + 1) % N], B[(k + 1) % N], B[k]])
from_bm("rug_binding", bm, root, bind, uv=.04, smooth=70)

finish(a, {
    "02_closeup_corner": dict(direction=(-.6, -1, .75), box=((-1.2, -.85, 0), (-.8, -.55, .02)), lens=70),
    "03_weave": dict(direction=(-.2, -1, 1.5), box=((-.3, -.2, 0), (.3, .2, .01)), lens=70),
}, hero=(-.55, -1, .85))
