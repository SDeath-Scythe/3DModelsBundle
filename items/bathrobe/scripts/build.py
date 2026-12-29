"""White bathrobe with a shawl collar, belt and pockets, on a wood hanger. Back towards y = 0.
z = 0 is the top of the peg that the hanger hangs on, 62 mm out from the wall: it fits the item `wall-hook` at the same spot."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("bathrobe")
towel = mat("fabric_towel", "#f4f2ec", .97, normal="velvet_n.jpg", nstr=.7, sheen=.5)
wood = mat("wood_walnut", "#ffffff", .42, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.35)
steel = mat("metal_silver", "#cfcfce", .2, metal=1)
DROP = .040                                                  # the robe hangs this much lower, clear of the hook's lower arm
YC, HEM, VW = -.066, -1.235 - DROP, .430                            # middle plane, hem, where the belt sits
EX = 2.5
def lerp(K, v):
    for (p, q), (r, s) in zip(K, K[1:]):
        if v <= r: t = max(0, (v - p) / (r - p)); t = t * t * (3 - 2 * t); return q + (s - q) * t
    return K[-1][1]
WIDE = [(0, .222), (.10, .226), (.28, .222), (VW, .200), (.60, .226), (1, .268)]
FRONT = [(0, .0040), (.005, .0095), (.012, .0115), (.030, .0160), (.10, .036), (.25, .046), (VW, .041), (.62, .052), (1, .066)]
BACK = [(0, .0040), (.005, .0095), (.012, .0110), (.030, .0140), (.10, .030), (.25, .036), (VW, .034), (.62, .042), (1, .050)]
FOLD = [(0, 0), (.08, .0008), (.30, .0045), (VW - .03, .0032), (VW, .0026), (VW + .06, .0060), (.75, .0120), (1, .0165)]
def ztop(x): return -.046 - DROP - .27 * abs(x) - .30 * max(0, abs(x) - .17) ** 1.5 * 4
def ang(x, wide): c = max(-1, min(1, x / wide)); return math.acos(math.copysign(abs(c) ** (EX / 2), c))
def surf(v, th, off=0):
    """A point on the cloth: v = 0 at the shoulder and 1 at the hem, th = angle round the body, -90 at the front."""
    c, s = math.cos(th), math.sin(th); w = lerp(WIDE, v)
    x = w * math.copysign(abs(c) ** (2 / EX), c); d = lerp(FRONT if s < 0 else BACK, v)
    y = math.copysign(abs(s) ** (2 / EX), s) * d
    u = x * (1 if s < 0 else -1) * 1.0 + (0 if s < 0 else 1.7)      # distance along the cloth, more or less
    k = lerp(FOLD, v); g = lerp([(0, 1), (VW, 1), (VW + .10, 1.0), (1, .80)], v)
    f = math.sin(u * 62 * g + 1.7 * math.sin(u * 9 + 2.2 * v) + 1.1) * .62 + .38 * math.sin(u * 27 + 3 * v + .4) + .3 * noise.noise(Vector((u * 8, v * 5, 2)))
    n = Vector((c * d * 1.2, s * w, 0)).normalized()
    p = Vector((x, YC + y, ztop(x) + v * (HEM - ztop(x)))) + n * (k * f + off)
    p.y = min(p.y, -.0045)
    return p
def front_y(x, z, off=0):
    v = max(0, min(1, (z - ztop(x)) / (HEM - ztop(x)))); th = -ang(x, lerp(WIDE, v)); return surf(v, th, off), v
VV = [0, .004, .010, .022, .036, .052, .070, .090, .112, .136, .162, .190, .220, .250, .280, .310, .340, .368, .392, .412, VW, .448, .468, .492, .52, .55, .585, .62, .66, .70, .74, .78, .82, .86, .90, .94, .97, .988, 1]
NECK = .074
def edge(v, over):                                           # where the front edges run: from the neck to past the middle
    t = min(1, max(0, v / (VW - .02))); t = t ** .92
    lo = .062 if over else -.060
    top = -NECK if over else NECK
    x = top + (lo - top) * t
    return x + (0 if v < VW else (v - VW) * (-.055 if over else .050))
NT = 210
def sheet(vs, th0, th1, off, name, thick, **k):
    bm = bmesh.new(); lay = bm.loops.layers.uv.new("UVMap"); G = []
    for v in vs:
        t0, t1 = th0(v), th1(v); dense = [surf(v, t0 + (t1 - t0) * i / 500, off(v, i / 500)) for i in range(501)]; L = [0]
        for p, q in zip(dense, dense[1:]): L.append(L[-1] + (q - p).length)
        j, row = 0, []
        for i in range(NT + 1 if "nt" not in k else k["nt"] + 1):
            s = L[-1] * i / (NT if "nt" not in k else k["nt"])
            while j < 499 and L[j + 1] < s: j += 1
            row.append((bm.verts.new(dense[j].lerp(dense[j + 1], min(1, (s - L[j]) / max(L[j + 1] - L[j], 1e-9)))), s))
        G.append(row)
    for a_, b_ in zip(G, G[1:]):
        for i in range(len(a_) - 1):
            f = bm.faces.new((a_[i][0], b_[i][0], b_[i + 1][0], a_[i + 1][0]))
            for l, (vv, s) in zip(f.loops, (a_[i], b_[i], b_[i + 1], a_[i + 1])): l[lay].uv = (s / 3, vv.co.z / 3)
    o = from_bm(name, bm, root, towel, smooth=80, keep_uv=True)
    m = o.modifiers.new("t", "SOLIDIFY"); m.thickness = thick; m.offset = 0; apply_mods(o); o.data.shade_smooth(); return o
th_under = lambda v: -ang(edge(v, False), lerp(WIDE, v))
th_over = lambda v: 2 * math.pi - ang(edge(v, True), lerp(WIDE, v))
sheet(VV, th_under, th_over, lambda v, t: .0145 * max(0, min(1, (t - .72) / .16)) * min(1, v / .12), "robe_body", .0042)
def round_uv(o, path, sx):
    """Texture that runs round the sleeve and along it, with no steps."""
    lay = o.data.uv_layers[0].data; run = [0]
    for p, q in zip(path, path[1:]): run.append(run[-1] + (q - p).length)
    def at(p):
        p = Vector((p.x * sx, p.y, p.z)); i = min(range(len(path)), key=lambda i: (path[i] - p).length); d = (path[min(i + 1, len(path) - 1)] - path[max(i - 1, 0)]).normalized()
        u = Vector((-d.z, 0, d.x)); r = p - path[i]; return math.atan2(r.y, r.dot(u)) / (2 * math.pi), run[i] + r.dot(d)
    for f in o.data.polygons:
        q = [at(o.data.vertices[o.data.loops[l].vertex_index].co) for l in f.loop_indices]; b0 = q[0][0]
        for l, (b, r) in zip(f.loop_indices, q): lay[l].uv = ((b - round(b - b0)) * .10, r / 3)
# sleeves: hollow tubes that hang from the shoulders, with turned back cuffs
for sx, s in ((-1, "left"), (1, "right")):
    path = smooth_path([Vector((.176, YC, -.150 - DROP)), Vector((.216, YC, -.192 - DROP)), Vector((.258, YC + .002, -.282 - DROP)), Vector((.279, YC + .003, -.420 - DROP)), Vector((.290, YC, -.580 - DROP)), Vector((.296, YC - .002, -.700 - DROP))], 7)
    n = len(path); T = [(path[min(i + 1, n - 1)] - path[max(i - 1, 0)]).normalized() for i in range(n)]
    def ring(i, k, wob, m=56, dz=0):
        t = i / (n - 1); p, d = path[i] + T[i] * dz, T[i]; u = Vector((-d.z, 0, d.x)); out = []
        wx, wy = lerp([(0, .040), (.18, .050), (.45, .055), (1, .061)], t) * k, lerp([(0, .020), (.12, .030), (.30, .036), (1, .040)], t) * k
        for q in range(m):
            b = 2 * math.pi * q / m; c, e = math.cos(b), math.sin(b)
            f = wob * (.0042 * math.sin(3 * b + 5 * t) + .0030 * math.sin(5 * b - 3 * t + sx) + .0050 * noise.noise(Vector((c * 1.6 + sx * 5, e * 1.6, t * 7))) + .0032 * math.sin(t * 34 + 2.2 * c) * math.exp(-((t - .30) / .16) ** 2))
            v_ = p + u * (wx + f) * math.copysign(abs(c) ** .92, c) + Vector((0, 1, 0)) * (wy + f) * math.copysign(abs(e) ** .92, e)
            out.append(Vector((sx * v_.x, min(v_.y, -.005), v_.z)))
        return out
    rings = [ring(i, 1, min(1, i / 5)) for i in range(n)] + [ring(n - 1, .985, 1, dz=.002), ring(n - 1, .93, 1), ring(n - 3, .92, 1), ring(n - 8, .90, 1), ring(n - 11, .86, 1)]
    round_uv(loft(f"sleeve_{s}", rings, root, towel, uv=3, smooth=80), path, sx)
    c0 = n - 7
    cuff = [ring(i, k, 1) for i, k in ((c0, 1.015), (c0, 1.105), (c0 + 1, 1.13), (c0 + 3, 1.125), (n - 2, 1.125), (n - 1, 1.115))] + [ring(n - 1, 1.09, 1, dz=.0045), ring(n - 1, 1.01, 1, dz=.0045), ring(n - 1, .985, 1), ring(n - 3, .985, 1), ring(c0 + 1, .985, 1)]
    round_uv(loft(f"cuff_{s}", cuff, root, towel, uv=3, smooth=80, closed=True), path, sx)
# shawl collar: one long soft band, from the belt up over the shoulder, round the neck and down again
def strip(pts, w, t, m=9):                                  # pts = (point, across, face), w across, t thick
    rs = []
    for i, (p, ac, fc) in enumerate(pts):
        e = i / (len(pts) - 1); ww = w(e); ring = []
        for u, v_ in rounded_rect(ww, t, t * .48, 5): ring.append(p + ac * u + fc * (v_ + .0035 * (1 - (2 * u / ww) ** 2)))
        rs.append(ring)
    return rs
def collar_side(over, m=26):
    out = []; sg = -1 if over else 1
    for i in range(m):
        v = (VW - .014 if over else .33) * (1 - i / (m - 1)) + .018 * (i / (m - 1))     # the lower one ends where the upper one covers it
        x = edge(v, over); z = ztop(x) + v * (HEM - ztop(x)); x1 = edge(max(v - .02, 0), over); z1 = ztop(x1) + max(v - .02, 0) * (HEM - ztop(x1))
        d = Vector((x1 - x, 0, z1 - z)).normalized(); ac = Vector((d.z * sg, 0, -d.x * sg)); 
        if ac.x * sg < 0: ac = -ac
        c = Vector((x, 0, z)) + ac * .024; q, _ = front_y(c.x, c.z)
        y = q.y - (.0195 if over else .0045 + .0070 * max(0, min(1, (.20 - v) / .10))) - .004 * (i / (m - 1))
        out.append((Vector((c.x, y, c.z)), ac, Vector((0, -1, 0))))
    return out
L_, R_ = collar_side(True), collar_side(False)
def joinneck(p, q, m=22):
    """Round the back of the neck, turning the band from lying on the front to standing at the back."""
    out = []; p0, a0, f0 = p; q0, a1, f1 = q
    ctr = [p0, Vector((p0.x * .90, YC + .004, p0.z + .020)), Vector((0, -.0300, -.050 - DROP)), Vector((q0.x * .90, YC + .004, q0.z + .020)), q0]
    P = smooth_path(ctr, 14); back = Vector((0, .45, -1)).normalized(); fb = Vector((0, 1, .25)).normalized()
    for i, c in enumerate(P[1:-1], 1):
        e = i / (len(P) - 1); k = 1 - abs(2 * e - 1); k = min(1, k * 1.15); k = k * k * (3 - 2 * k); A, F = (a0, f0) if e < .5 else (a1, f1)
        side = Vector((-1 if e < .5 else 1, 0, 0)) * math.sin(math.pi * min(1, k)) * .8
        ac = (A * (1 - k) + back * k).normalized(); d = (P[i + 1] - P[i - 1]).normalized(); ac = (ac - d * ac.dot(d)).normalized()
        fc = (F * (1 - k) + fb * k + side).normalized(); fc = (fc - d * fc.dot(d)); fc = (fc - ac * fc.dot(ac)).normalized()
        out.append((c, ac, fc))
    return out
band = L_ + joinneck(L_[-1], R_[-1]) + R_[::-1]
loft("collar", strip(band, lambda e: .050 + .022 * math.sin(math.pi * e) ** .7, .0115), root, towel, uv=3, smooth=70, soft_end=0)
# belt round the waist, a knot and two tails
zb = -.540 - DROP
def bring(off, dz, m=120):
    out = []
    for i in range(m):
        th = 2 * math.pi * i / m - math.pi / 2; c, s = math.cos(th), math.sin(th); w, d = .2045 + off, (.0660 if s < 0 else .0405) + off
        out.append(Vector((w * math.copysign(abs(c) ** (2 / EX), c), min(YC + d * math.copysign(abs(s) ** (2 / EX), s), -.0036 - off * .1), zb + dz + .004 * math.sin(3 * th))))
    return out
h = .0215
loft("belt", [bring(-.0035, -h + .002), bring(0, -h), bring(.0030, -h + .003), bring(.0035, 0), bring(.0030, h - .003), bring(0, h), bring(-.0035, h - .002), bring(-.0040, 0)], root, towel, closed=True, uv=3, smooth=70)
KY = YC - .0660 - .012; KX = .018
bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=36, v_segments=22, radius=1)
for v in bm.verts:
    q = v.co.copy(); r = 1 + .10 * math.sin(q.x * 5 + q.z * 4) + .06 * noise.noise(q * 2.2)
    v.co = Vector((math.copysign(abs(q.x) ** .75, q.x) * .0300 * r, q.y * .0150 * r, math.copysign(abs(q.z) ** .7, q.z) * .0265 * r))
from_bm("belt_knot", bm, root, towel, loc=(KX, KY, zb), uv=3, smooth=80)
for s, dx, ln, sw in (("left", -.030, .36, -.5), ("right", .026, .31, .6)):
    oy = (.002, 0, 0, -.007, -.011) if s == "left" else (.002, .004, .002, 0, -.002)              # they fall straight, close to the cloth
    P = [Vector((KX + dx * u, KY + y, zb - z)) for u, y, z in zip((.35, .9, 1.25, 1.45, 1.5), oy, (.012, .055, ln * .45, ln * .75, ln))]
    P = smooth_path(P, 7); rs = []
    for i, p in enumerate(P):
        e = i / (len(P) - 1); tw = sw * .55 * math.sin(math.pi * e) ; w_ = .024 + .014 * min(1, e * 4)
        A_ = Vector((math.cos(tw), -math.sin(tw), 0)); N_ = Vector((math.sin(tw), math.cos(tw), 0)) * -1
        rs.append([p + A_ * u + N_ * (v + .0040 * math.sin(3 * math.pi * u / w_) * (1 - e * .5)) for u, v in rounded_rect(w_, .0066, .0030, 4) ] if False else [p + A_ * (w_ * (k / 8 - .5)) + N_ * (.0033 + .0035 * math.sin(math.pi * k / 8) * (1 - .5 * e)) for k in range(9)] + [p + A_ * (w_ * (k / 8 - .5)) + N_ * (-.0033 + .0035 * math.sin(math.pi * k / 8) * (1 - .5 * e)) for k in range(8, -1, -1)])
    loft(f"belt_tail_{s}", rs, root, towel, uv=3, smooth=60)
    p = P[-1]; box(f"belt_hem_{s}", (.0395, .0100, .0140), (p.x, p.y - .0014, p.z + .006), root, towel, bevel=.0030, seg=3, uv=3)
# pockets lying on the cloth, with a turned over top edge
for sx, s in ((-1, "left"), (1, "right")):
    def lay(x, z):                                           # the left front lies on top, so it stands a little further out
        if sx > 0: return 0
        v = (z - ztop(x)) / (HEM - ztop(x)); th = 2 * math.pi - ang(x, lerp(WIDE, v)); t = (th - th_under(v)) / (th_over(v) - th_under(v))
        return .0145 * max(0, min(1, (t - .72) / .16))
    def pocket(nm, z0, z1, w, off, thick, m=5):
        bm = bmesh.new(); g = []
        for i in range(m + 1):
            z = z0 + (z1 - z0) * i / m; g.append([bm.verts.new(front_y(sx * .124 + w * (j / 16 - .5), z, off + lay(sx * .124 + w * (j / 16 - .5), z))[0]) for j in range(17)])
        for a_, b_ in zip(g, g[1:]):
            for j in range(16): bm.faces.new((a_[j], a_[j + 1], b_[j + 1], b_[j]))
        o = from_bm(nm, bm, root, towel, smooth=80, uv=3); md = o.modifiers.new("t", "SOLIDIFY"); md.thickness = thick; md.offset = 0; apply_mods(o); o.data.shade_smooth()
    pocket(f"pocket_{s}", -.885 - DROP, -.715 - DROP, .130, .0050, .0050, 10); pocket(f"pocket_edge_{s}", -.732 - DROP, -.700 - DROP, .134, .0084, .0096, 3)
# wood hanger with a steel hook over the peg
tube("hanger_hook", [Vector((.0205 * math.cos(math.radians(200 - k * 15)), -.062, -.0188 + .0205 * math.sin(math.radians(200 - k * 15)))) for k in range(17)] + [Vector(p) for p in ((.0100, -.0625, -.0400), (0, -.0640, -.0480), (0, YC, -.0600), (0, YC, -.0960))], .0017, root, steel, 10)
loft("hanger", [[Vector((x, YC + v, z - DROP + u)) for u, v in rounded_rect(.026 - .008 * abs(x) / .2, .0135, .006, 4)] for x, z in ((-.190, -.1125), (-.150, -.0990), (-.090, -.0840), (-.040, -.0740), (0, -.0690), (.040, -.0740), (.090, -.0840), (.150, -.0990), (.190, -.1125))], root, wood, dome=.003, uv=.6)
finish(a, {
    "02_closeup_collar": dict(direction=(-.35, -1, .35), box=((-.26, -.14, -.56), (.26, 0, .0)), lens=70),
    "03_closeup_belt": dict(direction=(-.5, -1, .1), box=((-.18, -.16, -.99), (.18, -.05, -.49)), lens=70),
}, hero=(-.55, -1, .12), lift=1.2)
