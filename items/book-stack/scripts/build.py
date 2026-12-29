"""A stack of four books with reading glasses on top."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from books import *
a = args()
root = start("book-stack")
B = materials()
frame = mat("glasses_frame", "#33211a", .25, coat=.5)
lens = mat("glass_clear", "#eef4f4", .04, alpha=.18)
steel = mat("metal_silver", "#cfcfce", .24, metal=1)
z = .0002
for i, (t, w, d, mi, ang, dx, dy) in enumerate(((.040, .270, .195, 1, 2, 0, 0), (.032, .250, .180, 0, -5, .004, .002), (.036, .235, .165, 4, 4, -.004, 0), (.024, .205, .140, 2, -9, .002, -.004))):
    bm = bmesh.new()
    M = Matrix.Translation((dx, dy, z + t)) @ Matrix.Rotation(math.radians(ang), 4, "Z") @ Matrix.Translation((-w / 2, -d / 2, 0)) @ Matrix.Rotation(math.pi / 2, 4, "Y")
    bm_book(bm, t, w, d, mi, M, (4, 2, 2, 4)[i], True)
    from_bm(f"book_{i+1}", bm, root, B, smooth=40, uv=.05); z += t + .0003
# reading glasses, folded open
G = empty("glasses", root, (.001, -.0185, z)); G.rotation_euler.z = math.radians(-4)
for s, n in ((-1, "left"), (1, "right")):
    ring = [Vector((s * .033 + .0235 * math.cos(t), -.040 - .0030 * math.sin(t), .0225 + .0200 * math.sin(t))) for t in (2 * math.pi * i / 40 for i in range(40))]
    tube(f"glasses_rim_{n}", ring, .0020, root, frame, 10, closed=True, parent=G)
    bm = bmesh.new(); bm.faces.new([bm.verts.new(p + (Vector((s * .033, -.040, .0225)) - p) * .05) for p in ring]); r = bmesh.ops.extrude_face_region(bm, geom=list(bm.faces)); [setattr(v, "co", v.co + Vector((0, .0010, 0))) for v in r["geom"] if isinstance(v, bmesh.types.BMVert)]
    from_bm(f"glasses_lens_{n}", bm, root, lens, parent=G)
    arm = smooth_path([(s * .0560, -.0395, .0280), (s * .0600, -.0360, .0285), (s * .0610, -.020, .0275), (s * .0600, .040, .0180), (s * .0570, .062, .0080), (s * .0550, .074, .0016)], 6)
    tube(f"glasses_arm_{n}", arm, .0017, root, frame, 10, parent=G)
    box(f"glasses_hinge_{n}", (.0040, .0060, .0040), (s * .0590, -.0345, .0284), root, steel, bevel=.0006, parent=G)
tube("glasses_bridge", smooth_path([(-.0110, -.0405, .0270), (-.005, -.0430, .0310), (.005, -.0430, .0310), (.0110, -.0405, .0270)], 5), .0018, root, frame, 10, parent=G)
finish(a, {
    "02_closeup_glasses": dict(direction=(-.4, -1, .55), box=((-.08, -.07, .12), (.08, .08, .19)), lens=70),
    "03_spines": dict(direction=(.15, -1, .15), box=((-.10, -.11, .02), (.06, -.08, .12)), lens=70),
}, hero=(-.45, -1, .40))
