"""Cedar beams with painted boards between them for the gallery, 1.80 x 1.80 m."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from moorish import *
a = args()
root = start("beam-ceiling")
w = cedar(); blue, red, cream = mat("paint_blue", "#2f5d86", .6), mat("paint_brick", "#7d2f22", .6), mat("paint_cream", "#ead9b4", .6); n = 6; s = BAY / n
box("roof", (BAY, BAY, .060), (0, 0, .170), root, plaster(), bevel=0, uv=.4)
box("boards", (BAY - .004, BAY - .004, .020), (0, 0, .132), root, w, bevel=0, uv=.8, grain="x")
box("wall_plate", (BAY - .002, .098, .117), (0, .850, .0625), root, w, bevel=0, uv=.8, grain="x")     # lies on the wall and closes the gaps between the beams
for i in range(n):
    x = -.9 + s * (i + .5); box(f"beam_{i+1}", (.085, BAY, .122), (x, 0, .061), root, w, bevel=0, uv=.8, grain="y")
    box(f"beam_line_{i+1}", (.030, BAY, .003), (x, 0, -.0004), root, red, bevel=0)
bm = bmesh.new()                                                            # painted stars and lozenges on the boards between the beams
for i in range(n):
    for j in range(-1, 6):
        x, y = -.9 + s * i, -.9 + s * (j + .5); xs = [x + (BAY if i == 0 and False else 0)]
        for q, r, r2, mi, z, m_ in ((0, .080, .052, 0, .1212, 8), (0, .042, .026, 1, .1206, 8), (.5, .030, .016, 1, .1212, 4)):
            if j < 0 and q == 0: continue
            c = (x, y + q * s); P = [(c[0] + (r if t % 2 == 0 else r2) * math.cos(math.pi * t / m_), c[1] + (r if t % 2 == 0 else r2) * math.sin(math.pi * t / m_)) for t in range(2 * m_)]
            P = [(min(.9, max(-.9, u)), min(.9, max(-.9, v))) for u, v in P]
            f = bm.faces.new([bm.verts.new((u, v, z)) for u, v in P][::-1]); f.material_index = mi
            if i == 0:
                P = [(min(.9, max(-.9, u + BAY)), v) for u, v in P2] if False else [(min(.9, u + BAY), v) for u, v in [(c[0] + (r if t % 2 == 0 else r2) * math.cos(math.pi * t / m_), min(.9, max(-.9, c[1] + (r if t % 2 == 0 else r2) * math.sin(math.pi * t / m_)))) for t in range(2 * m_)]]
                f = bm.faces.new([bm.verts.new((u, v, z)) for u, v in P][::-1]); f.material_index = mi
bmesh.ops.dissolve_degenerate(bm, dist=1e-5, edges=bm.edges)
bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context="VERTS")
o = from_bm("painted_stars", bm, root, [blue, cream], smooth=0)
for p in o.data.polygons:
    if p.normal.z > 0: p.flip()
finish(a, {"02_from_below": dict(direction=(-.4, -.6, -1), box=((-.5, -.5, 0), (.5, .5, .1)), lens=50)}, hero=(-.6, -1, -.75), lift=2.4)
