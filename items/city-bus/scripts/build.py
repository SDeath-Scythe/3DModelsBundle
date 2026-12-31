"""A white and green city bus, 11 m long, 2.5 m wide and 3.1 m high. The front faces -Y and the doors are on its right side (-X). It stands on z = 0. Background only: the windows are dark and there is nothing inside."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *
from lettering import letters

a = args()
root = start("city-bus")
body, green, black, rubber, glass, rim = mat("paint_white", "#f1f1ee", .28, coat=.8), mat("paint_accent", "#2f7d6d", .32, coat=.7), mat("plastic_black", "#1b1c1e", .5), mat("rubber_black", "#1f2022", .75), mat("glass_tinted", "#1d272b", .06, metal=.3, coat=.6), mat("metal_silver", "#c3c5c6", .3, metal=1)
lamp, red, amber, sign = mat("light_clear", "#e6edf0", .08, metal=.35, coat=.8), mat("light_red", "#a5121a", .15, coat=.8), mat("light_amber", "#e07a12", .2, coat=.8), mat("sign_amber", "#ffb43a", .5, emit="#ffb43a", estr=1.0)
L, W, Z0, Z1, WR, FA, RA = 5.45, 1.25, .30, 2.95, .48, -2.75, 3.05
rake = lambda z: .30 * max(0, (z - 1.05) / 1.9) ** 1.4 + .05 * max(0, (.8 - z) / .5)          # how far the front leans back at each height


def ring(y, d=0, k=0): return [Vector((x * (1 - d / W), y + k * rake(z), z)) for x, z in ((x, z + (Z0 + Z1) / 2) for x, z in rounded_rect(2 * W, Z1 - Z0 - 2 * d, .16 if not d else .14, 5))]
o = loft("body", [ring(-L, .10, 1), ring(-L + .04, .04, 1), ring(-L + .12, 0, 1), ring(-L + .9, 0, 0), ring(L - .10), ring(L - .03, .03), ring(L, .08)], root, body, smooth=40)
bm = bmesh.new()                                                                            # the wheel arches
for y in (FA, RA): bm_prism(bm, [(y + .60 * math.cos(t), WR + .60 * math.sin(t)) for t in (2 * math.pi * i / 40 for i in range(40))], -2, 2, plane="yz")
bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new("c"); bm.to_mesh(me); bm.free(); c = bpy.data.objects.new("c", me); bpy.context.scene.collection.objects.link(c)
m = o.modifiers.new("b", "BOOLEAN"); m.operation, m.solver, m.object = "DIFFERENCE", "EXACT", c; o.data.materials.append(black); me.materials.append(black); apply_mods(o); bpy.data.objects.remove(c)
for p in o.data.polygons:
    q = p.center
    if abs(p.normal.x) < .5 and any(math.hypot(q.y - y, q.z - WR) < .605 for y in (FA, RA)): p.material_index = 1


def side(name, s, y0, y1, z0, z1, out, m, bevel=0): return box(name, (.02, y1 - y0, z1 - z0), (s * (W + out - .01), (y0 + y1) / 2, (z0 + z1) / 2), root, m, bevel=bevel)
def nose(name, x0, x1, z0, z1, out, m, back=False, n=6):                                    # a thin plate that follows the front, or the flat back
    bm = bmesh.new(); f = (lambda z, t: L + out - t) if back else (lambda z, t: -L + rake(z) - out + t); V = [[bm.verts.new((x, f(z, t), z)) for x, t in ((x0, 0), (x1, 0), (x1, .03), (x0, .03))] for z in (z0 + (z1 - z0) * i / n for i in range(n + 1))]
    for r, q in zip(V, V[1:]): [bm.faces.new((r[i], r[(i + 1) % 4], q[(i + 1) % 4], q[i])) for i in range(4)]
    bm.faces.new(V[0]); bm.faces.new(V[-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return from_bm(name, bm, root, m, smooth=30)


DOORS = ((-4.95, -3.65), (-.75, .75))
for s, n in ((1, "left"), (-1, "right")):
    side(f"window_band_{n}", s, -4.98, 5.10, 1.28, 2.42, .006, black)
    cuts = [-4.94, -3.62, -2.2, -.80, .80, 2.2, 3.6, 5.06]
    for i, (y0, y1) in enumerate(zip(cuts, cuts[1:])):
        if s < 0 and i in (0, 3): continue
        side(f"window_{n}_{i+1}", s, y0 + .03, y1 - .03, 1.32, 2.38, .010, glass)
        if i not in (0,): side(f"vent_line_{n}_{i+1}", s, y0 + .03, y1 - .03, 2.06, 2.085, .013, black)
    spans = [(-5.0, FA - .62), (FA + .62, RA - .62), (RA + .62, 5.2)] if s > 0 else [(-3.60, FA - .62), (FA + .62, -.80), (.80, RA - .62), (RA + .62, 5.2)]
    for i, (y0, y1) in enumerate(spans): side(f"stripe_{n}_{i+1}", s, y0, y1, .62, .92, .004, green); side(f"skirt_{n}_{i+1}", s, y0, y1, .32, .40, .004, black)
    side(f"stripe_top_{n}", s, -4.98, 5.2, 2.50, 2.58, .004, green)
for i, (y0, y1) in enumerate(DOORS):
    side(f"door_{i+1}_frame", -1, y0, y1, .36, 2.44, .012, black)
    for j in range(2): h = (y1 - y0) / 2; side(f"door_{i+1}_leaf_{j+1}", -1, y0 + .05 + h * j, y0 + h * (j + 1) - .05, .48, 2.36, .016, glass)
nose("windscreen_frame", -1.10, 1.10, 1.02, 2.80, .006, black); nose("windscreen", -1.06, 1.06, 1.10, 2.38, .010, glass); nose("route_sign", -.92, .92, 2.46, 2.72, .010, black)
t = math.atan2(rake(2.7) - rake(2.48), .22); e = empty("route_text", root, (0, -L + rake(2.59) - .0135, 2.59)); e.rotation_euler.x = -t; letters("route_words", "24  CENTRE", .19, root, sign, (0, 0, 0), parent=e, res=5)
nose("front_stripe", -1.08, 1.08, .66, .92, .004, green); nose("bumper", -1.12, 1.12, .32, .56, .02, black); nose("plate", -.26, .26, .39, .50, .026, body)
for s in (-1, 1):
    nose(f"headlamp_frame_{'lr'[s < 0]}", *sorted((s * .66, s * 1.08)), .70, .90, .010, black, n=1); nose(f"headlamp_{'lr'[s < 0]}", *sorted((s * .69, s * .90)), .73, .87, .014, lamp, n=1); nose(f"indicator_{'lr'[s < 0]}", *sorted((s * .92, s * 1.05)), .73, .87, .014, amber, n=1)
    nose(f"rear_lamp_{'lr'[s < 0]}", *sorted((s * .92, s * 1.10)), 1.00, 1.36, .006, red, True, 1); nose(f"rear_indicator_{'lr'[s < 0]}", *sorted((s * .92, s * 1.10)), 1.38, 1.52, .006, amber, True, 1)
    tube(f"mirror_arm_{'lr'[s < 0]}", [Vector((s * 1.05, -5.18, 2.62)), Vector((s * 1.25, -5.42, 2.66)), Vector((s * 1.36, -5.50, 2.50))], .018, root, black, 6); box(f"mirror_{'lr'[s < 0]}", (.20, .09, .40), (s * 1.38, -5.50, 2.28), root, black, bevel=.03, seg=2)
nose("rear_window", -.95, .95, 1.62, 2.42, .006, glass, True, 1); nose("rear_grille", -.80, .80, .72, 1.22, .006, black, True, 1); nose("rear_bumper", -1.12, 1.12, .32, .54, .02, black, True, 1); nose("rear_plate", -.26, .26, .57, .68, .008, body, True, 1)
for i in (-1, 1): tube(f"wiper_{i+2}", [Vector((i * .5 - .35, -L + rake(1.13) - .03, 1.13)), Vector((i * .5 + .28, -L + rake(1.62) - .03, 1.62))], .010, root, black, 6)
for i, (y, l) in enumerate(((-2.6, 1.9), (2.2, 2.4))): loft(f"roof_unit_{i+1}", [[Vector((x, y + v, z)) for x, v in rounded_rect(1.7 - d, l - d, .15, 4)] for z, d in ((Z1 - .02, 0), (Z1 + .10, .02), (Z1 + .16, .14))], root, body, smooth=30)
for n, x, y in (("front_left", 1, FA), ("front_right", -1, FA), ("rear_left", 1, RA), ("rear_right", -1, RA)): wheel(n, x * 1.215, y, WR, .28, root, rim, rubber)
for n, y in (("front", FA), ("rear", RA)): cyl(f"axle_{n}", .06, 2.0, (-1.0, y, WR), root, black, 10, axis="x")

finish(a, {
    "02_closeup_front": dict(direction=(-.45, -1, .1), box=((-1.4, -5.6, .3), (1.4, -4.5, 3.0)), lens=55),
    "03_back": dict(direction=(.6, 1, .25), lens=55),
}, hero=(-.75, -1, .28))
