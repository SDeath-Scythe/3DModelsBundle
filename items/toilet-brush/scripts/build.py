"""Toilet brush in a tall steel holder. The brush lifts out. Stands on z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args(); root = start("toilet-brush")
steel = mat("metal_brushed", "#c9cbcc", .28, metal=1); chrome = mat("metal_chrome", "#dfe1e3", .07, metal=1); black = mat("plastic_black", "#1f1f21", .5); white = mat("bristle", "#f0efeb", .8)
lathe("holder", [(0, .004), (.046, .004), (.047, .006), (.047, .264), (.0465, .266), (.0445, .266), (.0440, .264), (.0440, .010), (0, .008)], root, steel, 64, smooth=35); lathe("foot_ring", [(0, 0), (.0485, 0), (.0490, .002), (.0490, .010), (.0472, .0115), (0, .0115)], root, black, 64, smooth=35)
b = empty("brush", root); lathe("brush_lid", [(0, .2790), (.014, .2780), (.040, .2730), (.0480, .2690), (.0490, .2672), (.0480, .2664), (0, .2664)], root, chrome, 56, smooth=45, parent=b)
cyl("brush_stem", .0055, .120, (0, 0, .276), root, chrome, 20, parent=b); lathe("brush_grip", [(0, .385), (.0075, .385), (.0090, .390), (.0095, .440), (.0085, .462), (.0050, .468), (0, .469)], root, chrome, 28, smooth=45, parent=b); cyl("brush_rod", .0050, .230, (0, 0, .040), root, white, 14, parent=b)
bm = bmesh.new()
for q in range(260): t, z = q * 2.39996, .045 + .070 * q / 260; bm_cyl(bm, .0009, 0, .030, 4, (0, 0, 0)) if False else bm_tube(bm, [(.004 * math.cos(t), .004 * math.sin(t), z), (.034 * math.cos(t), .034 * math.sin(t), z + .004)], .0008, 4)
from_bm("brush_bristles", bm, root, white, parent=b)
finish(a, {"02_top": dict(direction=(-.4, -1, .4), box=((-.06, -.06, .22), (.06, .06, .48)), lens=65)}, hero=(-.5, -1, .35))
