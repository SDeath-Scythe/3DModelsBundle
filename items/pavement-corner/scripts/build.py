"""A rounded corner of brick pavement with its kerb, 2.7 m on each side. The surface is z = 0 and the road lies 0.12 m lower. The rounded corner points to the front left (-X, -Y); the straight sides behind it join `pavement`."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *

a = args()
root = start("pavement-corner")
S, R, K = 1.35, 2.2, .15
def edge(o, n=12): r = R - o; c = (-S + R, -S + R); return [(c[0] + r * math.cos(t), c[1] + r * math.sin(t)) for t in (math.pi + math.pi / 2 * i / n for i in range(n + 1))]
full = [(S, S), (-S + K, S)] + edge(K) + [(S, -S + K)]
bm = bmesh.new(); f = bm.faces.new([bm.verts.new((*p, 0)) for p in full]); f.normal_update(); f.normal.z < 0 and f.normal_flip(); l_ = bm.loops.layers.uv.new("UVMap")
for l in f.loops: l[l_].uv = ((l.vert.co.x + 1.2) / 1.6, (l.vert.co.y + 1.2) / 1.6)
bmesh.ops.triangulate(bm, faces=bm.faces); from_bm("bricks", bm, root, brick(), smooth=0, keep_uv=True)
prism("slab", full, -.12, -.004, root, concrete(), plane="xy")
a_, b_ = [(-S, S)] + edge(0) + [(S, -S)], [(-S + K, S)] + edge(K) + [(S, -S + K)]
P = [(1, -.18), (0, -.18), (0, -.045), (.16, -.004), (.3, 0), (1, 0)]
bm = bmesh.new(); V = [[bm.verts.new((p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t, z)) for t, z in P] for p, q in zip(a_, b_)]
for r, q in zip(V, V[1:]): [bm.faces.new((r[i], r[(i + 1) % 6], q[(i + 1) % 6], q[i])) for i in range(6)]
bm.faces.new(V[0][::-1]); bm.faces.new(V[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); from_bm("kerb", bm, root, concrete(), smooth=30)

finish(a, {
    "02_closeup_kerb": dict(direction=(-1, -1, .5), box=((-1.35, -1.35, -.12), (-.4, -.4, 0)), lens=65),
    "03_from_above": dict(direction=(0, -.05, 1), lens=60),
}, hero=(-.8, -1, .7))
