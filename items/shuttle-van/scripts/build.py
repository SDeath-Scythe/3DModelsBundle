"""Airport shuttle: a white high roof minibus for fourteen guests. The front faces -Y, the sliding door is on its right side (-X)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
from lettering import letters
a = args()
root = start("shuttle-van")
paint = mat("paint_white", "#f1f1ee", .28, coat=.8)
trim = mat("trim_grey", "#b9b6af", .7)
black = mat("plastic_black", "#1b1c1e", .5)
rubber = mat("rubber_black", "#1f2022", .75)
glass = mat("glass_tinted", "#20282a", .04, alpha=.62, double=True, coat=.6)
shield = mat("glass_clear", "#5d6b6c", .04, alpha=.30, double=True, coat=.6)
steel = mat("metal_silver", "#c3c5c6", .28, metal=1)
lamp = mat("light_clear", "#e6edf0", .08, metal=.35, coat=.8)
red = mat("light_red", "#a5121a", .15, coat=.8)
amber = mat("light_amber", "#e07a12", .2, coat=.8)
stripe = mat("paint_accent", "#4f7a2a", .35, coat=.6)
ink = mat("print_dark", "#2c2f31", .5)
seat_m = mat("fabric_seat", "#46525c", .9)
floor_m = mat("rubber_floor", "#3a3b3c", .85)
plate_m = mat("plate_white", "#f2f1ea", .4)

# ---- the body is a stack of level outlines: height, front, back, half width, front corner, back corner
T = [(.30, -2.57, 2.57, .885, .30, .12), (.36, -2.64, 2.64, .930, .33, .14), (.62, -2.66, 2.66, .945, .35, .15), (.80, -2.63, 2.65, .945, .36, .15),
     (.97, -2.56, 2.64, .945, .37, .15), (1.06, -2.45, 2.64, .942, .37, .15), (1.13, -2.34, 2.63, .936, .37, .15), (1.50, -2.08, 2.61, .893, .36, .15),
     (1.90, -1.79, 2.58, .843, .35, .16), (2.05, -1.67, 2.55, .815, .35, .18), (2.15, -1.52, 2.49, .765, .35, .22), (2.22, -1.30, 2.37, .665, .33, .26), (2.255, -1.02, 2.14, .47, .30, .30)]
def at(z):                                                   # smooth table look up that never overshoots
    z = max(T[0][0], min(T[-1][0], z)); i = next(i for i in range(len(T) - 1) if z <= T[i + 1][0]); h = T[i + 1][0] - T[i][0]; t = (z - T[i][0]) / h; out = []
    for c in range(1, 6):
        d = [(T[j + 1][c] - T[j][c]) / (T[j + 1][0] - T[j][0]) for j in range(len(T) - 1)]
        m = lambda j: d[0] if j == 0 else d[-1] if j == len(T) - 1 else 0 if d[j - 1] * d[j] <= 0 else 2 * d[j - 1] * d[j] / (d[j - 1] + d[j])
        out.append((2 * t ** 3 - 3 * t * t + 1) * T[i][c] + (t ** 3 - 2 * t * t + t) * h * m(i) + (3 * t * t - 2 * t ** 3) * T[i + 1][c] + (t ** 3 - t * t) * h * m(i + 1))
    return out
def ring(z, o=0, zz=None):                                   # o moves the outline out (plus) or in (minus)
    f, b, w, rf, rb = at(z); f -= o; b += o; w += o; rf = max(.06, rf + o); rb = max(.05, rb + o); P = []
    def seg(p, q, n): P.extend([p[0] + (q[0] - p[0]) * i / n, p[1] + (q[1] - p[1]) * i / n] for i in range(n))
    def arc(cx, cy, r, t0, n): P.extend([cx + r * math.cos(t0 + math.pi / 2 * i / n), cy + r * math.sin(t0 + math.pi / 2 * i / n)] for i in range(n))
    seg((-(w - rf), f), (w - rf, f), 12); arc(w - rf, f + rf, rf, -math.pi / 2, 9); seg((w, f + rf), (w, b - rb), 34); arc(w - rb, b - rb, rb, 0, 8)
    seg((w - rb, b), (-(w - rb), b), 12); arc(-(w - rb), b - rb, rb, math.pi / 2, 8); seg((-w, b - rb), (-w, f + rf), 34); arc(-(w - rf), f + rf, rf, math.pi, 9)
    for p in P:                                              # the nose and the windscreen are bowed
        p[1] += .055 * (p[0] / w) ** 2 * max(0, min(1, (f + 1.0 - p[1]) / .8)); p[1] -= .020 * (p[0] / w) ** 2 * max(0, min(1, (p[1] - b + .5) / .4))
    return [Vector((x, y, z if zz is None else zz)) for x, y in P]
ZS = [.30, .315, .335, .36, .40, .46, .54, .62, .70, .78, .86, .92, .97, 1.01, 1.05, 1.09, 1.13, 1.18, 1.26, 1.36, 1.48, 1.60, 1.72, 1.82, 1.90, 1.97, 2.03, 2.08, 2.12, 2.155, 2.185, 2.21, 2.23, 2.245, 2.255]
def skin(rings, mi, flip, bm):
    R = [[bm.verts.new(p) for p in r] for r in rings]; n = len(R[0]); fs = []
    for r, q in zip(R, R[1:]):
        for i in range(n): fs.append(bm.faces.new([r[i], r[(i + 1) % n], q[(i + 1) % n], q[i]]))
    for r, up in ((R[0], False), (R[-1], True)):
        last = r; c = sum((v.co for v in r), Vector()) / n
        for t, h in ((.8, .4), (.5, .8), (.2, 1)):
            now = [bm.verts.new(c + (v.co - c) * t + Vector((0, 0, .008 * h if up else 0))) for v in r]
            for i in range(n): fs.append(bm.faces.new([last[i], last[(i + 1) % n], now[(i + 1) % n], now[i]] if up else [now[i], now[(i + 1) % n], last[(i + 1) % n], last[i]]))
            last = now
        fs.append(bm.faces.new(last if up else last[::-1]))
    for f in fs:
        f.material_index = mi
        if flip: f.normal_flip()
def raw(bm, mats=2):
    me = bpy.data.meshes.new("tmp"); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new("tmp", me); bpy.context.scene.collection.objects.link(o)
    for m in (paint, trim)[:mats]: me.materials.append(m)
    return o
def band(o1, o2):                                            # a thin skin that follows the body, from o2 to o1
    bm = bmesh.new(); skin([ring(z, o1) for z in ZS], 0, False, bm); skin([ring(z, o2, max(z, .302) if z < 2.2 else z + o2) for z in ZS], 1, True, bm); return raw(bm)
def shell():
    bm = bmesh.new(); skin([ring(z) for z in ZS], 0, False, bm)
    skin([ring(min(2.255, z + .040 * max(0, (z - 1.9) / .315)), -.045, z) for z in [.42, .50, .62, .80, .97, 1.05, 1.13, 1.26, 1.48, 1.72, 1.90, 2.0, 2.08, 2.14, 2.18, 2.205, 2.215]], 1, True, bm); return raw(bm)
def fillet(poly, r, n=5):
    out = []; k = len(poly)
    for i, p in enumerate(poly):
        p = Vector(p); u = (Vector(poly[i - 1]) - p); v = (Vector(poly[(i + 1) % k]) - p); h = u.angle(v) / 2; d = min(r / math.tan(h), .45 * u.length, .45 * v.length); a_, b_ = p + u.normalized() * d, p + v.normalized() * d
        out += [(a_ * (1 - t) ** 2 + p * 2 * t * (1 - t) + b_ * t * t) for t in (j / n for j in range(n + 1))]
    return [tuple(p) for p in out]
def grow(poly, d):                                           # same number of points, every edge moved out by d
    k = len(poly); A = sum(poly[i - 1][0] * poly[i][1] - poly[i][0] * poly[i - 1][1] for i in range(k)); s = 1 if A > 0 else -1; out = []
    for i in range(k):
        p, u, v = Vector(poly[i]), Vector(poly[i]) - Vector(poly[i - 1]), Vector(poly[(i + 1) % k]) - Vector(poly[i]); nu, nv = Vector((u.y, -u.x)).normalized() * s, Vector((v.y, -v.x)).normalized() * s
        m = (nu + nv).normalized(); out.append(tuple(p + m * d / max(.3, m.dot(nu))))
    return out
def cutter(bm, poly, plane, d0, d1, hole=None):              # plane "x": (y, z) pushed along x. plane "y": (x, z) pushed along y
    P = (lambda p, d: (d, p[0], p[1])) if plane == "x" else (lambda p, d: (p[0], d, p[1]))
    O = [[bm.verts.new(P(p, d)) for p in poly] for d in (d0, d1)]; n = len(poly); fs = []
    def tubeq(a_, b_): fs.extend(bm.faces.new([a_[i], a_[(i + 1) % n], b_[(i + 1) % n], b_[i]]) for i in range(n))
    tubeq(*O)
    if hole:
        I = [[bm.verts.new(P(p, d)) for p in hole] for d in (d0, d1)]; tubeq(I[1], I[0]); tubeq(I[0], O[0]); tubeq(O[1], I[1])
    else: fs += [bm.faces.new(O[0][::-1]), bm.faces.new(O[1])]
    bmesh.ops.recalc_face_normals(bm, faces=fs)
def drum(bm, y, z, r, x0, x1, n=56):
    cutter(bm, [(y + r * math.cos(t), z + r * math.sin(t)) for t in (2 * math.pi * i / n for i in range(n))], "x", x0, x1)
def cut(o, op, fill):                                        # fill(bm) adds the cutting shapes
    bm = bmesh.new(); fill(bm); c = raw(bm); m = o.modifiers.new("b", "BOOLEAN"); m.operation = op; m.solver = "EXACT"; m.object = c; apply_mods(o); bpy.data.objects.remove(c); return o
def part(name, o, m, parent=None, loc=None, smooth=32):      # turn a cut shape into a named part
    bm = bmesh.new(); bm.from_mesh(o.data); bpy.data.objects.remove(o); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.dissolve_degenerate(bm, dist=1e-5, edges=bm.edges)
    if loc: bmesh.ops.translate(bm, verts=bm.verts, vec=-Vector(loc))
    return from_bm(name, bm, root, m, parent=parent, smooth=smooth)
def pieces(names, o, m, **k):                                # the same, but every loose piece gets the name that fits its middle
    bm = bmesh.new(); bm.from_mesh(o.data); bpy.data.objects.remove(o); left = set(bm.faces); out = {}
    while left:
        st = [left.pop()]; isl = list(st)
        while st:
            for e in st.pop().edges:
                for f in e.link_faces:
                    if f in left: left.remove(f); st.append(f); isl.append(f)
        c = sum((f.calc_center_median() for f in isl), Vector()) / len(isl); out.setdefault(names(c), []).append(isl)
    for n, isls in out.items():
        b2 = bmesh.new(); V = {}
        for isl in isls:
            for f in isl: b2.faces.new([V.setdefault(v, None) or V.__setitem__(v, b2.verts.new(v.co)) or V[v] for v in f.verts])
        bmesh.ops.remove_doubles(b2, verts=b2.verts, dist=1e-5); bmesh.ops.dissolve_degenerate(b2, dist=1e-5, edges=b2.edges); from_bm(n, b2, root, m, smooth=32, **k)

# ---- the openings, all drawn flat and pushed through the skin
Z0, Z1 = 1.18, 1.86; FA, RA, WZ, WR = -1.70, 1.42, .345, .345
CAB = fillet([(-1.88, Z0), (-1.03, Z0), (-1.03, Z1), (-1.45, Z1)], .06)
def rect(y0, y1, z0, z1, r): return fillet([(y0, z0), (y1, z0), (y1, z1), (y0, z1)], r)
WD, W2, W3 = rect(-.83, .07, Z0, Z1, .07), rect(.28, 1.24, Z0, Z1, .07), rect(1.36, 2.28, Z0, Z1, .07)
WS = fillet([(-.80, 1.155), (.80, 1.155), (.70, 1.915), (-.70, 1.915)], .07); WB = fillet([(-.70, 1.20), (.70, 1.20), (.64, 1.88), (-.64, 1.88)], .08)
DOOR = rect(-.93, .17, .45, 1.955, .05)
arch = [(FA + .455 * math.cos(t), WZ + .455 * math.sin(t)) for t in (math.radians(d) for d in range(12, 170, 3))]
CD = [(-.955, .45), (-.955, 1.935), (-1.47, 1.935)] + [((1 - t) ** 2 * -1.92 + 2 * t * (1 - t) * -2.015 + t * t * -2.02, (1 - t) ** 2 * 1.243 + 2 * t * (1 - t) * 1.097 + t * t * .98) for t in (i / 8 for i in range(9))] + [p for p in arch[::-1] if p[1] > .60 and p[0] > -2.05] + [(FA + .455 * .985, .45)]
TG = fillet([(-.83, .64), (.83, .64), (.80, 1.4), (.735, 2.02), (-.735, 2.02), (-.80, 1.4)], .05)
GAP = .012
def openings(bm, d, frame=0, door=False):
    def one(p, pl, d0, d1): cutter(bm, grow(p, d + frame) if d + frame else p, pl, d0, d1, hole=grow(p, d) if frame else None)
    if door: return one(WD, "x", -1.2, -.6)
    for p in (CAB, W2, W3): one(p, "x", -1.2, -.6); one(p, "x", .6, 1.2)
    one(WD, "x", .6, 1.2); one(WS, "y", -2.8, -1.3); one(WB, "y", 2.3, 2.9)
S = shell(); D = shell()
def big(bm):
    openings(bm, GAP); cutter(bm, grow(DOOR, .004), "x", -1.2, -.6)
    for y in (FA, RA): drum(bm, y, WZ, .405, .60, 1.2); drum(bm, y, WZ, .405, -1.2, -.60)
cut(S, "DIFFERENCE", big)
# shut lines: narrow grooves where the doors, the bonnet and the tailgate end
def seams(bm):
    for x0, x1 in ((-1.2, -.6), (.6, 1.2)): cutter(bm, grow(CD, .003), "x", x0, x1, hole=grow(CD, -.003))
    cutter(bm, grow(TG, .003), "y", 2.2, 2.9, hole=grow(TG, -.003)); cutter(bm, [(-.93, .668), (.93, .668), (.93, .674), (-.93, .674)], "y", -2.9, -2.33)
    f = rect(1.90, 2.08, .82, 1.00, .02); cutter(bm, grow(f, .0025), "x", .6, 1.2, hole=grow(f, -.0025))
G = cut(band(.010, -.006), "INTERSECT", seams)
m = S.modifiers.new("b", "BOOLEAN"); m.operation = "DIFFERENCE"; m.solver = "EXACT"; m.object = G; apply_mods(S); bpy.data.objects.remove(G)
part("body", S, (paint, trim))
P = empty("sliding_door", root, (-.945, -.38, .45))
cut(D, "INTERSECT", lambda bm: cutter(bm, DOOR, "x", -1.2, -.6)); cut(D, "DIFFERENCE", lambda bm: openings(bm, GAP, door=True))
L = (-.945, -.38, .45); part("sliding_door_panel", D, (paint, trim), P, L)
part("sliding_door_glass", cut(band(-.006, -.011), "INTERSECT", lambda bm: openings(bm, .001, door=True)), glass, P, L)
part("sliding_door_seal", cut(band(.0025, -.018), "INTERSECT", lambda bm: openings(bm, 0, GAP - .0004, door=True)), rubber, P, L)
def win(c): return "windscreen" if c.y < -1.9 and abs(c.x) < .5 else "window_back" if c.y > 2.4 else f"window_{'left' if c.x > 0 else 'right'}_{'cab' if c.y < -1.1 else 1 if c.y < .1 else 2 if c.y < 1.3 else 3}"
G = cut(band(-.006, -.011), "INTERSECT", lambda bm: openings(bm, .001)); pieces(win, G, glass)
bpy.data.objects["windscreen"].data.materials[0] = shield
pieces(lambda c: "seal_" + win(c).replace("window_", ""), cut(band(.0025, -.018), "INTERSECT", lambda bm: openings(bm, 0, GAP - .0004)), rubber)
# lamps, grille and stripe follow the skin too
def face(n, m, poly, y0, y1, o1=.004, o2=-.012):
    def f(bm):
        for p in (poly if isinstance(poly[0][0], (tuple, list)) else [poly]): cutter(bm, p, "y", y0, y1)
    part(n, cut(band(o1, o2), "INTERSECT", f), m)
def mir(p): return [(-x, z) for x, z in p]
def disc(x, z, r, r0=0, n=40): return [(x + r * math.cos(2 * math.pi * i / n), z + r * math.sin(2 * math.pi * i / n)) for i in range(n)]
for sx, s in ((1, "left"), (-1, "right")):
    q = (lambda p: p) if sx > 0 else mir
    face(f"headlamp_{s}", lamp, q(fillet([(.52, .775), (1.0, .800), (1.0, .985), (.66, .935)], .02)), -2.9, -2.13, .004, -.012)
    face(f"headlamp_ring_{s}", black, [disc(sx * .745, .865, .054), disc(sx * .850, .873, .046)], -2.9, -2.13, .0055, -.013)
    face(f"headlamp_reflector_{s}", steel, [disc(sx * .745, .865, .045), disc(sx * .850, .873, .038)], -2.9, -2.13, .0070, -.014)
    face(f"headlamp_bulb_{s}", lamp, [disc(sx * .745, .865, .019), disc(sx * .850, .873, .016)], -2.9, -2.13, .0085, -.015)
    face(f"headlamp_frame_{s}", black, q(fillet([(.50, .755), (1.0, .782), (1.0, 1.003), (.645, .955)], .025)), -2.9, -2.11, .0025, -.010)
    face(f"indicator_{s}", amber, q(fillet([(.905, .800), (1.0, .803), (1.0, .970), (.905, .955)], .012)), -2.9, -2.135, .0055, -.014)
    face(f"rear_lamp_{s}", red, q(fillet([(.845, .98), (1.0, .98), (1.0, 1.60), (.845, 1.60)], .015)), 2.44, 2.9)
    face(f"rear_indicator_{s}", amber, q(fillet([(.86, 1.02), (.99, 1.02), (.99, 1.14), (.86, 1.14)], .012)), 2.46, 2.9, .0055, -.014)
    face(f"rear_reverse_{s}", lamp, q(fillet([(.86, 1.16), (.99, 1.16), (.99, 1.27), (.86, 1.27)], .012)), 2.46, 2.9, .0055, -.014)
face("grille", black, fillet([(-.47, .775), (.47, .775), (.58, .915), (-.58, .915)], .02), -2.9, -2.3)
face("grille_bars", steel, [fillet([(-w_, z), (w_, z), (w_ + .008, z + .012), (-w_ - .008, z + .012)], .004) for w_, z in ((.475, .805), (.502, .840), (.530, .875))], -2.9, -2.3, .008, -.014)
face("bumper_intake", black, fillet([(-.62, .40), (.62, .40), (.56, .565), (-.56, .565)], .03), -2.9, -2.3)
face("fog_lamp_frames", black, [fillet([(s * .675, .405), (s * .825, .405), (s * .825, .555), (s * .675, .555)], .045) for s in (-1, 1)], -2.9, -2.2, .0025, -.010)
face("fog_lamps", lamp, [fillet([(s * .70, .43), (s * .80, .43), (s * .80, .53), (s * .70, .53)], .035) for s in (-1, 1)], -2.9, -2.2)
face("fog_lamp_rings", black, [disc(s * .75, .48, .043) for s in (-1, 1)], -2.9, -2.2, .0055, -.013)
face("fog_lamp_reflectors", steel, [disc(s * .75, .48, .035) for s in (-1, 1)], -2.9, -2.2, .0070, -.014)
face("bumper_step", black, fillet([(-.80, .505), (.80, .505), (.80, .600), (-.80, .600)], .02), 2.3, 2.9, .012)
for s, x0, x1 in (("left", .8, 1.2), ("right", -1.2, -.8)):
    G = band(.0014, -.002)
    cut(G, "INTERSECT", lambda bm: cutter(bm, [(-2.08, .700), (2.40, .700), (2.40, .745), (-2.05, .745)], "x", x0, x1))
    if s == "right":                                         # the part on the sliding door goes with the door
        me = G.copy(); me.data = G.data.copy(); bpy.context.scene.collection.objects.link(me)
        part("sliding_door_stripe", cut(me, "INTERSECT", lambda bm: cutter(bm, DOOR, "x", -1.2, -.6)), stripe, P, L); cut(G, "DIFFERENCE", lambda bm: cutter(bm, grow(DOOR, .004), "x", -1.2, -.6))
    cut(G, "DIFFERENCE", lambda bm: [drum(bm, y, WZ, .4075, x0, x1) for y in (FA, RA)]); part(f"stripe_{s}", G, stripe)
for s, x, y, t in (("left", .9452, .10, 90), ("right", -.9452, 1.87, -90)):
    E = empty(f"name_{s}", root, (x, y, .855)); E.rotation_euler.z = math.radians(t)
    letters(f"name_{s}_text", "AIRPORT SHUTTLE", .140, root, ink, (0, 0, 0), parent=E)
box("slide_rail", (.006, 1.06, .022), (-.9445, .755, 1.045), root, black, bevel=.002)
# ---- wheels
for n, x, y in (("front_left", 1, FA), ("front_right", -1, FA), ("rear_left", 1, RA), ("rear_right", -1, RA)):
    # a dark liner closes the wheel arch from the cabin
    bm = bmesh.new(); prof = [(0, .600), (.414, .600), (.414, .915), (.4055, .915), (.4055, .608), (0, .608)]; bm_lathe(bm, prof, 56); bmesh.ops.rotate(bm, verts=bm.verts, matrix=Matrix.Rotation(math.radians(90 * x), 3, "Y")); bmesh.ops.translate(bm, verts=bm.verts, vec=(0, y, WZ))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); o = raw(bm); cut(o, "INTERSECT", lambda b: cutter(b, [(-3, .362), (3, .362), (3, 1), (-3, 1)], "x", -1.2, 1.2)); part(f"arch_liner_{n}", o, black)
    W_ = empty(f"wheel_{n}", root, (x * .825, y, WZ)); W_.rotation_euler.y = math.radians(90 * x)
    lathe(f"tyre_{n}", [(.205, -.080), (.215, -.092), (.290, -.100), (.330, -.092), (.343, -.074), (.345, -.040), (.3395, -.037), (.3395, -.031), (.345, -.028), (.345, -.004), (.3395, -.001), (.3395, .005), (.345, .008), (.345, .032), (.3395, .035), (.3395, .041), (.345, .044), (.343, .074), (.330, .092), (.290, .100), (.215, .092), (.205, .080)], root, rubber, 72, parent=W_, smooth=30)
    lathe(f"rim_{n}", [(0, .000), (.060, .000), (.185, -.020), (.196, .050), (.204, .080), (.216, .088), (.217, .0935), (.206, .0945), (.198, .086), (.1985, -.070), (.2055, -.080), (0, -.080)][:9] + [(.2065, .080), (.2065, -.078), (0, -.078)], root, steel, 72, parent=W_, smooth=40)
    bm = bmesh.new()
    for i in range(6):
        t = math.pi / 3 * i; c, s = math.cos(t), math.sin(t); w0, w1 = .030, .022; pts = [(.030, w0, .052, .030), (.110, w1, .060, .022), (.170, w1 * 1.1, .066, .016), (.200, w1 * 1.7, .072, .010)]
        R = [[Vector(((r * c - u * s), (r * s + u * c), v)) for u, v in ((-w, z - h), (w, z - h), (w, z - .004), (w - .004, z), (-w + .004, z), (-w, z - .004))] for r, w, z, h in pts]; V = [[bm.verts.new(p) for p in r] for r in R]
        for r, q in zip(V, V[1:]):
            for j in range(6): bm.faces.new((r[j], r[(j + 1) % 6], q[(j + 1) % 6], q[j]))
        bm.faces.new(V[0][::-1]); bm.faces.new(V[-1])
    from_bm(f"spokes_{n}", bm, root, steel, parent=W_)
    lathe(f"hub_{n}", [(0, .004), (.052, .004), (.052, .060), (.044, .068), (0, .070)], root, steel, 40, parent=W_, smooth=40)
    bm = bmesh.new()
    for i in range(6): bm_cyl(bm, .0075, .0605, .0720, 6, c=(.036 * math.cos(math.pi / 3 * i + .5), .036 * math.sin(math.pi / 3 * i + .5), 0))
    from_bm(f"nuts_{n}", bm, root, black, parent=W_)
for n, y in (("front", FA), ("rear", RA)): cyl(f"axle_{n}", .035, 1.50, (-.75, y, WZ), root, black, 16, axis="x")
# ---- mirrors, handles, wipers, plates, roof unit
def nose(x, z):                                              # y of the skin at this height, in front
    r = ring(z); return min(p.y + (q.y - p.y) * (x - p.x) / (q.x - p.x) for p, q in zip(r, r[1:] + r[:1]) if (p.x - x) * (q.x - x) <= 0 and p.x != q.x)
for x, s in ((1, "left"), (-1, "right")):
    M_ = empty(f"mirror_{s}", root, (x * .925, -1.78, 1.20))
    tube(f"mirror_{s}_arm", smooth_path([Vector((-x * .010, 0, -.065)), Vector((x * .045, -.008, -.040)), Vector((x * .105, -.012, .050))], 5), .013, root, black, 12, parent=M_)
    box(f"mirror_{s}_foot", (.030, .090, .050), (x * .008, 0, -.068), root, black, bevel=.008, seg=3, parent=M_)
    loft(f"mirror_{s}_housing", [[Vector((x * .165 + u, y, .120 + v)) for u, v in rounded_rect(w, h, r, 6)] for y, w, h, r in ((-.070, .070, .150, .030), (-.062, .125, .235, .045), (-.030, .160, .275, .050), (.015, .168, .285, .050), (.022, .162, .279, .047))], root, black, parent=M_, smooth=50)
    box(f"mirror_{s}_glass", (.138, .003, .250), (x * .165, .0225, .120), root, steel, bevel=.0012, parent=M_)
    box(f"handle_{s}", (.026, .170, .034), (x * .952, -1.12, 1.045), root, black, bevel=.010, seg=3)
box("sliding_door_handle", (.026, .170, .034), (-.007, -.44, .595), root, black, bevel=.010, seg=3, parent=P)
for i, x in enumerate((-.62, .10)):
    pts = [Vector((x + .50 * t * 1.1, nose(min(.75, x + .55 * t), 1.150 + .100 * t) - .014, 1.150 + .100 * t)) for t in (j / 8 for j in range(9))]
    tube(f"wiper_{i+1}", pts, .0060, root, black, 8); loft(f"wiper_{i+1}_blade", [[p + Vector((0, dy, dz)) for dy, dz in ((-.004, 0), (.004, 0), (.004, .012), (-.004, .012))] for p in (q + Vector((0, .004, -.004)) for q in pts[2:])], root, rubber, smooth=30); cyl(f"wiper_{i+1}_pivot", .016, .022, (x, nose(x, 1.138) + .004, 1.128), root, black, 16, bev=.003)
box("plate_front", (.340, .006, .110), (0, nose(0, .48) - .008, .485), root, plate_m, bevel=.002); letters("plate_front_text", "SHUTTLE", .052, root, ink, (0, nose(0, .48) - .0112, .485))
yb = at(.80)[1]; box("plate_back_holder", (.370, .006, .135), (0, yb + .002, .800), root, black, bevel=.002); box("plate_back", (.340, .006, .110), (0, yb + .0065, .800), root, plate_m, bevel=.002)
E = empty("plate_back_side", root, (0, yb + .0100, .800)); E.rotation_euler.z = math.pi; letters("plate_back_text", "SHUTTLE", .052, root, ink, (0, 0, 0), parent=E)
box("tailgate_handle", (.42, .024, .040), (0, yb + .004, .905), root, black, bevel=.010, seg=3)
def rr(w, d, r, z): return [Vector((x, y, z)) for x, y in rounded_rect(w, d, r, 6)]
loft("roof_unit", [rr(.90, 1.10, .10, 2.235), rr(.90, 1.10, .10, 2.290), rr(.86, 1.05, .10, 2.345), rr(.76, .94, .09, 2.372), rr(.60, .78, .08, 2.380)], root, paint, loc=(0, .62, 0), smooth=40)
bm = bmesh.new()
for i in range(9): bm_box(bm, (.46, .012, .006), (0, .40 + i * .050, 2.3815), bevel=.002, seg=1)
from_bm("roof_unit_vents", bm, root, black)
tube("aerial", [Vector((.30, -1.05, 2.235)), Vector((.32, -.80, 2.52))], .0035, root, black, 8)
# ---- inside
FL = .4215
bm = bmesh.new(); bm_box(bm, (1.18, 4.40, .018), (0, .25, FL + .009))
for s in (-1, 1):
    for y0, y1 in ((-1.27, .99), (1.85, 2.45)): bm_box(bm, (.28, y1 - y0, .018), (s * .73, (y0 + y1) / 2, FL + .0088))
from_bm("floor", bm, root, floor_m)
def seat(n, x, y, w=.43):
    E = empty(f"seat_{n}", root, (x, y, FL + .0185))
    box(f"seat_{n}_base", (w * .62, .30, .270), (0, .02, .135), root, black, bevel=.010, parent=E)
    box(f"seat_{n}_cushion", (w, .46, .130), (0, 0, .335), root, seat_m, bevel=.035, seg=4, parent=E)
    b = empty(f"seat_{n}_lean", root, (0, .215, .380), E); b.rotation_euler.x = math.radians(-11)
    box(f"seat_{n}_back", (w, .105, .600), (0, .030, .300), root, seat_m, bevel=.035, seg=4, parent=b)
    box(f"seat_{n}_head", (w * .62, .080, .170), (0, .030, .710), root, seat_m, bevel=.030, seg=4, parent=b)
    bm = bmesh.new()
    for s in (-1, 1): bm_cyl(bm, .006, .56, .67, 12, c=(s * .06, .030, 0))
    from_bm(f"seat_{n}_posts", bm, root, steel, parent=b)
seat("driver", .37, -1.36, .45); seat("front_guest", -.37, -1.36, .45); k = 0
for y, xs in ((-.20, (.57, .12, -.33)), (.57, (.57, .12, -.33)), (1.33, (.36, -.09)), (2.09, (.66, .22, -.22, -.66))):
    for x in xs: k += 1; seat(f"{k:02d}", x, y)
loft("dashboard", [[Vector((x, y, z)) for x, z in rounded_rect(w, h, r, 4, (0, c))] for y, w, h, r, c in ((-2.225, 1.02, .30, .04, .92), (-2.10, 1.42, .42, .05, .885), (-1.98, 1.60, .46, .06, .865), (-1.91, 1.62, .40, .06, .855), (-1.88, 1.54, .32, .06, .850))], root, black, smooth=45)
loft("instrument_panel", [[Vector((.37 + x, y, 1.085 + z)) for x, z in rounded_rect(w, h, .03, 5)] for y, w, h in ((-2.02, .36, .10), (-1.90, .38, .12), (-1.895, .37, .11))], root, black, smooth=45)
box("centre_screen", (.24, .020, .14), (-.02, -1.885, .985), root, trim, bevel=.006, seg=2); box("centre_screen_glass", (.21, .004, .115), (-.02, -1.8745, .985), root, glass, bevel=.001)
S_ = empty("steering_wheel", root, (.37, -1.735, 1.125)); S_.rotation_euler.x = math.radians(-52)
tube("steering_ring", [Vector((.195 * math.cos(t), .195 * math.sin(t), 0)) for t in (2 * math.pi * i / 48 for i in range(48))], .0150, root, black, 12, closed=True, parent=S_)
bm = bmesh.new(); bm_cyl(bm, .060, -.030, .010, 32, bev=.004)
for t in (0, 180, 270): bmesh.ops.transform(bm, matrix=Matrix.Rotation(math.radians(t), 4, "Z"), verts=(lambda n0: (bm_box(bm, (.155, .032, .014), (.115, 0, -.008), bevel=.004, seg=2), list(bm.verts)[n0:])[1])(len(bm.verts)))
from_bm("steering_hub", bm, root, black, parent=S_); cyl("steering_column", .024, .210, (0, 0, -.235), root, black, 20, parent=S_)
if os.environ.get("OPEN"): P.location += Vector((-.09, 1.05, 0))   # only to look at it with the door open
box("sliding_door_arm", (.050, .100, .030), (.018, .490, .595), root, black, bevel=.006, seg=2, parent=P)
finish(a, {
    "02_closeup_front": dict(direction=(.55, -1, .15), box=((-.95, -2.70, .30), (.98, -2.1, 1.25)), lens=60),
    "03_wheel": dict(direction=(.8, -.5, .12), box=((.7, -2.12, 0), (1.0, -1.28, .80)), lens=70),
}, hero=((-.85, -1, .32) if os.environ.get("OPEN") else (.85, -1, .32)))
