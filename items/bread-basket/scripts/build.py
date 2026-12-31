"""Woven basket with a linen cloth, round rolls, croissants and three flat breads. Stands on z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
import food as F, random
a = args(); root = start("bread-basket"); r = random.Random(8)
reed = mat("weave_reed", "#9a6b3c", .75, normal="weave_n.jpg", nstr=.6); cane = mat("cane", "#9a6b3c", .6); linen = mat("fabric_napkin", "#f3f0e8", .9, normal="linen_n.jpg", nstr=.4)
crust = mat("bread_crust", "#ffffff", .5, tex="food_crust.jpg", coat=.15); pale = mat("bread_pale", "#f0dcb4", .8, tex="food_skin.jpg"); seed = mat("sesame", "#f1e3c0", .7)
W, D, H = .400, .270, .085
rr = lambda g, z, k=0: [Vector((x, y, z)) for x, y in rounded_rect(W - 2 * g, D - 2 * g, .07 - g * .5, 9)]
loft("basket", [rr(.028, .002), rr(.024, .004), rr(.002, H - .004), rr(.002, H), rr(.008, H), rr(.010, H - .004), rr(.032, .012)], root, reed, uv=.16, smooth=40)
for z, g, q in ((H + .002, .005, .0058), (.004, .024, .0045)): tube(f"rim_{int(z * 1000)}", rr(g, z), q, root, cane, 8, closed=True)
for s, n in ((-1, "left"), (1, "right")): tube(f"handle_{n}", smooth_path([(s * (W / 2 - .006), -.045, H), (s * (W / 2 + .012), -.040, H + .030), (s * (W / 2 + .016), 0, H + .040), (s * (W / 2 + .012), .040, H + .030), (s * (W / 2 - .006), .045, H)], 5), .0048, root, cane, 8)
# the cloth: laid in, with soft corners over the rim
bm = bmesh.new(); n = 96; rows = []
for k, (g, z) in enumerate(((.060, .045), (.034, .060), (.014, H + .006), (.002, H + .0175), (-.006, H + .011), (-.010, H - .005))):
    base = rr(g, z); L = []
    for i in range(len(base)):
        p = base[i]; t = math.atan2(p.y / D, p.x / W); wv = math.sin(t * 13) * .5 + math.sin(t * 7 + 1) * .5; out = Vector((p.x / W, p.y / D, 0)).normalized()
        L.append(bm.verts.new(p + out * (.0075 * wv + .0060) * (k > 2) + Vector((0, 0, (-.034 * max(0, math.cos(4 * t + math.pi)) ** 1.5 - .008 * wv) * (k == 5) + .0040 * wv * (k > 1)))))
    rows.append(L)
for A, B in zip(rows, rows[1:]):
    for i in range(len(A)): bm.faces.new((A[i], A[(i + 1) % len(A)], B[(i + 1) % len(A)], B[i]))
bm.faces.new(rows[0][::-1]); c = from_bm("cloth", bm, root, linen, smooth=70, uv=.25); m = c.modifiers.new("t", "SOLIDIFY"); m.thickness = .0014; m.offset = 0
bm = bmesh.new()
def roll(x, y, z, d=.088, s=0):
    F.blob(bm, (d, d * .94, d * .72), (x, y, z), (r.uniform(-9, 9), r.uniform(-9, 9), r.uniform(0, 360)), r.random() * 20, .035, 1.5, 3, 0, flat=.72)
    for _ in range(s):
        t, q = r.uniform(0, 6.28), .30 * d * math.sqrt(r.random()); F.blob(bm, (.0042, .0026, .0016), (x + q * math.cos(t), y + q * math.sin(t), z + d * .36 * math.sqrt(max(0, 1 - (q / d * 2) ** 2)) + .0008), (0, 0, r.uniform(0, 180)), 1, 0, 1, 1, 2)
for i in range(4): roll(-.128 + .084 * i, -.066 + r.uniform(-.006, .006), .083, s=26 if i % 2 else 0)
for i in range(3): roll(-.110 + .088 * i, .010, .088, s=0 if i % 2 else 26)
roll(-.060, -.032, .134, .086, 30); roll(.030, -.026, .135, .086)
for x, y, z, t in ((.128, -.020, .110, 60), (.110, .045, .105, 95), (.080, .010, .142, 40)): F.croissant(bm, (x, y, z), (0, 8, t), 1.12, 0)
from_bm("rolls", bm, root, [crust, pale, seed], smooth=180, uv=.11)
bm = bmesh.new()                                            # flat breads stand at the back
for k in range(3):
    M4 = F.place((-.045 + .055 * k, .085 - .012 * k, .125 - .004 * k), (76 - 4 * k, 0, 6 - 9 * k)); b = bmesh.new(); bmesh.ops.create_circle(b, cap_ends=False, segments=36, radius=.088); b.free()
    ring = [[bm.verts.new(M4 @ Vector((q * math.cos(t) * (1 + .03 * math.sin(3 * t + k)), q * math.sin(t), h + .0035 * noise.noise(Vector((q * math.cos(t) * 40, q * math.sin(t) * 40, k * 9)))))) for t in (2 * math.pi * j / 36 for j in range(36))] for q, h in ((.02, 0), (.06, 0), (.084, .001), (.088, .004), (.084, .008), (.06, .010), (.02, .009))]
    for A, B in zip(ring, ring[1:]):
        for j in range(36): bm.faces.new((A[j], A[(j + 1) % 36], B[(j + 1) % 36], B[j]))
    bm.faces.new(ring[0][::-1]); bm.faces.new(ring[-1])
bmesh.ops.recalc_face_normals(bm, faces=bm.faces); from_bm("flat_breads", bm, root, mat("bread_flat", "#e3bd86", .8, tex="food_skin.jpg"), smooth=60, uv=.16)
finish(a, {"02_breads": dict(direction=(-.4, -1, .7), box=((-.16, -.11, .06), (.16, .09, .19)), lens=65)}, hero=(-.45, -1, .55))
