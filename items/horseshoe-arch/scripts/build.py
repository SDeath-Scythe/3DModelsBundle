"""One bay of an arcade: a horseshoe arch in carved plaster, 1.80 m wide. It stands on two columns."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from moorish import *
a = args()
root = start("horseshoe-arch")
R_, CZ = .74, .36
T = THICK / 2; ws = plaster()
ring = [(R_, -T + .030), (R_, T - .030)]
bm = bmesh.new(); n = 72                                                    # the underside, a little rounded towards both faces
rows = [(R_ + .012, T), (R_ + .003, T - .003), (R_, T - .012), (R_, -T + .012), (R_ + .003, -T + .003), (R_ + .012, -T)]
V = [[bm.verts.new((x, -y, z)) for x, z in arc(r, CZ, n)] for r, y in rows]
for p, q in zip(V, V[1:]):
    for i in range(n): bm.faces.new((q[i], q[i + 1], p[i + 1], p[i]))
from_bm("arch_underside", bm, root, ws, smooth=50, uv=.4).data.flip_normals()      # seen from below, inside the arch
prof = [(.012, T), (.040, T), (.046, T - .010), (.058, T - .010), (.064, T), (.100, T), (.106, T - .004), (.110, T - .020)]
strips("arch_ring", [(arc(R_ + d, CZ, n), y) for d, y in prof], root, ws, smooth=50, uv=.4)
hw, top = BAY / 2, TOP; o = arc(R_ + .110, CZ, n)
def frame(i): return around(o, CZ, hw - i, top - i)
cf = strips("carved_field", [(o, T - .020), (frame(.050), T - .020)], root, carved(), smooth=0, uv=.45)
for p in cf.data.polygons:                                                   # a star over the crown, and the same in both corners
    for li in p.loop_indices: v = cf.matrix_basis @ cf.data.vertices[cf.data.loops[li].vertex_index].co; cf.data.uv_layers.active.data[li].uv = (v.x / .30 + .5, (v.z - 1.45) / .30)
strips("frame", [(frame(.050), T - .020), (frame(.050), T - .002), (frame(.048), T), (frame(.004), T), (frame(0), T - .004)], root, ws, smooth=20, uv=.4)
bm = bmesh.new(); bm_box(bm, (BAY, THICK - .008, .0005), (0, 0, TOP - .00025))
xs = arc(R_, CZ, n)[0][0]
for s in (-1, 1):
    bm_box(bm, (.0005, THICK - .008, TOP), (s * (BAY / 2 - .00025), 0, TOP / 2)); bm_box(bm, (BAY / 2 - xs, THICK - .008, .0005), (s * (BAY / 2 + xs) / 2, 0, .00025))
from_bm("top_and_ends", bm, root, ws, uv=.4)
finish(a, {
    "02_carving": dict(direction=(.35, -1, .15), box=((.35, -.16, .9), (.9, .1, 1.5)), lens=80),
    "03_foot_and_underside": dict(direction=(-.7, -1, .35), box=((.45, -.16, 0), (.9, .15, .5)), lens=70),
}, hero=(-.55, -1, .25))
