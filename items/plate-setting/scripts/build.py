"""Breakfast place setting: linen place mat, dinner plate, side plate and a napkin folded to a point. The guest sits at -Y."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("plate-setting")
china = mat("china_white", "#f7f5f0", .16, coat=.5)
line = mat("metal_gold", "#b8935a", .3, metal=1)
linen = mat("fabric_linen", "#c9b99d", .92, normal="linen_n.jpg", nstr=.8)
napkin = mat("fabric_napkin", "#f3f0e8", .9, normal="linen_n.jpg", nstr=.4)
hem = mat("fabric_hem", "#a8967a", .9, normal="linen_n.jpg", nstr=.5)
def rr(w, h, r, z): return [Vector((x, y, z)) for x, y in rounded_rect(w, h, r, 5)]
loft("place_mat", [rr(.448, .318, .006, 0), rr(.450, .320, .007, .0006), rr(.450, .320, .007, .0016), rr(.448, .318, .006, .0021)], root, linen, uv=.25, smooth=40)
tube("place_mat_hem", [Vector((x, y, .0019)) for x, y in rounded_rect(.430, .300, .005, 4)], .0009, root, hem, 6, closed=True)
def plate(n, R, x, y, z, rim):
    k = R / .135
    p = [(0, .0040 * k), (.076 * k, .0040 * k), (.078 * k, 0), (.083 * k, 0), (.085 * k, .0045 * k), (.098 * k, .0125 * k), (R - .003, .0225 * k), (R, .0236 * k), (R + .0002, .0246 * k), (R - .0012, .0252 * k), (R - .006, .0243 * k), (.097 * k, .0165 * k), (.089 * k, .0105 * k), (.080 * k, .0084 * k), (0, .0082 * k)]
    lathe(n, p, root, china, 96, loc=(x, y, z), smooth=60)
    def top(r):                                              # height of the upper side of the rim
        for (r1, z1), (r0, z0) in zip(p[-6:], p[-5:]):
            if r >= r0: return z0 + (z1 - z0) * (r - r0) / (r1 - r0)
    e, f = R - rim, R - rim + .0016
    lathe(n + "_line", [(e, top(e) + .0003), (f, top(f) + .0003), (f, top(f) - .0005), (e, top(e) - .0005)], root, line, 96, loc=(x, y, z), smooth=60)
plate("dinner_plate", .130, .035, -.012, .0021, .0055)
plate("side_plate", .075, -.1495, .0845, .0021, .0040)
# the napkin: two layers of cloth that lean together and stand open at the back
def point(name, k, dy, th):
    bm = bmesh.new(); g = []; N, M = 40, 26
    apex = Vector((0, .010, .118 * k))
    for i in range(M + 1):
        t = i / M * .985; row = []
        for j in range(N + 1):
            s = 2 * j / N - 1
            b = Vector((.074 * k * s, -.044 * k + .088 * k * abs(s) ** 1.7 + .0045 * math.exp(-(s / .07) ** 2), .0005))
            q = b.lerp(apex, t); q.y += dy - .0065 * math.sin(math.pi * t) * (1 - s * s) + .0010 * noise.noise(Vector((s * 3, t * 4, k * 9)))
            row.append(bm.verts.new(q))
        g.append(row)
    for r0, r1 in zip(g, g[1:]):
        for j in range(N): bm.faces.new((r0[j], r0[j + 1], r1[j + 1], r1[j]))
    o = from_bm(name, bm, root, napkin, loc=(.035, -.016, .0021 + .0086), smooth=60, uv=.25); m = o.modifiers.new("t", "SOLIDIFY"); m.thickness = th; m.offset = 0; m.thickness_clamp = .5; apply_mods(o); o.data.shade_smooth()
point("napkin", 1, 0, .0022); point("napkin_inner", .93, .0065, .0022)
finish(a, {
    "02_closeup_napkin": dict(direction=(-.5, -1, .7), box=((-.06, -.11, 0), (.14, .08, .13)), lens=75),
    "03_side_plate": dict(direction=(-.7, -1, .9), box=((-.235, .01, 0), (-.05, .17, .03)), lens=75),
}, hero=(-.45, -1, .8))
