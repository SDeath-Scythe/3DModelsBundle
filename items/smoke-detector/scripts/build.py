"""White round smoke detector for a ceiling, with a ring of slots and a small red light. The top is on z = 0 and it hangs down."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args(); root = start("smoke-detector")
white = mat("plastic_white", "#f3f2ee", .4); dark = mat("plastic_black", "#1f1f21", .5); red = mat("light_red", "#ff5a3c", .3, emit="#ff5a3c", estr=1.5); steel = mat("metal_steel", "#d5d7d8", .16, metal=1)
lathe("base", [(0, 0), (.052, 0), (.053, -.002), (.053, -.012), (.0515, -.014), (0, -.014)], root, white, 72, smooth=35); lathe("chamber", [(0, -.0135), (.036, -.0135), (.036, -.0300), (0, -.0300)], root, dark, 48, smooth=35)
lathe("cap", [(0, -.0440), (.020, -.0435), (.034, -.0400), (.0420, -.0330), (.0430, -.0300), (.0415, -.0290), (0, -.0290)], root, white, 72, smooth=50)
bm = bmesh.new()
for i in range(24): t = 2 * math.pi * i / 24; b = bmesh.new(); bm_box(b, (.0030, .0070, .0165), (0, 0, 0), bevel=.0006, seg=1); b.transform(Matrix.Rotation(t, 4, "Z") @ Matrix.Translation((0, .0385, -.0215))); me = bpy.data.meshes.new("t"); b.to_mesh(me); bm.from_mesh(me); b.free()
from_bm("ribs", bm, root, white); cyl("light", .0018, -.0008, (.024, 0, -.0420), root, red, 16); lathe("test_button", [(0, -.0452), (.0060, -.0450), (.0066, -.0436), (0, -.0430)], root, white, 28)
finish(a, {"02_slots": dict(direction=(-.4, -1, -.3), box=((-.055, -.055, -.046), (.055, .055, 0)), lens=75)}, hero=(-.5, -1, -.8), lift=5)
