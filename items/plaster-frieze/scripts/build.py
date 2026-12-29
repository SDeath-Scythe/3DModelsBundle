"""Band of carved plaster that runs along the top of the arches, 1.80 m wide and 0.36 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from moorish import *
a = args()
root = start("plaster-frieze")
ws = plaster(); T = THICK / 2; H = .36
box("back", (BAY - .002, THICK - .0205, H - .004), (0, 0, H / 2), root, ws, bevel=0)
for n, z0, z1, y in (("line_low", 0, .030, T), ("lip_low", .030, .040, T - .006), ("lip_high", .312, .322, T - .006), ("line_high", .322, H, T + .012)):
    box(n, (BAY, 2 * y, z1 - z0), (0, 0, (z0 + z1) / 2), root, ws, bevel=min(.005, (z1 - z0) / 3))
for s, n in ((1, "front"), (-1, "back")):
    p = panel("carving_" + n, -.9, .9, .047, .304, -(T - .010), root, carved(), BAY / 7)
    if s < 0: p.rotation_euler.z = math.pi
    bm = bmesh.new()                                                         # a row of little domes under the top line
    for i in range(45): bm_lathe(bm, [(.0001, -.008), (.008, -.006), (.0125, 0), (0, .001)], 10, c=(-.88 + .04 * i, .311, 0))
    for v in bm.verts: v.co = Vector((v.co.x, -(T - .008) + v.co.z, v.co.y))
    o = from_bm("beads_" + n, bm, root, ws, smooth=60)
    if s < 0: o.rotation_euler.z = math.pi
finish(a, {"02_carving": dict(direction=(-.4, -1, .2), box=((-.3, -.16, 0), (.3, .1, .36)), lens=70)}, hero=(-.5, -1, .35))
