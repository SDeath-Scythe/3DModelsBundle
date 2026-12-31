"""A tall sign by the road, 4.2 m high: a dark stone foot, a bronze slab with the word HOTEL down its face, and a small panel with arrows. The letters shine at night. Both sides are the same, and the parking arrow points the same way from both."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *
from lettering import letters
a = args()
root = start("hotel-totem")
W, D, H = 1.30, .34, 4.20
box("foot", (W + .50, D + .46, .16), (0, 0, .08), root, granite(), bevel=.008)
box("plinth", (W + .16, D + .16, .44), (0, 0, .38), root, granite(), bevel=.006)
box("core", (W - .10, D - .08, H - .66), (0, 0, .60 + (H - .66) / 2), root, mat("sign_dark", "#2b231e", .5), bevel=.003)
for i, s in enumerate((-1, 1)): box(f"side_{i+1}", (.10, D, H - .60), (s * (W / 2 - .05), 0, .60 + (H - .60) / 2), root, bronze(), bevel=.006)
box("cap", (W - .20, D, .10), (0, 0, H - .05), root, bronze(), bevel=.006)
box("rail", (W - .20, D - .02, .04), (0, 0, 1.52), root, bronze(), bevel=.004)
glow = mat("letters_lit", "#f7e3b4", .4, emit="#ffd58a", estr=1.2); pale = mat("sign_white", "#f4f4f1", .35)
F = D / 2 - .04
for side, turn in (("front", 0), ("back", 180)):
    M = Matrix.Rotation(math.radians(turn), 4, "Z")
    for i, c in enumerate("HOTEL"):
        cu = bpy.data.curves.new("t", "FONT"); cu.body, cu.size, cu.align_x, cu.align_y, cu.extrude, cu.resolution_u = c, .56, "CENTER", "CENTER", .014, 6
        t = bpy.data.objects.new("t", cu); bpy.context.scene.collection.objects.link(t); me = bpy.data.meshes.new_from_object(t.evaluated_get(bpy.context.evaluated_depsgraph_get())); bm = bmesh.new(); bm.from_mesh(me); bpy.data.objects.remove(t)
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bm.transform(M @ Matrix.Translation((0, -F - .012, 3.72 - .485 * i)) @ Matrix.Rotation(math.radians(90), 4, "X"))
        from_bm(f"letter_{side}_{i+1}", bm, root, glow, smooth=30)
    for i, (word, up) in enumerate((("RECEPTION", 1), ("PARKING", 0))):
        z = 1.22 - .30 * i
        letters(f"word_{side}_{i+1}", word, .105, root, pale, tuple(M @ Vector((.10, -F - .004, z))), rot=(90, 0, turn), res=6)
        o = bpy.data.objects[f"word_{side}_{i+1}"]; o.rotation_euler = (0, 0, math.radians(turn))
        A = [(0, .075), (.075, 0), (.028, 0), (.028, -.075), (-.028, -.075), (-.028, 0), (-.075, 0)] if up else [(.075, 0), (0, .075), (0, .028), (-.075, .028), (-.075, -.028), (0, -.028), (0, -.075)]
        bm = bmesh.new(); bm_prism(bm, [((x if up or turn else -x) - .43, z + v) for x, v in (A if up or turn else A[::-1])], -F - .006, -F + .004); bm.transform(M); from_bm(f"arrow_{side}_{i+1}", bm, root, pale, smooth=0)

finish(a, {
    "02_closeup_letters": dict(direction=(-.5, -1, .1), box=((-.65, -.2, 2.9), (.65, 0, 4.2)), lens=60),
    "03_panel_and_foot": dict(direction=(-.6, -1, .2), box=((-.9, -.4, 0), (.9, .1, 1.6)), lens=60),
}, hero=(-.55, -1, .1))
