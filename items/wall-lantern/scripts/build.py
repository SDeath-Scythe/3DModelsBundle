"""A small dark outside wall lamp that shines up and down. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *

a = args()
root = start("wall-lantern")
m, g = dark(), mat("lamp_warm", "#ffe6b8", .3, emit="#ffd48a", estr=3)
box("wall_plate", (.09, .012, .20), (0, -.006, .20), root, m, bevel=.003)
box("arm", (.045, .045, .06), (0, -.0335, .20), root, m, bevel=.003)
C = (0, -.115, 0)
bm = bmesh.new(); r = [(.050, 0), (.062, 0), (.062, .40), (.050, .40)]
V = [[bm.verts.new((q * math.cos(t), q * math.sin(t), z)) for q, z in r] for t in (2 * math.pi * i / 40 for i in range(40))]
for i in range(40):
    for k in range(4): bm.faces.new([V[i][k], V[(i + 1) % 40][k], V[(i + 1) % 40][(k + 1) % 4], V[i][(k + 1) % 4]])
bmesh.ops.bevel(bm, geom=[e for e in bm.edges if abs(e.verts[0].co.z - e.verts[1].co.z) < 1e-6 and e.calc_face_angle(0) > .7], offset=.002, segments=2, affect="EDGES")
from_bm("body", bm, root, m, loc=C)
cyl("light_low", .0505, .008, (0, -.115, .045), root, g, 40)
cyl("light_high", .0505, .008, (0, -.115, .347), root, g, 40)
cyl("divider", .0505, .28, (0, -.115, .06), root, m, 40)

finish(a, {
    "02_closeup_top": dict(direction=(-.5, -1, .7), box=((-.07, -.18, .3), (.07, 0, .4)), lens=70),
    "03_from_below": dict(direction=(-.5, -1, -.5), lens=65),
}, lift=2.1)
