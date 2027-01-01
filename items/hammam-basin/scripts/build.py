"""A marble wash basin for a hammam: a ribbed bowl on a foot against an arched marble back with tiles and a brass tap. The back is on y = 0. The cross handle turns on its own pivot, "tap_handle"."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from spa import *
a = args()
root = start("hammam-basin")
st, br = marble(), brass()
prism("back", arch(.70, 1.34), -.0300, 0, root, st, bevel=.006, seg=3)
ring("arch_edge", [(x, z + .62) for x, z in arch(.56, .64)], [(x * .92, z * .955 + .630) for x, z in arch(.56, .64)], -.0420, -.0302, root, st, "xz", .002)
tiles("tiles", [(x * .915, z * .95 + .632) for x, z in arch(.56, .64)], -.0340, -.0303, root, zellige(), star=(0, .840))
Y = -.325
lathe("foot", [(0, 0), (.150, 0), (.155, .006), (.155, .030), (.145, .038), (.098, .070), (.078, .130), (.074, .220), (.088, .300), (.125, .352), (.140, .362), (.140, .372), (0, .372)], root, st, 48, loc=(0, Y, 0))
d = .013
lobed("bowl", [(0, .3722, 0), (.120, .3722, 0), (.190, .402, d * .7), (.255, .455, d), (.290, .520, d), (.296, .552, d * .4), (.300, .562, 0), (.300, .588, 0), (.294, .594, 0), (.262, .594, 0), (.256, .588, 0), (.248, .540, 0), (.205, .462, 0), (.120, .418, 0), (0, .408, 0)], 20, root, st, 120, loc=(0, Y, 0))
cyl("water", .2495, .0020, (0, Y, .5480), root, water(), 48); cyl("drain", .020, .0040, (0, Y, .4082), root, br, 24, bev=.001)
box("bridge", (.20, .075, .050), (0, -.0650, .560), root, st, bevel=.006)
Z = .840
cyl("tap_plate", .042, .0100, (0, -.0442, Z), root, br, 36, bev=.003, axis="y")
tube("tap_spout", smooth_path([(0, -.040, Z), (0, -.120, Z + .006), (0, -.195, Z + .012), (0, -.235, Z - .020), (0, -.240, Z - .060)], 8), .0135, root, br, 18)
lathe("tap_body", [(0, -.030), (.022, -.030), (.026, -.020), (.026, .024), (.018, .036), (.010, .044), (.010, .058), (0, .058)], root, br, 28, loc=(0, -.120, Z + .004))
pv = empty("tap_handle", root, (0, -.120, Z + .064))
cyl("handle_hub", .013, .016, (0, 0, 0), root, br, 24, bev=.003, parent=pv)
for i in range(2):
    rod(f"handle_bar_{i+1}", .0052, .086, (0, 0, .008), root, br, 12, axis="xy"[i], parent=pv)
bm = bmesh.new()
for x, y in ((.045, 0), (-.045, 0), (0, .045), (0, -.045)): blob(bm, (.017, .017, .017), (x, y, .008), lump=0)
from_bm("handle_balls", bm, root, br, parent=pv)
finish(a, {"02_tap": dict(direction=(-.7, -1, .5), box=((-.15, -.3, .72), (.15, 0, .95)), lens=70),
           "03_bowl": dict(direction=(-.3, -1, .9), box=((-.3, -.62, .36), (.3, 0, .62)), lens=65)}, hero=(-.55, -1, .45))
