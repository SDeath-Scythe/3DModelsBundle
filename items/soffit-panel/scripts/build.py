"""A section of the white ceiling over the terrace, 2.4 m square, with four small recessed downlights."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("soffit-panel")
G = 2.40; C = [(x, y) for x in (-.6, .6) for y in (-.6, .6)]
# a square plate with a ring of faces round each of the four holes
bm = bmesh.new(); n = 32; R_ = .050
for z in (0, .060):
    for cx, cy in C:
        ang = sorted({2 * math.pi * i / n for i in range(n)}); sq = []
        for t in ang:
            c, s = math.cos(t), math.sin(t); k = .6 / max(abs(c), abs(s)); sq.append(bm.verts.new((cx + k * c, cy + k * s, z)))
        ci = [bm.verts.new((cx + R_ * math.cos(t), cy + R_ * math.sin(t), z)) for t in ang]
        for i in range(n): bm.faces.new((sq[i], sq[(i + 1) % n], ci[(i + 1) % n], ci[i]))
bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
bmesh.ops.bridge_loops(bm, edges=[e for e in bm.edges if len(e.link_faces) == 1 and all(max(abs(v.co.x), abs(v.co.y)) > 1.19 for v in e.verts)])
for cx, cy in C: bmesh.ops.bridge_loops(bm, edges=[e for e in bm.edges if len(e.link_faces) == 1 and all((v.co.xy - Vector((cx, cy))).length < .06 for v in e.verts)])
from_bm("panel", bm, root, white(), uv=1.2)
for i, (x, y) in enumerate(C):
    lathe(f"light_ring_{i+1}", [(.040, -.0030), (.058, -.0030), (.060, -.0002), (.0495, .0008), (.0495, .030), (.046, .030), (.040, -.0030)], root, steel(), 40, loc=(x, y, 0))
    lathe(f"light_{i+1}", [(0, .014), (.0420, .014), (.0420, .020), (0, .020)], root, glow(), 32, loc=(x, y, 0)); lathe(f"light_cap_{i+1}", [(0, .046), (.0496, .046), (.0496, .0590), (0, .0590)], root, steel(), 32, loc=(x, y, 0))
finish(a, {"02_closeup_light": dict(direction=(-.6, -1, -.9), box=((-.72, -.72, -.01), (-.48, -.48, .02)), lens=70),
           "03_from_below": dict(direction=(-.3, -1, -1.1), lens=60)}, hero=(-.5, -1, -.55), lift=4)
