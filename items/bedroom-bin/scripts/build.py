"""Small bin for a hotel bedroom: brown leather outside with a stitched edge, a steel ring that holds the bag. Stands on z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args(); root = start("bedroom-bin")
leather = mat("leather_brown", "#7a5238", .55, normal="leather_n.jpg", nstr=.5) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared", "textures", "leather_n.jpg")) else mat("leather_brown", "#7a5238", .55); steel = mat("metal_brushed", "#c9cbcc", .28, metal=1); thread = mat("thread", "#d9c3a0", .8); bag = mat("bin_bag", "#f3f3f0", .4); black = mat("plastic_black", "#1f1f21", .5)
H = .270; rb, rt = .098, .118; R = lambda z: rb + (rt - rb) * z / H
lathe("shell", [(0, .004), (R(0), .004), (R(0) + .001, .006), (R(H) + .001, H - .004), (R(H), H), (R(H) - .004, H), (R(H) - .005, H - .004), (R(0) - .004, .012), (0, .010)], root, leather, 80, smooth=40); lathe("foot", [(0, 0), (R(0) - .004, 0), (R(0) - .003, .004), (0, .004)], root, black, 64, smooth=35)
bm = bmesh.new()
for z in (.016, H - .014):
    n = round(2 * math.pi * R(z) / .0095)
    for i in range(n): t = 2 * math.pi * i / n; b = bmesh.new(); bm_box(b, (.0062, .0012, .0012), (0, 0, 0), bevel=.0004, seg=1); b.transform(Matrix.Translation(((R(z) + .0013) * math.cos(t), (R(z) + .0013) * math.sin(t), z)) @ Matrix.Rotation(t + math.pi / 2, 4, "Z")); me = bpy.data.meshes.new("t"); b.to_mesh(me); bm.from_mesh(me); b.free()
from_bm("stitches", bm, root, thread)
lathe("ring", [(R(H) - .0065, H - .004), (R(H) - .0065, H + .0035), (R(H) + .0020, H + .0045), (R(H) + .0032, H + .0030), (R(H) + .0032, H - .0010), (R(H) + .0024, H - .0010), (R(H) + .0020, H + .0022), (R(H) - .0052, H + .0016), (R(H) - .0052, H - .004), (R(H) - .0065, H - .004)], root, steel, 80, smooth=40)
rings = [[Vector(((R(z) - .0080 - g + .0016 * math.sin(9 * t + z * 50) + .0011 * math.sin(23 * t)) * math.cos(t), (R(z) - .0080 - g + .0016 * math.sin(9 * t + z * 50) + .0011 * math.sin(23 * t)) * math.sin(t), z)) for t in (2 * math.pi * i / 96 for i in range(96))] for z, g in ((H + .002, .0012), (.16, .003), (.05, .004), (.022, .012), (.018, .050))]
loft("bag", rings, root, bag, smooth=60, cap=False); lathe("bag_floor", [(0, .0168), (.052, .0170), (.052, .0180), (0, .0178)], root, bag, 48)
outward("bag")
finish(a, {"02_edge": dict(direction=(-.4, -1, .6), box=((-.12, -.12, .20), (.12, .0, .28)), lens=70)}, hero=(-.5, -1, .55))
