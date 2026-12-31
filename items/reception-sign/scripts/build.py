"""The word RECEPTION in brass letters that stand off a dark panel, with lit faces and a lit line under them. The back is on y = 0, the lower edge on z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args(); root = start("reception-sign")
brass = mat("brass_brushed", "#c8a45c", .3, metal=1); face = mat("letters_lit", "#fbf0d6", .4, emit="#ffdf9e", estr=1.6); steel = mat("metal_dark", "#3a3b3d", .4, metal=.9)
panel = mat("panel_dark", "#2c2622", .45)
SIZE, Z, GAP, PT = .235, .205, .042, .012
def shape(c, grow, depth):
    cu = bpy.data.curves.new("t", "FONT"); cu.body, cu.size, cu.align_x, cu.align_y, cu.extrude, cu.resolution_u, cu.offset = c, SIZE, "CENTER", "CENTER", depth / 2, 5, grow
    t = bpy.data.objects.new("t", cu); bpy.context.scene.collection.objects.link(t); me = bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get())); bm = bmesh.new(); bm.from_mesh(me)
    bpy.data.objects.remove(t); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.dissolve_degenerate(bm, edges=bm.edges, dist=1e-5); bm.transform(Matrix.Rotation(math.radians(90), 4, "X"))
    return bm
word = "RECEPTION"; wide = []
for c in word:
    b = shape(c, 0, .02); xs = [v.co.x for v in b.verts]; wide.append((min(xs), max(xs))); b.free()
SP = .052; total = sum(b - a_ for a_, b in wide) + SP * (len(word) - 1); x = -total / 2
for i, (c, (lo, hi)) in enumerate(zip(word, wide)):
    cx = x - lo; x += hi - lo + SP
    for n, m, grow, depth, y in (("body", brass, .0022, .022, -GAP - .011), ("face", face, -.0012, .0040, -GAP - .0225)):
        bm = shape(c, grow, depth); bm.transform(Matrix.Translation((cx, y, Z))); from_bm(f"letter_{i + 1}_{n}", bm, root, m, smooth=30)
box("back_panel", (total + .22, PT, .390), (0, -PT / 2, .195), root, panel, bevel=.003)
LZ = .058
for z, n in ((Z - .052, "low"), (Z + .052, "high")): box(f"rail_{n}", (total - .02, .0115, .010), (0, -GAP + .0054, z), root, steel, bevel=.001)
for i in range(4): rod(f"stud_{i + 1}", .005, GAP - PT - .010, (-total / 2 + .10 + i * (total - .20) / 3, -PT - (GAP - PT - .010) / 2, Z - .052 if i % 2 else Z + .052), root, steel, 12, axis="y")
box("line", (total, .010, .008), (0, -GAP - .004, LZ), root, brass, bevel=.0015); box("line_glow", (total - .02, .004, .004), (0, -GAP + .004, LZ), root, face, bevel=0)
for i, s in enumerate((-1, 1)): rod(f"line_stud_{i + 1}", .004, GAP - PT, (s * (total / 2 - .12), -PT - (GAP - PT) / 2, LZ), root, steel, 12, axis="y")
finish(a, {"02_letters": dict(direction=(-.6, -1, .15), box=((-.75, -.06, .05), (-.2, 0, .25)), lens=65)}, hero=(-.35, -1, .1))
