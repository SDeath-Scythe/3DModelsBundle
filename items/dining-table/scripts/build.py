"""Square restaurant table: white stone look top on a dark pedestal."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, H = .80, .75

a = args()
root = start("dining-table")
top = mat("stone_white", "#f0eeea", .25, tex="marble_grey.jpg", coat=.3)
edge = mat("edge_dark", "#2a2725", .5)
black = mat("metal_black", "#1e1c1b", .4, metal=.6)
def rr(w, r, z): return [Vector((x, y, z)) for x, y in rounded_rect(w, w, r, 8)]
loft("top", [rr(W - .012, .024, H - .022), rr(W - .002, .029, H - .017), rr(W, .030, H - .013), rr(W, .030, H - .004), rr(W - .004, .028, H - .001), rr(W - .009, .026, H)], root, top, uv=1.1)
loft("top_edge", [rr(W - .050, .020, H - .034), rr(W - .044, .022, H - .031), rr(W - .044, .022, H - .0223)], root, edge, uv=.4)
box("top_plate", (.32, .32, .005), (0, 0, H - .0368), root, black, bevel=.001)
lathe("column", [(0, .0305), (.044, .0305), (.044, .034), (.036, .040), (.036, H - .060), (.050, H - .048), (.052, H - .0395), (0, H - .0395)], root, black, 48)
def sq(w, r, z): return rr(w, r, z)
loft("base", [sq(.440, .020, .0062), sq(.446, .023, .009), sq(.446, .023, .013), sq(.430, .020, .017), sq(.16, .030, .0255), sq(.110, .040, .030)], root, black, uv=.4)
for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))): cyl(f"glide_{i+1}", .016, .0060, (sx * .19, sy * .19, 0), root, black, 20)

finish(a, {
    "02_closeup_top": dict(direction=(-.6, -1, .5), box=((-.42, -.42, .68), (-.1, -.1, .76)), lens=65),
    "03_base": dict(direction=(-.5, -1, .5), box=((-.23, -.23, 0), (.23, .23, .15)), lens=65),
}, hero=(-.5, -1, .45))
