"""A welcome board on a gold easel with flowers on one corner. 0.7 m wide, 1.55 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from party import *
a = args()
root = start("welcome-board")
g = gold(); bd = mat("board_ivory", "#f7f1e6", .6); ik = mat("ink_gold", "#a9803a", .4, metal=.6)
for s in (-1, 1): tube(f"leg_{'left' if s < 0 else 'right'}", [(s * .300, -.160, .0100), (s * .050, .020, 1.540)], .0110, root, g, 16)
tube("leg_back", [(0, .420, .0100), (0, .036, 1.480)], .0110, root, g, 16); tube("cross", [(-.255, -.1276, .290), (.255, -.1276, .290)], .0080, root, g, 14)
e = empty("board", root, (0, -.1120, .530)); e.rotation_euler = (math.radians(-6.7), 0, 0)
box("panel", (.560, .012, .800), (0, -.012, .400), root, bd, bevel=.002, parent=e); box("ledge", (.420, .050, .014), (0, -.018, -.0074), root, g, bevel=.003, parent=e)
for s in (-1, 1): box(f"rule_v_{1 if s < 0 else 2}", (.0024, .0006, .740), (s * .254, -.0184, .400), root, ik, bevel=0, parent=e); box(f"rule_h_{1 if s < 0 else 2}", (.5056, .0006, .0024), (0, -.0184, .400 + s * .3712), root, ik, bevel=0, parent=e)
def text(s, z, size, n): 
    c = bpy.data.curves.new(n, "FONT"); c.body = s; c.size = size; c.align_x = "CENTER"; c.extrude = .0004; c.resolution_u = 3; o = bpy.data.objects.new(n, c); bpy.context.collection.objects.link(o); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); bpy.data.objects.remove(o)
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6); bm.transform(Matrix.Translation((0, -.0186, z)) @ Matrix.Rotation(math.pi / 2, 4, "X")); return from_bm(n, bm, root, ik, parent=e)
text("WELCOME", .470, .092, "text_welcome"); text("to our wedding", .385, .054, "text_line"); text("Please take a seat", .250, .032, "text_small")
box("rule_mid", (.120, .0006, .0024), (0, -.0184, .335), root, ik, bevel=0, parent=e)
r = random.Random(2); P = []
for i in range(22): t = r.uniform(0, 1); u = r.uniform(-.03, .05); P.append(((-.265 + .20 * t + u * .3, -.030, .785 - .20 * (1 - t) * 1.0 + u), (-.35 + .3 * t, -1, .35)))
flowers("corner", P, root, 8, (.055, .085), green=2, leafs=(.05, .09), parent=e)
finish(a, {"02_board": dict(direction=(-.3, -1, .05), box=((-.3, -.2, .6), (.3, 0, 1.4)), lens=70)}, hero=(-.45, -1, .15))
