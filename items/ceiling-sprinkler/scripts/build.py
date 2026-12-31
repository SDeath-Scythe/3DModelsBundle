"""Fire sprinkler head for a ceiling: a white ring, a small brass frame with a red glass bulb. The top is on z = 0 and it hangs down."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args(); root = start("ceiling-sprinkler")
white = mat("plastic_white", "#f3f2ee", .4); chrome = mat("metal_chrome", "#dfe1e3", .1, metal=1); red = mat("glass_red", "#c21f1a", .1, coat=.6)
lathe("ring", [(0, 0), (.040, 0), (.041, -.0015), (.0385, -.005), (.020, -.010), (.016, -.010), (0, -.010)], root, white, 64, smooth=45); lathe("neck", [(0, -.009), (.0125, -.009), (.0125, -.018), (.0110, -.021), (0, -.021)], root, chrome, 32, smooth=35)
for s in (-1, 1): tube(f"frame_{'lr'[s > 0]}", smooth_path([(s * .0100, 0, -.018), (s * .0165, 0, -.028), (s * .0140, 0, -.042), (s * .0030, 0, -.050)], 6), .0021, root, chrome, 12)
lathe("bulb", [(0, -.0205), (.0016, -.0210), (.0026, -.0260), (.0026, -.0400), (.0014, -.0450), (0, -.0455)], root, red, 20, smooth=60); lathe("boss", [(0, -.0450), (.0045, -.0455), (.0050, -.0515), (0, -.0525)], root, chrome, 24, smooth=40)
bm = bmesh.new(); cyl_ = lathe("deflector_middle", [(0, -.0520), (.0100, -.0520), (.0100, -.0532), (0, -.0532)], root, chrome, 32)
for i in range(16): t = 2 * math.pi * i / 16; b = bmesh.new(); bm_box(b, (.0034, .0080, .0011), (0, .0130, -.0525), bevel=.0003, seg=1); b.transform(Matrix.Rotation(t, 4, "Z")); me = bpy.data.meshes.new("t"); b.to_mesh(me); bm.from_mesh(me); b.free()
from_bm("deflector", bm, root, chrome)
finish(a, {"02_bulb": dict(direction=(-.4, -1, -.1), box=((-.022, -.02, -.055), (.022, .02, -.005)), lens=75)}, hero=(-.5, -1, -.5), lift=5)
