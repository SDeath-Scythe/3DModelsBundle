"""Marble column with a carved capital. Two arches of the arcade meet on its top, 2.10 m up."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from moorish import *
a = args()
root = start("arch-column")
stone = mat("marble_cream", "#ffffff", .28, tex="marble_cream.jpg", coat=.3); ws = plaster()
bm = bmesh.new(); sq = lambda w, d, r, z: [Vector((x, y, z)) for x, y in rounded_rect(w, d, r)]
box("plinth", (.42, .42, .10), (0, 0, .05), root, stone, bevel=.006, uv=.8)
r = .118
def torus(z, h, r0, r1, n=8): return [(r0 + (r1 - r0) * math.sin(math.pi * i / n), z + h * i / n) for i in range(n + 1)]
lathe("base", torus(.10, .052, .170, .196) + [(.160, .156)] + [(.152, .168)] + torus(.176, .034, .148, .166) + [(.138, .216), (.127, .232), (r, .262)], root, stone, 64, smooth=50, uv=.8)
sh = lathe("shaft", [(r, .262)] + [(r - .010 * (i / 12) ** 1.6, .262 + 1.318 * i / 12) for i in range(1, 13)], root, stone, 48, smooth=60, uv=.8)
lay = sh.data.uv_layers.active.data                                          # the marble goes round the shaft, with one seam at the back
for p in sh.data.polygons:
    c = p.center; am = math.atan2(c.x, -c.y)
    for li in p.loop_indices: v = sh.data.vertices[sh.data.loops[li].vertex_index].co; d = math.atan2(v.x, -v.y) - am; lay[li].uv = ((am + (d + math.pi) % (2 * math.pi) - math.pi) / (2 * math.pi), v.z / .8)
lathe("fillet", [(r - .010, .254), (r + .006, .254), (r + .007, .259), (r + .006, .264), (r - .010, .264)], root, stone, 48, smooth=50, uv=.8)
z0 = 1.58; q = r - .010
lathe("neck", [(q, z0)] + torus(z0 + .006, .026, q + .004, q + .024) + [(q + .003, z0 + .034), (q + .003, z0 + .052)], root, ws, 48, smooth=50)
# the capital: a round basket that turns into a rectangle, with two rows of leaves
def ring(z, t, w, d):
    out = []
    for i in range(64):
        an = 2 * math.pi * i / 64; c, s = math.cos(an), math.sin(an); e = 2 + 7 * t
        out.append(Vector((math.copysign(abs(c) ** (2 / e), c) * w, math.copysign(abs(s) ** (2 / e), s) * d, z)))
    return out
z1 = z0 + .050; H = .330
W = lambda t: (q + .002 + (.232 - q) * t ** 2.2, q + .002 + (.150 - q) * t ** 2.2)
loft("basket", [ring(z1 + H * i / 14, min(1, i / 14 * 1.05) ** 1.5, *W(i / 14)) for i in range(15)], root, ws, smooth=60, uv=.4)
def leaf(bm, an, zb, h, w, turnout):
    c, s = math.cos(an), math.sin(an); g = []
    for i in range(13):
        t = i / 12; zz = zb + h * (t - .42 * (max(0, t - .66) / .34) ** 1.6); tt = min(1, (zz - z1) / H); W0, D0 = W(max(0, tt)); e = 2 + 7 * min(1, tt * 1.05) ** 1.5
        rad = 1 / ((abs(c) / W0) ** e + (abs(s) / D0) ** e) ** (1 / e); ww = w * (math.sin(math.pi * min(.96, .20 + .76 * t)) ** .7) * (1 + .10 * math.sin(t * 26)); row = []
        for k in range(9):
            u = k / 4 - 1; rr_ = rad + .010 + .008 * math.cos(u * math.pi) * (1 - t * .4) - .007 * math.exp(-(u * 9) ** 2) + turnout * max(0, t - .45) ** 2 * 3.3 - .012 * u * u
            row.append(bm.verts.new((rr_ * c - u * ww * s, rr_ * s + u * ww * c, zz - .010 * u * u * t)))
        g.append(row)
    for p, n_ in zip(g, g[1:]):
        for k in range(8): bm.faces.new((p[k], p[k + 1], n_[k + 1], n_[k]))
for name, zb, h, n, off, w, to in (("leaves_low", z1 + .004, .165, 8, [22.5 + 45 * i for i in range(8)], .044, .040), ("leaves_high", z1 + .100, .215, 8, [0, 33, 90, 147, 180, 213, 270, 327], .046, .046)):
    bm = bmesh.new()
    for i in range(n): leaf(bm, math.radians(off[i]), zb, h, w, to)
    o = from_bm(name, bm, root, mat("plaster_leaf", "#ece3d1", .82, double=True), smooth=70); m = o.modifiers.new("t", "SOLIDIFY"); m.thickness = .010; m.offset = -1; apply_mods(o); o.data.shade_smooth()
zt = z1 + H
bm = bmesh.new()
box("slab_low", (.480, .318, .024), (0, 0, zt + .012), root, ws, bevel=.005)
box("slab_block", (2 * FOOT - .030, .290, .070), (0, 0, zt + .059), root, ws, bevel=.003)
box("slab_top", (2 * FOOT + .016, THICK + .016, 2.10 - zt - .094), (0, 0, (2.10 + zt + .094) / 2), root, ws, bevel=.004)
for s, y in ((1, -.1455), (-1, .1455)):
    p = panel(f"slab_carving_{'front' if s > 0 else 'back'}", -.216, .216, zt + .032, zt + .086, y if s > 0 else -y, root, carved(), .054)
    if s < 0: p.rotation_euler.z = math.pi
finish(a, {
    "02_capital": dict(direction=(-.45, -1, -.12), box=((-.27, -.18, 1.55), (.27, .18, 2.12)), lens=80),
    "03_base": dict(direction=(.5, -1, .5), box=((-.22, -.22, 0), (.22, .22, .5)), lens=70),
}, hero=(-.6, -1, .15))
