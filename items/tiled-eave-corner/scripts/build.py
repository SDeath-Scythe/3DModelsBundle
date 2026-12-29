"""Inside corner of the green tiled eave, where two runs meet in a valley."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from moorish import *
a = args()
root = start("tiled-eave-corner")
def part(tag, mirror):
    for o in eave(tag, E0, E1, root, (-.675,), first=not mirror):             # the next straight piece brings the first cover on that side
        apply_mods(o); me = o.data; bm = bmesh.new(); bm.from_mesh(me); bm.transform(o.matrix_basis); o.matrix_basis = Matrix()
        r = bmesh.ops.bisect_plane(bm, geom=[*bm.verts, *bm.edges, *bm.faces], plane_co=Vector((-1, 1, 0)).normalized() * (.060 if o.name.endswith('tiles') else 0), plane_no=Vector((1, -1, 0)).normalized(), clear_outer=True)
        bmesh.ops.dissolve_degenerate(bm, dist=1e-5, edges=bm.edges)               # the cut stays open: the other half lies against it
        if not bm.verts: bpy.data.objects.remove(o); continue
        if mirror: bm.transform(Matrix(((0, 1, 0, 0), (1, 0, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)))); bmesh.ops.reverse_faces(bm, faces=bm.faces)
        bm.to_mesh(me); bm.free()
part("back_", False); part("side_", True)
bm = bmesh.new(); V = []                                                     # the valley: an open trough that takes the water of both roofs
for t in (E0 - .010, E1 - .02):
    z = .200 + RISE_ * (t - E0) / (E1 - E0) + .050; V.append([bm.verts.new((t + .075 * math.cos(b) / math.sqrt(2), t - .075 * math.cos(b) / math.sqrt(2), z - .055 * math.sin(b))) for b in [math.pi * i / 12 for i in range(13)]])
for i in range(12): bm.faces.new((V[0][i], V[0][i + 1], V[1][i + 1], V[1][i]))
o = from_bm("valley", bm, root, glaze("glaze_green_dark", "#185940"), smooth=60, uv=.5); m = o.modifiers.new("t", "SOLIDIFY"); m.thickness = .009; m.offset = 0; apply_mods(o)
finish(a, {"02_valley": dict(direction=(-1, -1, .9), box=((-.9, -.9, .1), (.3, .3, .7)), lens=60), "03_below": dict(direction=(-1, -1, -.4), box=((-.9, -.9, 0), (.1, .1, .4)), lens=60)}, hero=(-1, -.8, .6), lift=1.0)
