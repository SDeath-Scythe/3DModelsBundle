"""A small delivery truck with a closed box, 6.2 m long, 2.2 m wide and 2.9 m high. The front faces -Y. It stands on z = 0. Background only: the windows are dark and there is nothing inside."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *
from lettering import letters

a = args()
root = start("box-truck")
body, cargo, black, rubber, glass, rim = mat("paint_white", "#f1f1ee", .28, coat=.8), mat("box_cream", "#e6ddcb", .45), mat("plastic_black", "#1b1c1e", .5), mat("rubber_black", "#1f2022", .75), mat("glass_tinted", "#1d272b", .06, metal=.3, coat=.6), mat("metal_silver", "#c3c5c6", .3, metal=1)
lamp, red, amber, accent = mat("light_clear", "#e6edf0", .08, metal=.35, coat=.8), mat("light_red", "#a5121a", .15, coat=.8), mat("light_amber", "#e07a12", .2, coat=.8), mat("paint_accent", "#b5532f", .4)
FA, RA, WR = -2.15, 1.55, .38
# ---- the cab: an outline seen from the side, with rounded edges
P = [(-3.05, .38), (-3.08, .95), (-3.02, 1.12), (-2.62, 1.98), (-2.45, 2.08), (-1.42, 2.10), (-1.38, 2.02), (-1.38, .38)]
bm = bmesh.new(); bm_prism(bm, P, -.96, .96, plane="yz"); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bmesh.ops.bevel(bm, geom=[e for e in bm.edges if e.calc_face_angle(0) > .3], offset=.05, segments=3, profile=.5, affect="EDGES", clamp_overlap=True); o = from_bm("cab", bm, root, (body, black), smooth=35)
bm = bmesh.new(); bm_prism(bm, [(FA + .47 * math.cos(t), WR + .47 * math.sin(t)) for t in (2 * math.pi * i / 36 for i in range(36))], -2, 2, plane="yz"); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new("c"); bm.to_mesh(me); bm.free(); c = bpy.data.objects.new("c", me); bpy.context.scene.collection.objects.link(c); me.materials.append(black)
m = o.modifiers.new("b", "BOOLEAN"); m.operation, m.solver, m.object = "DIFFERENCE", "EXACT", c; apply_mods(o); bpy.data.objects.remove(c)
for p in o.data.polygons:
    if abs(p.normal.x) < .5 and math.hypot(p.center.y - FA, p.center.z - WR) < .475: p.material_index = 1


def front(y0, z0, y1, z1, x, t=.012, o=.004):                                               # a plate on a sloping part of the front, x = half widths at the foot and the top
    n = Vector((0, -(z1 - z0), y1 - y0)).normalized(); bm = bmesh.new(); f = [Vector((s * w, y, z)) for s, w, y, z in ((-1, x[0], y0, z0), (1, x[0], y0, z0), (1, x[1], y1, z1), (-1, x[1], y1, z1))]
    A, B = [bm.verts.new(p + n * o) for p in f], [bm.verts.new(p + n * (o - t)) for p in f]; bm.faces.new(A); bm.faces.new(B[::-1]); [bm.faces.new((A[i], B[i], B[(i + 1) % 4], A[(i + 1) % 4])) for i in range(4)]; bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return bm
from_bm("windscreen_frame", front(-3.00, 1.16, -2.64, 1.94, (.90, .86)), root, black, smooth=0); from_bm("windscreen", front(-2.978, 1.21, -2.663, 1.89, (.86, .82), o=.008), root, glass, smooth=0)
for s, n in ((1, "left"), (-1, "right")):
    for k, q, m, e in (("frame", [(-2.78, 1.16), (-1.55, 1.16), (-1.55, 1.92), (-2.46, 1.92)], black, .004), ("glass", [(-2.72, 1.20), (-1.59, 1.20), (-1.59, 1.88), (-2.44, 1.88)], glass, .008)): prism(f"side_window_{n}_{k}", q, s * .94, s * (.96 + e), root, m, plane="yz")
    box(f"door_line_{n}", (.02, .012, .70), (s * .952, -1.52, .80), root, black, bevel=0); box(f"door_handle_{n}", (.03, .16, .035), (s * .965, -1.68, 1.03), root, black, bevel=.008)
    box(f"headlamp_{n}", (.30, .03, .16), (s * .74, -3.082, .80), root, lamp, bevel=.012); box(f"indicator_{n}", (.10, .03, .16), (s * .52, -3.080, .80), root, amber, bevel=.012)
    tube(f"mirror_arm_{n}", [Vector((s * .92, -2.72, 1.42)), Vector((s * 1.10, -2.80, 1.45))], .015, root, black, 6); box(f"mirror_{n}", (.16, .07, .34), (s * 1.15, -2.80, 1.50), root, black, bevel=.02)
box("grille", (.84, .03, .16), (0, -3.080, .80), root, black, bevel=.01); box("bumper", (1.94, .14, .24), (0, -3.08, .48), root, black, bevel=.03); box("plate_front", (.44, .01, .11), (0, -3.153, .48), root, body, bevel=.002)
for i in (-1, 1): tube(f"wiper_{i+2}", [Vector((i * .4 - .25, -3.018, 1.165)), Vector((i * .4 + .2, -2.86, 1.52))], .009, root, black, 6)
# ---- the box and the frame under it
for j, y in enumerate((-.85, .60, 2.5)):
    box(f"cross_beam_{j+1}", (1.9, .08, .09), (0, y, .765), root, black, bevel=0)
    if j < 2: [box(f"guard_hanger_{'lr'[s < 0]}_{j+1}", (.04, .06, .16), (s * .955, y, .74), root, black, bevel=0) for s in (-1, 1)]
box("cargo_box", (2.16, 4.10, 2.10), (0, 1.05, 1.86), root, cargo, bevel=.012)
for s in (-1, 1):
    n = "lr"[s < 0]; box(f"box_rail_top_{n}", (.04, 4.12, .08), (s * 1.075, 1.05, 2.88), root, rim, bevel=0); box(f"box_rail_foot_{n}", (.04, 4.12, .10), (s * 1.075, 1.05, .86), root, rim, bevel=0)
    for j, y in enumerate((-1.0, 3.1)): box(f"box_post_{n}_{j+1}", (.05, .05, 2.1), (s * 1.066, y - .001 + (.012 if j else -.012) * 0, 1.86), root, rim, bevel=0)
    box(f"stripe_{n}", (.006, 3.95, .30), (s * 1.081, 1.05, 1.26), root, accent, bevel=0); e = empty(f"name_{n}", root, (s * 1.0815, 1.05, 2.05)); e.rotation_euler.z = math.radians(90 * s); letters(f"name_words_{n}", "DELIVERY", .46, root, accent, (0, 0, 0), parent=e, res=6)
    box(f"chassis_{n}", (.10, 5.6, .27), (s * .40, .2, .675), root, black, bevel=0); box(f"side_guard_{n}", (.04, 1.7, .22), (s * .98, -.12, .56), root, rim, bevel=0); box(f"mudguard_{n}", (.30, 1.05, .04), (s * .88, RA, .80), root, black, bevel=0)
    box(f"rear_lamp_{n}", (.24, .05, .11), (s * .84, 3.10, .68), root, red, bevel=.01); box(f"rear_indicator_{n}", (.10, .05, .11), (s * .66, 3.10, .68), root, amber, bevel=.01); box(f"back_door_{n}", (1.0, .02, 1.94), (s * .515, 3.105, 1.88), root, cargo, bevel=.006); cyl(f"door_bar_{n}", .014, 1.9, (s * .10, 3.135, .93), root, rim, 8)
box("rear_beam", (1.9, .08, .16), (0, 3.04, .66), root, black, bevel=.01); box("plate_back", (.44, .01, .11), (0, 3.085, .66), root, body, bevel=.002); box("roof_deflector", (1.5, .5, .26), (0, -1.72, 2.20), root, body, bevel=.08, seg=3)
for n, x, y in (("front_left", 1, FA), ("front_right", -1, FA), ("rear_left", 1, RA), ("rear_right", -1, RA)): wheel(n, x * (.95 if y < 0 else 1.0), y, WR, .22, root, rim, rubber)
for n, y in (("front", FA), ("rear", RA)): cyl(f"axle_{n}", .05, 1.6, (-.8, y, WR), root, black, 10, axis="x")

finish(a, {
    "02_closeup_front": dict(direction=(.45, -1, .1), box=((-1.1, -3.2, .3), (1.1, -2.2, 2.2)), lens=55),
    "03_back": dict(direction=(.6, 1, .25), lens=55),
}, hero=(.8, -1, .28))
