"""Steel work table for a hotel kitchen: a top with a raised back edge, a shelf below and round legs on feet. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
import food as F, random
a = args(); root = start("steel-table")
steel = mat("steel_brushed", "#c3c6c8", .32, metal=1); dark = mat("metal_dark", "#3a3b3d", .4, metal=.9); black = mat("plastic_black", "#1f1f21", .5)
W, D, H = 1.400, .700, .900
bm = bmesh.new(); bm_prism(bm, [(-D, H - .040), (-D, H - .003), (-D + .003, H), (-.022, H), (-.018, H + .004), (-.018, H + .098), (-.015, H + .100), (-.002, H + .100), (0, H + .098), (0, H - .040)], -W / 2, W / 2, plane="yz"); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); from_bm("top", bm, root, steel, smooth=30)
box("shelf", (W - .060, D - .080, .026), (0, -D / 2 - .004, .240), root, steel, bevel=.004, seg=3)
for i, (x, y) in enumerate(((-1, -D + .045), (1, -D + .045), (-1, -.050), (1, -.050))):
    x *= W / 2 - .045; cyl(f"leg_{i + 1}", .0200, H - .080, (x, y, .040), root, steel, 24); lathe(f"foot_{i + 1}", [(0, 0), (.022, 0), (.024, .004), (.020, .014), (.0215, .040), (0, .040)], root, black, 24, loc=(x, y, 0), smooth=35)
    lathe(f"collar_{i + 1}", [(.0200, .224), (.027, .224), (.027, .256), (.0200, .256)], root, dark, 24, loc=(x, y, 0), smooth=30)
finish(a, {"02_corner": dict(direction=(-.6, -1, .5), box=((-.72, -.72, .70), (-.30, -.40, .92)), lens=60)}, hero=(-.5, -1, .45))
