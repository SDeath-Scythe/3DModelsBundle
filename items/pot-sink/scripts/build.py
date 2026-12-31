"""Large double sink for a hotel kitchen with a spring spray tap. The back is on y = 0, the front faces -Y."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
import food as F, random
a = args(); root = start("pot-sink")
steel = mat("steel_brushed", "#c3c6c8", .32, metal=1); dark = mat("metal_dark", "#3a3b3d", .4, metal=.9); black = mat("plastic_black", "#1f1f21", .5); chrome = mat("metal_chrome", "#dfe1e3", .08, metal=1)
W, D, H = 1.400, .700, .900; B = [(-.660, -.060), (.0, .600)]; Y0, Y1 = -.600, -.130; DEEP = .300
B = [(-.630, -.020), (.020, .630)]
xs = [-W / 2, B[0][0], B[0][1], B[1][0], B[1][1], W / 2]; ys = [-D, Y0, Y1, 0]
bm = bmesh.new()
V = {}
def v(x, y, z): return V.setdefault((round(x, 5), round(y, 5), round(z, 5)), bm.verts.new((x, y, z)) if (round(x, 5), round(y, 5), round(z, 5)) not in V else None)
for i in range(5):
    for j in range(3):
        if j == 1 and i in (1, 3): continue
        bm.faces.new([v(x, y, H) for x, y in ((xs[i], ys[j]), (xs[i + 1], ys[j]), (xs[i + 1], ys[j + 1]), (xs[i], ys[j + 1]))])
for (x0, x1) in B:
    P = [(x0, Y0), (x1, Y0), (x1, Y1), (x0, Y1)]
    for (p, q) in zip(P, P[1:] + P[:1]): bm.faces.new((v(*p, H), v(*p, H - DEEP), v(*q, H - DEEP), v(*q, H)))
    bm.faces.new([v(*p, H - DEEP) for p in P])
P = [(x, -D) for x in xs[:-1]] + [(W / 2, y) for y in ys[:-1]] + [(x, 0) for x in xs[:0:-1]] + [(-W / 2, y) for y in ys[:0:-1]]   # the turned down edge, split where the top is
for p, q in zip(P, P[1:] + P[:1]): bm.faces.new((v(*p, H), v(*p, H - .050), v(*q, H - .050), v(*q, H)))
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
if sum(f.normal.z for f in bm.faces if abs(f.calc_center_median().z - H) < 1e-4) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
bmesh.ops.bevel(bm, geom=[e for e in bm.edges if len(e.link_faces) == 2 and e.calc_face_angle(0) > .7], offset=.012, segments=4, profile=.5, affect="EDGES", clamp_overlap=True)
o = from_bm("sink", bm, root, steel, smooth=40); m = o.modifiers.new("t", "SOLIDIFY"); m.thickness = .0016; m.offset = -1
box("back_edge", (W, .018, .120), (0, -.009, H + .058), root, steel, bevel=.003)
for i, (x0, x1) in enumerate(B): lathe(f"drain_{i + 1}", [(0, .0018), (.030, .0018), (.034, .0040), (.040, .0040), (.044, .0006), (0, .0006)], root, dark, 32, loc=((x0 + x1) / 2, (Y0 + Y1) / 2, H - DEEP), smooth=35); tube(f"waste_{i + 1}", smooth_path([((x0 + x1) / 2, (Y0 + Y1) / 2, H - DEEP - .001), ((x0 + x1) / 2, (Y0 + Y1) / 2, .46), ((x0 + x1) / 2, -.25, .40), ((x0 + x1) / 2, -.020, .40)], 6), .022, root, black, 14)
for i, (x, y) in enumerate(((-1, -D + .045), (1, -D + .045), (-1, -.050), (1, -.050))):
    x *= W / 2 - .045; cyl(f"leg_{i + 1}", .0200, H - .088, (x, y, .040), root, steel, 24); lathe(f"foot_{i + 1}", [(0, 0), (.022, 0), (.024, .004), (.020, .014), (.0215, .040), (0, .040)], root, black, 24, loc=(x, y, 0), smooth=35)
box("shelf", (W - .060, D - .080, .026), (0, -D / 2 - .004, .200), root, steel, bevel=.004, seg=3)
tx = 0; lathe("tap_base", [(0, 0), (.030, 0), (.030, .008), (.020, .014), (.018, .080), (.014, .086), (0, .086)], root, chrome, 32, loc=(tx, -.072, H + .0002), smooth=40)
for s, n, c in ((-1, "hot", "#b5453a"), (1, "cold", "#3f6fa8")):
    rod(f"tap_{n}", .009, .070, (tx + s * .035, -.072, H + .050), root, chrome, 16, axis="x"); box(f"tap_{n}_lever", (.012, .060, .008), (tx + s * .068, -.095, H + .056), root, chrome, bevel=.002); cyl(f"tap_{n}_dot", .005, .0012, (tx + s * .068, -.072, H + .0600), root, mat("dot_" + n, c, .4), 14)
arch = smooth_path([(tx, -.072, H + .080), (tx, -.072, H + .420), (tx, -.110, H + .560), (tx, -.215, H + .610), (tx, -.315, H + .550), (tx, -.335, H + .420)], 10)
tube("tap_hose", arch, .0065, root, black, 10)
bm = bmesh.new(); L = [Vector(p) for p in arch]; acc = [0]
for p, q in zip(L, L[1:]): acc.append(acc[-1] + (q - p).length)
turns = 58; pts = []; k = 0
for i in range(turns * 9 + 1):
    s = acc[-1] * i / (turns * 9)
    while k < len(L) - 2 and acc[k + 1] < s: k += 1
    p = L[k].lerp(L[k + 1], (s - acc[k]) / max(1e-9, acc[k + 1] - acc[k])); t = (L[k + 1] - L[k]).normalized(); u = Vector((1, 0, 0)); w_ = t.cross(u); q = 2 * math.pi * i / 9; pts.append(p + (u * math.cos(q) + w_ * math.sin(q)) * .0135)
bm_tube(bm, pts, .0019, 5); from_bm("tap_spring", bm, root, chrome, smooth=60)
lathe("tap_spray", [(0, -.110), (.022, -.110), (.026, -.104), (.021, -.070), (.013, -.040), (.013, .012), (.010, .016), (0, .016)], root, black, 28, loc=(tx, -.336, H + .410), smooth=40)
tube("tap_hook", smooth_path([(tx, -.072, H + .330), (tx, -.180, H + .345), (tx, -.300, H + .345), (tx, -.316, H + .345)], 5), .0048, root, chrome, 10); tube("tap_hook_ring", [(tx + .0185 * math.cos(t), -.3355 + .0185 * math.sin(t), H + .345) for t in (2 * math.pi * j / 24 for j in range(24))], .0038, root, chrome, 8, closed=True)
finish(a, {"02_the_tap": dict(direction=(-.7, -1, .35), box=((-.20, -.40, .88), (.20, 0, 1.52)), lens=60), "03_the_bowls": dict(direction=(-.2, -1, 1.1), box=((-.70, -.70, .60), (.70, 0, .95)), lens=50)}, hero=(-.5, -1, .45))
