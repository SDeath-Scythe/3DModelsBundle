"""Small white table vase with one red rose."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("bud-vase")
china = mat("china_white", "#f5f2ec", .3, coat=.3)
rose = mat("petal_red", "#b3202b", .7, double=True, sheen=.4)
green = mat("leaf_green", "#3f6b37", .6, double=True)
lathe("vase", [(0, .0025), (.0215, .0025), (.0225, 0), (.0250, 0), (.0275, .0025), (.0335, .0170), (.0350, .0310), (.0320, .0460), (.0230, .0640), (.0150, .0820), (.0125, .0980), (.0135, .1120), (.0165, .1210), (.0168, .1222), (.0158, .1226), (.0112, .1120), (.0100, .0980), (.0125, .0820), (.0200, .0640), (.0200, .0600), (0, .0600)], root, china, 72, smooth=60)
STEM = smooth_path([Vector((-.0050, .002, .0615)), Vector((.0030, 0, .110)), Vector((.0060, -.002, .150)), Vector((.0100, -.006, .194))], 8)
tube("stem", STEM, .0017, root, green, 10)
def leaf(name, base, d, ln, w, droop):
    d = Vector(d).normalized(); tube(name + "_stalk", [base, base + d * .0075], .0009, root, green, 8); base = base + d * .0060
    bm = bmesh.new(); side = d.cross(Vector((0, 0, 1))).normalized(); up = side.cross(d); g = []
    for i in range(43):
        t = i / 42; ww = w * math.sin(math.pi * min(.985, t * .97 + .02) ** .8) ** .85; c = base + d * ln * t + up * (.010 * math.sin(math.pi * t) - droop * t * t)
        g.append([bm.verts.new(c + side * ww * s + up * ww / w * (.0035 * abs(s) + .0004 * math.sin(t * 60) * abs(s) ** 3)) for s in (-1, -.6, -.2, .2, .6, 1)])
    for r0, r1 in zip(g, g[1:]):
        for j in range(5): bm.faces.new((r0[j], r0[j + 1], r1[j + 1], r1[j]))
    o = from_bm(name, bm, root, green, smooth=80); m = o.modifiers.new("t", "SOLIDIFY"); m.thickness = .0006; m.offset = 0; m.thickness_clamp = .5; apply_mods(o); o.data.shade_smooth()
leaf("leaf_left", STEM[14], (-.8, -.35, .55), .050, .0125, .010); leaf("leaf_right", STEM[11], (.85, .25, .50), .044, .0110, .012)
# the flower: petals set in a spiral, tight in the middle and open outside
F = STEM[-1]; ax = (STEM[-1] - STEM[-3]).normalized(); q = Vector((0, 0, 1)).rotation_difference(ax)
lathe("hip", [(0, -.0075), (.0028, -.0070), (.0055, -.0020), (.0060, .0030), (0, .0050)], root, green, 24, loc=F)
bpy.data.objects["hip"].rotation_mode = "QUATERNION"; bpy.data.objects["hip"].rotation_quaternion = q
n = 17
for i in range(n):
    e = i / (n - 1); th = i * 2.39996; r = .0025 + .0125 * e ** .9; h = .0300 - .0050 * e; span = 2.5 - .9 * e; flare = .0010 + .0125 * e ** 2
    bm = bmesh.new(); g = []; M, N = 12, 16
    for j in range(M + 1):
        v = j / M; row = []
        for k in range(N + 1):
            s = 2 * k / N - 1; wv = (math.sin(math.pi * (.10 + .55 * v)) ** .7) * (1 - .30 * v ** 6)
            ang_ = th + s * span * .5 * wv; top = h * (v - .16 * v * v * s * s)
            rr_ = (.0022 + (r - .0022) * min(1, v * 2.6) ** .6) + flare * v ** 3 + .0012 * e * noise.noise(Vector((s * 2, v * 3, i))) - .0014 * (1 - e) * v ** 4
            row.append(bm.verts.new(Vector((rr_ * math.cos(ang_), rr_ * math.sin(ang_), .0010 + top - .0035 * e * v ** 5))))
        g.append(row)
    for r0, r1 in zip(g, g[1:]):
        for k in range(N): bm.faces.new((r0[k], r0[k + 1], r1[k + 1], r1[k]))
    o = from_bm(f"petal_{i+1:02d}", bm, root, rose, loc=F, smooth=80); m = o.modifiers.new("t", "SOLIDIFY"); m.thickness = .0005; m.offset = 0; m.thickness_clamp = .5; apply_mods(o); o.data.shade_smooth()
    o.rotation_mode = "QUATERNION"; o.rotation_quaternion = q
bm = bmesh.new()
for i in range(5):
    t = 2 * math.pi * i / 5; c, s = math.cos(t), math.sin(t); v = [bm.verts.new(p) for p in (Vector((.004 * c - .003 * s, .004 * s + .003 * c, 0)), Vector((.004 * c + .003 * s, .004 * s - .003 * c, 0)), Vector((.013 * c + .002 * s, .013 * s - .002 * c, .001)), Vector((.022 * c, .022 * s, -.006)), Vector((.013 * c - .002 * s, .013 * s + .002 * c, .001)))]
    bm.faces.new(v)
o = from_bm("sepals", bm, root, green, loc=F, smooth=60); o.rotation_mode = "QUATERNION"; o.rotation_quaternion = q; m = o.modifiers.new("t", "SOLIDIFY"); m.thickness = .0008; m.offset = 0; apply_mods(o); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(o.data); bm.free()
finish(a, {
    "02_closeup_rose": dict(direction=(-.5, -1, .7), box=((-.03, -.045, .165), (.05, .035, .235)), lens=80),
    "03_leaves": dict(direction=(.3, -1, .25), box=((-.05, -.04, .09), (.06, .04, .19)), lens=80),
}, hero=(-.5, -1, .35))
