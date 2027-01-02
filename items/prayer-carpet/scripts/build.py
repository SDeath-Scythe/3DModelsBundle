"""A prayer carpet with two places side by side, 1.20 x 1.20 m, in deep green with sand and rust. It repeats in rows and side by side. The side to face is y +."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

a = args()
root = start("prayer-carpet")
pile = mat("carpet_prayer", "#ffffff", .95, tex="prayer_carpet.jpg", normal="prayer_carpet_n.jpg", nstr=.5, sheen=.35); back = mat("carpet_edge", "#1d403d", .95)
S, T = 1.20, .010; bm = bmesh.new(); lay = bm.loops.layers.uv.new("UVMap"); v = [bm.verts.new((x * S / 2, y * S / 2, T)) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; f = bm.faces.new(v)
for l in f.loops: l[lay].uv = (l.vert.co.x / S + .5, l.vert.co.y / S + .5)
from_bm("carpet", bm, root, pile, keep_uv=True); box("carpet_back", (S, S, T - .0004), (0, 0, (T - .0004) / 2), root, back, bevel=0)
finish(a, {"02_star": dict(direction=(-.3, -1, 1.1), box=((-.55, 0, 0), (-.05, .5, .01)), lens=65)}, hero=(-.35, -1, 1.1))
