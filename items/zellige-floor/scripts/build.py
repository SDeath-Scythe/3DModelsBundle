"""Courtyard floor of cut tiles in a star pattern, 0.90 x 0.90 m."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from moorish import *
a = args()
root = start("zellige-floor")
bm = bmesh.new(); bm_box(bm, (.90, .90, .030), (0, 0, .015)); o = from_bm("tile_bed", bm, root, [mat("mortar", "#b9ab95", .9), floor_tiles()], uv=.45)
lay = o.data.uv_layers[0].data
for f in o.data.polygons:
    if f.normal.z > .5:
        f.material_index = 1
        for i in f.loop_indices: v = o.data.vertices[o.data.loops[i].vertex_index].co; lay[i].uv = (v.x / .45, v.y / .45)
o.location.z = -.030
finish(a, {"02_stars": dict(direction=(-.2, -1, 1.1), box=((-.22, -.22, -.03), (.22, .22, 0)), lens=70)}, hero=(-.5, -1, .9))
