"""Wheel stop: a long rubber block with yellow reflective marks that stops a car's wheels at the end of a parking space."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("wheel-stop")
rubber = mat("rubber_black", "#26272a", .85)
yellow = mat("tape_yellow", "#e2b01c", .35, coat=.5)
steel = mat("metal_silver", "#b9bcbd", .3, metal=1)
L = 1.80; prof = [(-.075, 0), (-.075, .022), (-.071, .030), (-.047, .092), (-.040, .099), (-.030, .1015), (.030, .1015), (.040, .099), (.047, .092), (.071, .030), (.075, .022), (.075, 0)]
def ends(x):                                                 # the ends slope down
    k = 1 if abs(x) < L / 2 - .10 else max(.0, (L / 2 - abs(x)) / .10); return [Vector((x, y * (.86 + .14 * k), z * (.30 + .70 * k))) for y, z in prof]
xs = [-L / 2, -L / 2 + .008, -L / 2 + .05, -L / 2 + .10]; xs += [-.60, -.2, .2, .60] + [-x for x in reversed(xs)]
loft("block", [ends(x) for x in xs], root, rubber, smooth=35, soft_end=.004)
bm = bmesh.new()                                             # the bolts sit in holes
for x in (-.495, .495): bm_cyl(bm, .026, .0835, .1200, 40, c=(x, 0, 0))
me = bpy.data.meshes.new("holes"); bm.to_mesh(me); bm.free(); me.materials.append(rubber); H = bpy.data.objects.new("holes", me); bpy.context.scene.collection.objects.link(H); B = bpy.data.objects["block"]
m_ = B.modifiers.new("b", "BOOLEAN"); m_.operation = "DIFFERENCE"; m_.solver = "EXACT"; m_.object = H; apply_mods(B); bpy.data.objects.remove(H)
y0, z0, y1, z1 = -.0702, .032, -.0478, .090                  # the sloping side, where the marks lie
for i, x in enumerate((-.66, -.33, 0, .33, .66)):
    for s, n in ((1, "front"), (-1, "back")):
        bm = bmesh.new(); d = Vector((0, -(z1 - z0), (y0 - y1) * -1)).normalized() * .0012; d.y *= s
        P = [Vector((x - .0175 + sx * .105 + sk, s * (y0 + (y1 - y0) * t), z0 + (z1 - z0) * t)) for sx, t, sk in ((-1, .08, 0), (1, .08, 0), (1, .92, .035), (-1, .92, .035))]
        A = [bm.verts.new(p + d) for p in P]; B = [bm.verts.new(p - d) for p in P]; bm.faces.new(A); bm.faces.new(B[::-1])
        for j in range(4): bm.faces.new((A[j], B[j], B[(j + 1) % 4], A[(j + 1) % 4]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces); from_bm(f"mark_{n}_{i+1}", bm, root, yellow)
for i, x in enumerate((-.495, .495)):
    cyl(f"washer_{i+1}", .022, .0035, (x, 0, .0830), root, steel, 32, bev=.001); cyl(f"bolt_{i+1}", .012, .0110, (x, 0, .0860), root, steel, 6, bev=.0012)
finish(a, {
    "02_closeup_end": dict(direction=(-.8, -1, .6), box=((-.92, -.08, 0), (-.40, .08, .11)), lens=60),
    "03_bolt": dict(direction=(.3, -1, 1.0), box=((.34, -.08, .02), (.66, .08, .115)), lens=60),
}, hero=(-.7, -1, .55))
