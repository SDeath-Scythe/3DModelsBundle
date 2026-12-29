"""A pair of white hotel slippers with closed toes. Toes face -Y."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("slippers")
towel = mat("fabric_towel", "#f4f2ec", .97, normal="velvet_n.jpg", nstr=.7, sheen=.5)
sole_m = mat("rubber_light", "#d5d2ca", .8)
bind = mat("fabric_band", "#b7ad98", .9, normal="linen_n.jpg", nstr=.3)
L = .285
KEY = [(0, 0), (.012, .015), (.04, .0255), (.10, .0335), (.20, .0365), (.38, .0360), (.55, .0415), (.70, .0480), (.80, .0485), (.89, .0425), (.955, .0305), (.988, .0160), (1, 0)]
def half(u):
    for (u0, w0), (u1, w1) in zip(KEY, KEY[1:]):
        if u <= u1: return w0 + (w1 - w0) * (u - u0) / (u1 - u0)
    return 0
us = [.5 - .5 * math.cos(math.pi * i / 60) for i in range(61)]
hw = [half(u) for u in us]
for _ in range(3): hw = [0] + [(hw[i - 1] + 2 * hw[i] + hw[i + 1]) / 4 for i in range(1, 60)] + [0]
def W(u): 
    i = min(range(61), key=lambda i: abs(us[i] - u)); j = min(max(i + (1 if u > us[i] else -1), 0), 60)
    return hw[i] if i == j else hw[i] + (hw[j] - hw[i]) * abs(u - us[i]) / abs(us[j] - us[i])
def slipper(n, s, x0, ang):
    P = empty(n, root, (x0, 0, 0)); P.rotation_euler.z = math.radians(ang)
    cx = lambda u: s * (.0065 * math.sin(math.pi * min(u / .6, 1)) - .010 * max(0, u - .55) / .45)      # the outer side curves, the big toe is on the inside
    Y = lambda u: L / 2 - L * u
    def outline(g=0): return [(cx(u) + (W(u) + g if 0 < i < 60 else 0), Y(u) - g * (1 if u > .5 else -1) * (abs(2 * u - 1) ** 6)) for i, u in enumerate(us)] + [(cx(u) - (W(u) + g), Y(u)  - g * (1 if u > .5 else -1) * (abs(2 * u - 1) ** 6)) for u in us[-2:0:-1]]
    def thin(pts):
        out = [pts[0]]
        for q in pts[1:]:
            if math.dist(q, out[-1]) > .0022 and math.dist(q, pts[0]) > .0022: out.append(q)
        return out
    prism(f"{n}_sole", thin(outline()), 0, .0058, root, sole_m, plane="xy", bevel=.0012, parent=P)
    prism(f"{n}_insole", thin(outline(-.0016)), .0056, .0140, root, towel, plane="xy", bevel=.0024, seg=3, uv=3, parent=P)
    tube(f"{n}_edge", [Vector((x, y, .0066)) for x, y in thin(outline(.0003))], .0024, root, bind, 8, closed=True, parent=P)
    # the upper: a sheet from one edge of the sole over the foot to the other
    U0 = .43; NU, NF = 30, 30; H = .047
    def up(u, f, off=0):
        t = (u - U0) / (1 - U0); h = H * (1 - max(t, 0) ** 2.9) ** .62 * (1 + .04 * math.sin(3 * t)); w = W(u) + .0006
        c, q = math.cos(f), math.sin(f); fade = 1 - max(t, 0) ** 6
        x = cx(u) + (w + off) * math.copysign(abs(c) ** .80, c) - s * .0035 * q * fade
        return Vector((x, Y(u) - off * t ** 4, .0070 + (h + off) * q ** .85 + fade * .0011 * noise.noise(Vector((x * 30, u * 9, s)))))
    bm = bmesh.new(); g = []
    for i in range(NU + 1):
        t = 1 - (1 - i / NU) ** 1.6; u = U0 + (.996 - U0) * t
        g.append([bm.verts.new(up(u - (.050 * math.sin(math.pi * j / NF) ** 2) * (1 - t) ** 3 * -1, math.pi * j / NF)) for j in range(NF + 1)])
    lay = bm.loops.layers.uv.new("UVMap"); uv = {}; tip = bm.verts.new((cx(1), Y(1) + .0002, .0085))
    for i, r in enumerate(g):                                # texture: across the foot from the middle, and along it
        d = [0]
        for p, q in zip(r, r[1:]): d.append(d[-1] + (q.co - p.co).length)
        for p, e in zip(r, d): uv[p] = ((e - d[-1] / 2) / 3, r[NF // 2].co.y / 3)
    uv[tip] = (0, tip.co.y / 3)
    for r0, r1 in zip(g, g[1:]):
        for j in range(NF): bm.faces.new((r0[j], r0[j + 1], r1[j + 1], r1[j]))
    for j in range(NF): bm.faces.new((g[-1][j], g[-1][j + 1], tip))
    for f in bm.faces:
        for l in f.loops: l[lay].uv = uv[l.vert]
    edge = [v.co.copy() for v in g[0]]
    o = from_bm(f"{n}_upper", bm, root, towel, smooth=80, keep_uv=True, parent=P)
    md = o.modifiers.new("t", "SOLIDIFY"); md.thickness = .0036; md.offset = -1; md.thickness_clamp = .8; apply_mods(o); o.data.shade_smooth()
    tube(f"{n}_piping", edge, .0028, root, bind, 10, parent=P)
slipper("slipper_left", 1, .062, 3); slipper("slipper_right", -1, -.062, -3)          # as the wearer sees them: the toes face -Y
finish(a, {
    "02_closeup_toes": dict(direction=(-.5, -1, .7), box=((-.12, -.15, 0), (.12, .02, .07)), lens=65),
    "03_from_behind": dict(direction=(.5, 1, .7), lens=65),
}, hero=(-.6, -1, .75))
