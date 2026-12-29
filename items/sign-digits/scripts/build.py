"""The digits 0 to 9 and the letter G in brass, each a part of its own, 5 cm high. For room numbers and floor numbers: take the ones you need and put them side by side.
Each one has its own origin in its middle, with the back on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
from lettering import letters, one
a = args()
root = start("sign-digits")
brass = mat("brass_brushed", "#c8a45c", .28, metal=1)
for i, c in enumerate("0123456789G"):
    o = letters(f"digit_{c}", c, .0700, root, brass, (0, 0, 0), res=8)
    if c == "1": one(o)
    lo = [min(v.co[k] for v in o.data.vertices) for k in range(3)]; hi = [max(v.co[k] for v in o.data.vertices) for k in range(3)]
    s = .050 / (hi[2] - lo[2]); bm = bmesh.new(); bm.from_mesh(o.data)
    for v in bm.verts: v.co = Vector(((v.co.x - (lo[0] + hi[0]) / 2) * s, 0, (v.co.z - (lo[2] + hi[2]) / 2) * s))
    r = bmesh.ops.extrude_face_region(bm, geom=list(bm.faces), use_keep_orig=True)
    for v in r["geom"]:
        if isinstance(v, bmesh.types.BMVert): v.co.y -= .0030
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); box_uv(bm)
    bm.to_mesh(o.data); bm.free(); o.location = ((i % 6 - 2.5) * .056 + (.028 if i > 5 else 0), 0, .040 if i < 6 else -.030)
finish(a, {
    "02_closeup": dict(direction=(-.5, -1, .3), box=((-.11, -.003, .01), (0, 0, .07)), lens=80),
    "03_side": dict(direction=(-1, -.5, .2), box=((-.17, -.003, -.06), (.17, 0, .07)), lens=80),
}, hero=(-.4, -1, .25))
