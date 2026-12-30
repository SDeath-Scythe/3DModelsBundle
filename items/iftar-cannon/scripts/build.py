"""The old cannon that marks the end of the fast: a small decorative one on a wooden carriage with spoked wheels. The barrel points to the front."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from ramadan import *

a = args()
root = start("iftar-cannon")
br, wd, dk = gold(), cedar(), mat("wood_walnut", "#ffffff", .5, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.4); ir = mat("iron_black", "#23211f", .42, metal=1); RW, AX = .200, .215
pv = empty("barrel", root, (0, -.06, .345)); pv.rotation_euler = (math.radians(-12), 0, 0)           # turns on its pins, muzzle up
prof = [(0, .312), (.012, .310), (.020, .298), (.016, .284), (.010, .276), (.030, .270), (.058, .262), (.068, .250), (.068, .232), (.062, .226), (.062, .100), (.066, .097), (.066, .082), (.060, .078), (.054, -.110), (.058, -.114), (.058, -.128), (.052, -.132), (.044, -.370), (.048, -.376), (.058, -.396), (.060, -.412), (.052, -.422), (.032, -.424), (.030, -.420), (.028, -.200), (0, -.200)]
lathe("tube", prof[::-1], root, br, 56, axis="y", parent=pv, smooth=32, uv=.4)
lathe("bore", [(.0278, -.416), (.0272, -.416), (.0268, -.206), (0, -.206), (0, -.204), (.0278, -.204), (.0278, -.416)], root, mat("soot", "#0d0c0b", .9), 40, axis="y", parent=pv, smooth=40)
cyl("pins", .016, .200, (-.100, 0, 0), root, br, 24, bev=.002, axis="x", parent=pv); lathe("fuse_hole", [(0, 0), (.010, 0), (.010, .006), (.004, .006), (.004, .003), (0, .003)], root, ir, 16, loc=(0, .200, .0605), parent=pv)
for i, y in enumerate((.040, -.050)):                             # two handles on top
    tube(f"handle_{i+1}", smooth_path([(0, y + .030, .050), (0, y + .026, .078), (0, y, .088), (0, y - .026, .078), (0, y - .030, .050)], 6), .0060, root, br, 10, parent=pv)
prism("crescent", crescent_pts(.026, 25, 28), 0, .004, root, br, plane="xy", bevel=.001, loc=(0, .165, .0600), parent=pv, uv=.3)
side = [(-.190, .235), (-.190, .300), (-.110, .330), (-.098, .345), (-.080, .358), (-.040, .358), (-.022, .345), (-.010, .330), (.110, .295), (.300, .130), (.470, .062), (.490, .040), (.480, .004), (.440, .002), (.280, .060), (.060, .190), (-.080, .225)]
for s, n in ((-1, "left"), (1, "right")):
    prism(f"carriage_{n}", side, s * .078 - .016, s * .078 + .016, root, wd, plane="yz", bevel=.004, smooth=30, uv=.8, grain="y")
    prism(f"strap_{n}", [(-.060 + r * math.cos(t), .345 + r * math.sin(t)) for r, ts in ((.0245, range(17)), (.0165, range(16, -1, -1))) for t in (math.pi * q / 16 for q in ts)], s * .078 - .013, s * .078 + .013, root, ir, plane="yz", bevel=.001, smooth=30)
for i, (y, z, h) in enumerate(((.10, .235, .06), (.27, .110, .05), (.44, .036, .04), (-.15, .262, .05))): box(f"cross_{i+1}", (.1245, .040, h), (0, y, z), root, wd, bevel=.004, uv=.8, grain="x")
cyl("axle", .015, 2 * AX + .10, (-AX - .05, -.060, RW), root, ir, 20, bev=.002, axis="x"); box("axle_block", (.300, .060, .064), (0, -.060, RW), root, dk, bevel=.006, uv=.8, grain="x")
for s, n in ((-1, "left"), (1, "right")):
    w = empty(f"wheel_{n}", root, (s * AX, -.060, RW)); prof = [(RW - .040, -.018), (RW - .008, -.018), (RW - .008, .018), (RW - .040, .018), (RW - .040, -.018)]
    lathe(f"rim_{n}", prof, root, wd, 64, axis="x", parent=w, smooth=30, uv=.4); lathe(f"tyre_{n}", [(RW - .0085, -.020), (RW - .002, -.020), (RW, -.018), (RW, .018), (RW - .002, .020), (RW - .0085, .020), (RW - .0085, -.020)], root, ir, 64, axis="x", parent=w, smooth=30)
    lathe(f"hub_{n}", [(0, -.036), (.024, -.036), (.032, -.028), (.036, 0), (.032, .028), (.024, .036), (0, .036)], root, dk, 32, axis="x", parent=w, smooth=40, uv=.4)
    lathe(f"hub_cap_{n}", [(0, 0), (.020, 0), (.020, s * .012), (.010, s * .018), (0, s * .019)], root, br, 28, loc=(s * .0362, 0, 0), axis="x", parent=w, smooth=40)
    bm = bmesh.new()
    for i in range(10): t = 2 * math.pi * i / 10; u = Vector((0, math.cos(t), math.sin(t))); bm_tube(bm, [u * .026, u * .060, u * .110, u * (RW - .036)], [.0095, .0115, .0095, .0085], 10)
    from_bm(f"spokes_{n}", bm, root, wd, smooth=50, uv=.8, parent=w)
finish(a, {"02_wheel": dict(direction=(-1, -.8, .25), box=((-.27, -.28, 0), (-.18, .16, .42)), lens=65), "03_breech": dict(direction=(-.7, 1, .7), box=((-.12, .02, .20), (.12, .30, .46)), lens=65)}, hero=(-.75, -1, .38))
