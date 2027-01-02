"""Two poached eggs on thick yoghurt with chilli butter and dill, in a speckled bowl, with two slices of toast."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from dishes import *

a = args()
root = start("turkish-eggs")
R = deep_bowl(root, clay("#efeae0"), .098, .046, .056, .0052); z0 = .0270
sw = lambda x, y: (lambda r, t: z0 + .0035 * (r / .088) ** 3 + .0016 * math.sin(r * 260 - t * 2 + 1) * min(1, r / .03) * (r < .086))(math.hypot(x, y), math.atan2(y, x)); field("yoghurt", R(z0 + .0035) + .0016, sw, root, mat("yoghurt", "#fbf8f0", .40, coat=.15), 30, 84)
e1 = poached("egg_left", (-.030, -.006, z0 - .0030), root, 3); e2 = poached("egg_right", (.030, -.022, z0 - .0030), root, 8); D_ = Vector((.22, -1, 0)).normalized(); C_ = Vector((.0305, -.0235, 0))
bm = bmesh.new(); bm.from_mesh(e2.data); near = [e for e in bm.edges if all(v.co.z > z0 + .004 and abs((v.co - C_).dot(Vector((-D_.y, D_.x, 0)))) < .008 for v in e.verts)]; bmesh.ops.subdivide_edges(bm, edges=near, cuts=1, use_grid_fill=True)
for v in bm.verts: q = v.co - C_; s_ = q.dot(Vector((-D_.y, D_.x, 0))); l_ = q.dot(D_); k = math.exp(-(s_ / .0028) ** 4) * max(0, 1 - (l_ / .0125) ** 6); v.co.z -= .0060 * k * (v.co.z > z0 + .002)
bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 3]); bm.to_mesh(e2.data); bm.free(); e2.data.shade_smooth()
qe = over(e1, e2, bpy.data.objects["yoghurt"]); q0 = soft_over(qe, .003); q = lambda x, y: q0(x, y) + .0003; yk = mat("egg_yolk", "#f29a12", .18, coat=.5); qy = soft_over(qe, .0015); W_ = lambda t: .0042 + .0052 * t
zy = lambda x, y: qy(x, y) + .0026 * math.exp(-(((Vector((x, y, 0)) - C_).dot(D_) + .001) / .0095) ** 6); zy0 = zy; zy = lambda x, y: (lambda l: max(zy0(x, y), .0427 - 1.45 * (l - .023)) if l > .023 else zy0(x, y))((Vector((x, y, 0)) - C_).dot(D_)); flow("yolk", [tuple((C_ + D_ * l_)[:2]) for l_ in (-.0105, -.004, .003, .0095, .016, .023, .0275, .032)], W_, zy, root, yk, .0011, 12); puddle("yolk_pool", tuple((C_ + D_ * .0335)[:2]), .0078, q, root, yk, .0011, 2, .12, 9, 48)
bt = mat("chilli_butter", "#d8480f", .14, coat=.5, alpha=.84)
for i, (x, y, r, w_) in enumerate(((.006, .020, .0185, .12), (-.014, -.048, .0165, .12), (.058, .014, .0110, .12), (-.033, -.008, .0095, .16), (-.063, -.020, .0048, .04), (-.052, -.040, .0036, .04), (.058, -.048, .0044, .04), (.018, -.066, .0034, .04), (-.060, .012, .0040, .04), (.008, -.008, .0030, .04), (.071, -.014, .0036, .04))): puddle(f"butter_{i+1}", (x, y), r, q, root, bt, .0010, i + 3, w_, 12 if r > .009 else 5, 72 if r > .009 else 28)
scatter("chilli_flakes", spread(70, .070, q, 9), root, mat("chilli_red", "#a3221a", .6), .0023, 3, "flake"); H = bmesh.new(); rnd = random.Random(6)
for x, y, z in spread(26, .066, q, 15):
    t = rnd.uniform(0, 6.28)
    for j in range(7): u = j / 6; d = Vector((math.cos(t), math.sin(t), .18)); p = Vector((x, y, z + .0012)) + d * .012 * u; bm_leaf(H, p, d + Vector((-d.y, d.x, 0)) * (1 if j % 2 else -1) * .9, .0052 * (1.1 - .4 * u), [(0, 0), (.5, .09), (1, 0)], .05, .1)
one_uv(H, "dill", root, herb("#4f7f34"), .05, smooth=40)
for i, (x, y, rz) in enumerate(((-.0172, .0464, .60), (-.0488, .0450, .60))):
    bm = bmesh.new(); S = [(.046 * math.cos(t) * (1 + .05 * math.cos(3 * t)), .034 * math.sin(t) * (1 + (.16 if math.sin(t) > 0 else 0)) + .030) for t in [2 * math.pi * k / 56 for k in range(56)]]; T = Matrix.Translation((x, y, z0 - .001 + .004 * i)) @ Matrix.Rotation(rz, 4, "Z") @ Matrix.Rotation(math.radians(68), 4, "X"); N = lambda p: .0009 * noise.noise(Vector(p) * 190)
    F = [[bm.verts.new(T @ Vector((px * k, (py - .030) * k + .030, zz + s_ * (.0004 * (k < 1)) + N((px * k, py * k, zz + i))))) for px, py in S] for zz, s_, k in ((0, 0, .5), (0, 0, .95), (.0015, 0, 1), (.0105, 0, 1), (.0120, 0, .95), (.0120, 0, .5))]
    for A, B in zip(F, F[1:]): [bm.faces.new((A[k], A[(k + 1) % 56], B[(k + 1) % 56], B[k])) for k in range(56)]
    bm.faces.new(F[0][::-1]); bm.faces.new(F[-1]); ob = from_bm(f"bread_{i+1}", bm, root, mat("bread_toasted", "#ffffff", .85, tex="bread_crumb.jpg"), smooth=50, uv=.11); ob.data.materials.append(mat("bread_crust", "#a8642e", .75))
    for p in ob.data.polygons:
        if 2 * 56 <= p.index < 3 * 56: p.material_index = 1
finish(a, {"02_closeup_egg": dict(direction=(.2, -1, .8), box=((0, -.06, .02), (.065, .02, .06)), lens=70),
           "03_closeup_butter": dict(direction=(-.4, -1, 1.0), box=((-.07, -.06, .02), (.02, .05, .05)), lens=70)}, hero=(-.40, -1, .85))
