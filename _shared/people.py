"""People for the hotel: our own simple figures, made as smooth solids (round limbs melted together), then meshed.

Nobody real and no base body from anywhere: every shape is a sum of ellipsoids and round limbs written here. The face is painted by face().
Sizes are for a grown-up of about 1.75 m; a child gets another set of numbers. Faces look to -Y. Left and right are the viewer's.
"""
import tempfile
import numpy as np
from skimage.measure import marching_cubes
from hotelkit import *

V = lambda *a: np.array(a, float)


# ---- solids: each takes points (n, 3) and gives the distance to its surface, less than 0 inside
def smin(a, b, k): h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b + (a - b) * h - k * h * (1 - h)
def smax(a, b, k): return -smin(-a, -b, k)
def melt(k, *ds):
    r = ds[0]
    for d in ds[1:]: r = smin(r, d, k)
    return r


def limb(P, a, b, r1, r2, flat=None):
    """A round limb from a to b; flat = (direction, factor) squeezes it along that direction."""
    a, b = np.asarray(a, float), np.asarray(b, float); ab = b - a; t = np.clip((P - a) @ ab / max(ab @ ab, 1e-12), 0, 1)[:, None]; q = P - (a + t * ab)
    if flat is not None: n = np.asarray(flat[0], float); n = n / np.linalg.norm(n); q = q + (q @ n)[:, None] * n * (1 / flat[1] - 1)
    return np.linalg.norm(q, axis=1) - (r1 + (r2 - r1) * t[:, 0])


def egg(P, c, r, M=None):
    q = P - np.asarray(c, float)
    if M is not None: q = q @ M
    r = np.asarray(r, float); a = np.linalg.norm(q / r, axis=1); b = np.linalg.norm(q / r ** 2, axis=1); return a * (a - 1) / np.maximum(b, 1e-9)


def block(P, c, h, r, M=None):
    q = P - np.asarray(c, float)
    if M is not None: q = q @ M
    q = np.abs(q) - np.asarray(h, float) + r; return np.linalg.norm(np.maximum(q, 0), axis=1) + np.minimum(q.max(1), 0) - r


def plane(P, p, n): n = np.asarray(n, float); return (P - np.asarray(p, float)) @ (n / np.linalg.norm(n))


def rings(P, table, e=2.25):
    """A trunk: table rows are (z, middle y, half width, half depth)."""
    t = np.array(table, float); z = P[:, 2]; n = 60; zz = np.linspace(t[0, 0], t[-1, 0], n); row = [np.interp(zz, t[:, 0], t[:, i]) for i in (1, 2, 3)]
    for _ in range(3): row = [np.concatenate(([a[0]], (a[:-2] + 2 * a[1:-1] + a[2:]) / 4, [a[-1]])) for a in row]
    cy, rx, ry = (np.interp(z, zz, a) for a in row); x = np.abs(P[:, 0]) / rx; y = np.abs(P[:, 1] - cy) / ry; f = (x ** e + y ** e) ** (1 / e)
    g = np.hypot(x ** (e - 1) / rx, y ** (e - 1) / ry) * np.maximum(f, 1e-6) ** (1 - e); d = (f - 1) / np.maximum(g, 1e-6)
    return smax(np.minimum(d, .3), np.maximum(t[0, 0] - z, z - t[-1, 0]), .02)


def turn(yaw=0, pitch=0, roll=0):
    """Columns are the turned axes. pitch > 0 nods forward, yaw > 0 turns to the viewer's right."""
    y, p, r = (math.radians(v) for v in (yaw, pitch, roll)); return np.array(Matrix.Rotation(y, 3, "Z") @ Matrix.Rotation(p, 3, "X") @ Matrix.Rotation(r, 3, "Y"))


class At:
    """A frame: where a head, a trunk or a hand sits. to() brings points into it, out() back."""
    def __init__(s, o, M=None, size=1.0, short=1.0): s.o, s.M, s.k, s.short = np.asarray(o, float), np.eye(3) if M is None else M, size, short
    def to(s, P):
        q = (P - s.o) @ s.M / s.k
        if s.short != 1: q[..., 2] = np.where(q[..., 2] < .113, .113 - (.113 - q[..., 2]) * s.short, q[..., 2])      # a child's face: less of it under the eyes
        return q
    def out(s, p):
        p = np.array(p, float)
        if s.short != 1: p[..., 2] = np.where(p[..., 2] < .113, .113 - (.113 - p[..., 2]) / s.short, p[..., 2])
        return p @ s.M.T * s.k + s.o


def frame(x, z):
    """Axes from two directions: z is kept, x is made square to it."""
    z = np.asarray(z, float); z = z / np.linalg.norm(z); x = np.asarray(x, float); x = x - (x @ z) * z; x = x / np.linalg.norm(x); return np.stack([x, np.cross(z, x), z], 1)


def folds(P, axis, n, depth, seed=0, sharp=1.0):
    """Soft creases: waves along an axis, bent by a slow noise."""
    rs = np.random.RandomState(seed); w = sum(a * np.sin(P @ k + p) for a, k, p in zip((.9, .6, .4), rs.normal(0, 14, (3, 3)), rs.uniform(0, 6, 3)))
    s = np.sin((P @ np.asarray(axis, float)) * 2 * math.pi * n + w * 1.6); return depth * (np.abs(.5 + .5 * s) ** sharp - .5)


# ---- mesh
SCALE = [1.0]


def skin_of(name, f, lo, hi, step, root, m, tris=1500, uv=.25, smooth=80, paint=None, clean=True):
    """Mesh the solid f between lo and hi. paint = (frame, half width, half height, middle) lays a picture flat on the front."""
    lo, hi = np.asarray(lo, float), np.asarray(hi, float); n = np.ceil((hi - lo) / step).astype(int) + 1; ax = [lo[i] + step * np.arange(n[i]) for i in range(3)]; D = np.empty(n, np.float32)
    for i0 in range(0, n[0], 24):
        g = np.stack(np.meshgrid(ax[0][i0:i0 + 24], ax[1], ax[2], indexing="ij"), -1); D[i0:i0 + 24] = f(g.reshape(-1, 3)).reshape(g.shape[:3])
    D[[0, -1]] = np.maximum(D[[0, -1]], step * .1); D[:, [0, -1]] = np.maximum(D[:, [0, -1]], step * .1); D[:, :, [0, -1]] = np.maximum(D[:, :, [0, -1]], step * .1)
    D[np.abs(D) < step * .03] = step * .03                     # no grid point right on the surface: it would give slivers
    v, t, _, _ = marching_cubes(D, 0.0); v = v * step + lo
    if clean:                                                # only the big pieces
        p = np.arange(len(v))
        for _ in range(400):
            q = p.copy(); np.minimum.at(q, t[:, 0], p[t[:, 1]]); np.minimum.at(q, t[:, 1], p[t[:, 2]]); np.minimum.at(q, t[:, 2], p[t[:, 0]]); q = np.minimum(q, q[q])
            if (q == p).all(): break
            p = q
        c = np.bincount(p[t[:, 0]], minlength=len(v)); t = t[c[p[t[:, 0]]] > .04 * len(t)]
    me = bpy.data.meshes.new(name); me.from_pydata(v.tolist(), [], t[:, ::-1].tolist()); me.update(); ob = bpy.data.objects.new(name, me); link(ob, root)
    md = ob.modifiers.new("fewer", "DECIMATE"); md.ratio = min(1, tris / len(me.polygons)); apply_mods(ob); me = ob.data
    bm = bmesh.new(); bm.from_mesh(me); loose = [q for q in bm.verts if not q.link_faces]; bmesh.ops.delete(bm, geom=loose, context="VERTS")
    for _ in range(6):                                       # close up what slivers are left
        thin = [f for f in bm.faces if f.calc_area() < 6e-11]
        if not thin: break
        es = {min(f.edges, key=lambda e: e.calc_length()) for f in thin}; bmesh.ops.collapse(bm, edges=list(es)); bmesh.ops.dissolve_degenerate(bm, dist=1e-6, edges=bm.edges)
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 3])
    if bm.calc_volume(signed=True) < 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    if paint:
        A, hw, hh, mid = paint; lay = bm.loops.layers.uv.new("UVMap"); co = np.array([q.co for q in bm.verts]); L = A.to(co); bm.verts.index_update()
        for fc in bm.faces:
            for l in fc.loops: p = L[l.vert.index]; l[lay].uv = (.5 + p[0] / (2 * hw), .5 + (p[2] - mid) / (2 * hh))
    else: box_uv(bm, uv, "z")
    s = SCALE[0]
    for q in bm.verts: q.co *= s
    bm.to_mesh(me); bm.free(); me.materials.append(m); me.shade_smooth(); me.set_sharp_from_angle(angle=math.radians(smooth)); return ob


# ---- the head, in its own frame: 0 is the chin's height, the middle of the neck; the top is at .225
EYE = (.0315, -.0770, .1130)                                # middle of an eyeball, and its size below
EYE_R = .0125


def skull(P, look, fine=True):
    """The bare head. look: jaw (width of the jaw), nose (size), cheek, lips, smile, lid (how far the lids are open)."""
    g = look.get; ax = np.abs(P[:, 0]); Q = np.stack([ax, P[:, 1], P[:, 2]], 1); jw = g("jaw", 1.0)
    d = egg(P, (0, .012, .140), (.0745, .0930, .0860)); d = smin(d, egg(P, (0, -.030, .088), (.0610 * (.5 + .5 * jw), .0560, .0760)), .030)
    d = smin(d, limb(Q, (.028 * jw, -.046, .020), (.046 * jw, .004, .060), .0165, .0165), .030); d = smin(d, egg(P, (0, -.0660, .0140), (.0210 * jw, .0180, .0150)), .024)
    d = smin(d, egg(Q, (.0400, -.0560, .0800), (.0210, .0200 * g("cheek", 1), .0200)), .022)                                # cheeks
    d = smin(d, egg(Q, (.0270, -.0760, .1300), (.0260, .0085, .0080)), .020)                                              # brow
    if not fine: return d
    d = smax(d, -egg(Q, (.0330, -.1000, .1130), (.0190, .0165, .0105)), .014)                                             # the hollow of the eye
    n = g("nose", 1.0); d = smin(d, limb(P, (0, -.0830, .1230), (0, -.0990 - .006 * (n - 1), .0850), .0058, .0078 * n), .010)
    d = smin(d, egg(P, (0, -.1020 - .006 * (n - 1), .0820), (.0092 * n, .0088 * n, .0078 * n)), .006); d = smin(d, egg(Q, (.0100 * n, -.0930, .0795), (.0058 * n, .0080, .0056 * n)), .005)
    d = smax(d, -egg(Q, (.0062 * n, -.0975, .0735), (.0028, .0042, .0026)), .002)
    d = smin(d, egg(P, (0, -.0800, .0490), (.0280, .0150, .0190)), .014); f, s = g("lips", 1.0), g("smile", .5); bend = .0045 * s * (ax / .024) ** 2
    L = np.stack([P[:, 0], P[:, 1] + 9 * P[:, 0] ** 2 * .9, P[:, 2] - bend], 1)
    d = smin(d, egg(L, (0, -.0905, .0548), (.0225, .0062 + .0012 * f, .0048 * f)), .0035); d = smin(d, egg(L, (0, -.0900, .0455), (.0185, .0062 + .0016 * f, .0056 * f)), .0035)
    d = smax(d, -egg(L, (0, -.0990, .0506), (.0235, .0062, .0011)), .0016)
    d = smax(d, -egg(Q, (.0255 + .002 * s, -.0850, .0508 + .0042 * s), (.0035, .0060, .0030)), .004)                         # the corners of the mouth
    op = g("lid", 1.0); lid = np.linalg.norm(Q - V(*EYE), axis=1) - EYE_R - .0017; X = (Q[:, 0] - EYE[0]) / .0150; z = Q[:, 2] - EYE[2]
    slit = np.maximum(z - .0053 * op * (1 - X ** 2), -z - .0048 * op * (1 - X ** 2)); lid = smax(lid, -np.maximum(slit, Q[:, 1] - EYE[1]), .0008); d = smin(d, lid, .0030)
    d = smax(d, -np.maximum(slit, np.maximum(Q[:, 1] - EYE[1] - .002, np.linalg.norm(Q - V(*EYE), axis=1) - EYE_R - .006)), .0008)
    if not g("ears", True): return d
    e = egg(Q, (.0770, .0120, .1050), (.0080, .0190, .0310)); e = smax(e, -egg(Q, (.0880, .0070, .1080), (.0075, .0115, .0200)), .004); d = smin(d, e, .006); return d


def painted(name, px, rough=.55, sheen=0.0):
    """A material with a picture made here."""
    from PIL import Image
    if name in bpy.data.materials: return bpy.data.materials[name]
    f = os.path.join(tempfile.mkdtemp(), name + ".png"); Image.fromarray((np.clip(px, 0, 1) * 255).astype(np.uint8)).save(f); m = mat(name, "#ffffff", rough, sheen=sheen); nt = m.node_tree; n = nt.nodes.new("ShaderNodeTexImage")
    n.image = bpy.data.images.load(f); n.image.pack(); nt.links.new(n.outputs[0], nt.nodes["Principled BSDF"].inputs["Base Color"]); return m


HW, HH, HMID = .100, .140, .105                            # what the face's picture covers


def hx(c): c = c.lstrip("#"); return np.array([int(c[i:i + 2], 16) / 255 for i in (0, 2, 4)])


def face(look, name="face", n=640):
    """The face's picture, seen flat from the front: skin, warm cheeks, lips, brows, lashes and, for some, the shade of a beard."""
    g = look.get; w, h = round(n * HW / HH), n; x = (np.arange(w) + .5) / w * 2 * HW - HW; z = HMID + HH - (np.arange(h) + .5) / h * 2 * HH; X, Z = np.meshgrid(x, z); A = np.abs(X); s = lambda a, b, v: np.clip((v - a) / (b - a), 0, 1) ** 2 * (3 - 2 * np.clip((v - a) / (b - a), 0, 1))
    rs = np.random.RandomState(3); skin = hx(look["skin"]); C = np.ones((h, w, 3)) * skin; mot = sum(np.sin(X * a + Z * b + p) for a, b, p in zip(rs.normal(0, 160, 6), rs.normal(0, 160, 6), rs.uniform(0, 6, 6))) / 6; C *= 1 + .018 * mot[..., None]
    def tint(c, a): nonlocal C; C = C * (1 - a[..., None]) + np.asarray(c) * a[..., None]
    warm = skin * V(1.0, .74, .68); blob = lambda cx, cz, rx, rz: np.exp(-((A - cx) / rx) ** 2 - ((Z - cz) / rz) ** 2)
    tint(warm, .42 * g("blush", 1.0) * blob(.043, .080, .017, .014)); tint(warm, .34 * blob(0, .082, .010, .009)); tint(warm * .85, .35 * blob(.033, .1135, .019, .008)); tint(warm, .30 * blob(.078, .105, .012, .03))
    if g("beard_shade"): tint(hx(look["hair"]), g("beard_shade") * np.clip(s(.088, .060, Z + 0 * X) * 1.0 + s(.040, .056, A) * s(.125, .07, Z), 0, 1) * (1 - .75 * blob(0, .0355, .010, .005)))
    f, sm = g("lips", 1.0), g("smile", .5); bend = .0045 * sm * (A / .024) ** 2; zz = Z - bend; lip = hx(g("lip", "#b5655a")); mid = .0506
    up = np.where(zz >= mid, 1 - ((zz - mid) / (.0078 * f * np.clip(1 - (A / .0240) ** 2, 0, 1) ** .7 * (1 - .18 * np.exp(-(A / .0035) ** 2)) + 1e-6)), 0); lo = np.where(zz < mid, 1 - ((mid - zz) / (.0098 * f * np.clip(1 - (A / .0225) ** 2, 0, 1) ** .6 + 1e-6)), 0)
    tint(lip * .92, s(0, .22, up) * .88); tint(lip, s(0, .22, lo) * .85); tint(lip * .38, np.exp(-((zz - mid) / .00085) ** 2) * (A < .0238) * .85)
    u = (A - .0135) / .0345; bz = g("brow_z", .1335) + .0065 * np.sin(np.clip(u, 0, 1) * 2.25) - .0022 * u + g("brow_tilt", 0) * (u - .5); bt = g("brow", .0030) * (1 - .62 * np.clip(u, 0, 1) ** 1.6)
    hairs = .78 + .22 * np.sin(A * 2600 + Z * 1900); tint(hx(g("brow_color", look["hair"])), np.clip(1.25 - (np.abs(Z - bz) / bt) ** 2, 0, 1) * s(-.06, .07, u) * s(1.06, .86, u) * hairs * .92)
    E = (A - EYE[0]) / .0155; lash = EYE[2] + .0055 * g("lid", 1) * (1 - E ** 2) + .0006; tint(hx("#1d1512"), np.exp(-((Z - lash) / (.0011 * g("lash", 1))) ** 2) * (np.abs(E) < 1.08) * .92); low = EYE[2] - .0050 * g("lid", 1) * (1 - E ** 2) - .0004
    tint(hx("#4a2f26"), np.exp(-((Z - low) / .0008) ** 2) * (np.abs(E) < 1.0) * .45); tint(skin * .80, np.exp(-((Z - lash - .0042) / .0010) ** 2) * (np.abs(E) < .95) * .5)
    if g("lines"): tint(skin * .72, g("lines") * np.exp(-((A - .030 - .35 * (.080 - Z)) / .0016) ** 2) * s(.050, .060, Z) * s(.084, .076, Z))
    return painted(name, C, g("rough", .52))


def eyes(root, H, look, gaze=(0, 0)):
    """Two eyeballs with the iris painted on."""
    n = 128; y, x = np.mgrid[0:n, 0:n]; u, v = (x + .5) / n * 2 - 1, 1 - (y + .5) / n * 2; r = np.hypot(u, v); C = np.ones((n, n, 3)) * hx("#eee8e2"); ir = hx(look.get("eye", "#4b2f1e"))
    a = np.clip((.50 - r) / .05, 0, 1)[..., None]; ring = (.62 + .55 * np.clip(r / .5, 0, 1) * (.8 + .2 * np.sin(np.arctan2(v, u) * 23)))[..., None]; C = C * (1 - a) + ir * ring * a; a = np.clip((r - .42) / .04, 0, 1)[..., None] * (r < .5)[..., None]; C = C * (1 - .6 * a)
    a = np.clip((.21 - r) / .04, 0, 1)[..., None]; C = C * (1 - a) + .02 * a; a = np.clip((.085 - np.hypot(u + .15, v - .17)) / .03, 0, 1)[..., None]; C = C * (1 - a) + a; a = np.clip((v - .30) / .5, 0, 1)[..., None]; C *= 1 - .35 * a
    m = painted("eye", C, .08); M = turn(*gaze)
    for s, nm in ((-1, "left"), (1, "right")):
        bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=20, v_segments=12, radius=1); lay = bm.loops.layers.uv.new("UVMap"); c = H.out((s * EYE[0], EYE[1], EYE[2])); T = H.M @ M
        for f in bm.faces:
            for l in f.loops: p = l.vert.co; l[lay].uv = (.5 + p.x * .5, .5 + p.z * .5) if p.y < .3 else (.02, .5)
        for q in bm.verts: q.co = Vector((T @ (np.array(q.co) * EYE_R * H.k) + c) * SCALE[0])
        from_bm(f"eye_{nm}", bm, root, m, smooth=80, keep_uv=True)


def head(root, H, look, neck, tris=5200):
    """Head, neck and eyes. neck = (point at the collar, radius there, radius under the jaw)."""
    m = face(look); nk = H.to(np.asarray([neck[0]], float))[0]
    def f(P): p = H.to(P); return smin(skull(p, look), limb(p, nk, (0, .016, .050), neck[1], neck[2]), .026)
    pts = np.array([H.out(p) for p in ((-.1, -.12, -.01), (.1, .12, .24), (-.1, .12, -.01), (.1, -.12, .24), (-.1, -.12, .24), (.1, .12, -.01), (.1, -.12, -.01), (-.1, .12, .24))] + [np.asarray(neck[0]) - neck[1] - .01, np.asarray(neck[0]) + neck[1] + .01])
    skin_of("head", f, pts.min(0), pts.max(0), .0022, root, m, tris, paint=(H, HW, HH, HMID)); eyes(root, H, look, look.get("gaze", (0, 0)))


# ---- hands: the palm points along the frame's -Z (fingers down), the back of the hand looks to -Y, the thumb to +X (side 1) or -X
def hand_solid(P, side=1, curl=(.25, .3, .35, .4), thumb=(.5, .2), spread=.05, size=1.0):
    P = P / size; q = P.copy(); q[:, 0] *= side; d = block(q, (0, .0, -.046), (.0345, .0125, .044), .0124); d = smin(d, limb(q, (0, 0, .012), (0, 0, -.018), .0245, .0270, ((0, 1, 0), .74)), .016); d = smin(d, egg(q, (.020, .008, -.034), (.018, .014, .027)), .010)
    for i, (x, l, r) in enumerate(((.0270, (.040, .025, .020), .0084), (.0092, (.044, .028, .021), .0087), (-.0090, (.041, .026, .020), .0083), (-.0262, (.032, .020, .018), .0074))):
        a = 0.0; p = V(x, -.001, -.084 + .004 * abs(i - 1)); ax = spread * (1.5 - i) / 1.5
        for j, L in enumerate(l):
            a += curl[i] * (1.15, 1.35, .9)[j] * 1.1; b = p + L * V(math.sin(ax) * math.cos(a), math.sin(a), -math.cos(ax) * math.cos(a)); d = smin(d, limb(q, p, b, r * (1, .93, .86)[j], r * (.94, .87, .80)[j]), .004 if j else .007); p = b
    o, c = thumb; p = V(.026, .004, -.026); a1 = V(math.sin(.35 + o * .8), .25 + c * .6, -math.cos(.35 + o * .8))
    for j, (L, r) in enumerate(((.036, .0110), (.030, .0098), (.024, .0088))):
        dr = V(a1[0] * (1 - .28 * j * (1 + c)), a1[1] + .25 * c * j, a1[2]); dr /= np.linalg.norm(dr); b = p + L * dr; d = smin(d, limb(q, p, b, r, r * .9), .006); p = b
    return d * size


def hand(root, name, A, m, tris=1100, **k):
    s = k.get("size", 1.0); c = np.array([A.out(p) for p in np.array(np.meshgrid((-.09, .09), (-.07, .11), (-.20, .03))).reshape(3, -1).T * s]); return skin_of(name, lambda P: hand_solid(A.to(P), **k), c.min(0), c.max(0), .0026 * s, root, m, tris, uv=.3)


def hand_at(wrist, fingers, back, side):
    """A hand's frame: where the wrist is, the way the fingers point, the way the back of the hand looks."""
    z = -np.asarray(fingers, float); z /= np.linalg.norm(z); y = -np.asarray(back, float); y = y - (y @ z) * z; y /= np.linalg.norm(y); return At(wrist, np.stack([np.cross(y, z), y, z], 1))


# ---- bodies. Trunk tables start at the hip joints: (height, middle y, half width, half depth)
MAN = [(-.120, .004, .150, .100), (-.03, .006, .168, .116), (.06, .002, .160, .112), (.13, -.004, .152, .106), (.24, -.006, .166, .114), (.35, -.002, .186, .124), (.43, .006, .182, .110), (.485, .014, .140, .084), (.525, .018, .086, .066), (.555, .020, .060, .056)]
WOMAN = [(-.120, .006, .150, .100), (-.03, .010, .172, .120), (.05, .006, .158, .112), (.15, -.002, .128, .092), (.24, -.004, .138, .098), (.34, .000, .152, .104), (.43, .008, .150, .096), (.485, .016, .116, .076), (.525, .020, .074, .060), (.555, .022, .052, .050)]
CHILD = [(-.120, .004, .150, .110), (-.03, .004, .158, .122), (.10, -.006, .156, .124), (.24, -.006, .156, .118), (.36, .000, .156, .108), (.44, .008, .138, .092), (.49, .014, .098, .074), (.525, .018, .064, .058), (.555, .020, .050, .050)]


class Body:
    """Joints in metres for a body of 1.75 m. side -1 is the viewer's left."""
    def __init__(s, table, pelvis, lean=(0, 0, 0), elbow={}, wrist={}, knee={}, ankle={}, shoulder=None, hip=.088, bust=0, arm=1.0, leg=1.0):
        s.t, s.T, s.el, s.wr, s.kn, s.an, s.arm, s.leg, s.bust, s.hip = table, At(pelvis, turn(*lean)), elbow, wrist, knee, ankle, arm, leg, bust, hip
        sw = shoulder or (.172 if table is MAN else .145 if table is WOMAN else .132); s.sw = sw; s.sh = {k: s.T.out((k * sw, .012, .436)) for k in (-1, 1)}; s.hj = {k: s.T.out((k * hip, .004, -.01)) for k in (-1, 1)}

    def trunk(s, P, table=None):
        q = s.T.to(P); d = rings(q, table or s.t)
        ax = np.stack([np.abs(q[:, 0]), q[:, 1], q[:, 2]], 1); w = s.t[7][2]; d = smin(d, limb(ax, (.040, .018, .520 - .25 * w), (s.sw - .012, .012, .438), .050, .056), .035)
        if s.bust: d = smin(d, egg(np.stack([np.abs(q[:, 0]), q[:, 1], q[:, 2]], 1), (.066, -.078, .335), (.058, .046 * s.bust, .062)), .045)
        return d

    def sleeve(s, P, k, fat=0.0, cuff=0.0, full=1.0):
        """An arm with cloth on it; fat is the cloth's ease, cuff cuts it short of the wrist (share of the forearm)."""
        a, b, c = s.sh[k], np.asarray(s.el[k], float), np.asarray(s.wr[k], float); g = s.arm; d = smin(limb(P, a, b, .056 * g + fat, .043 * g + fat), limb(P, b, c, .043 * g + fat, .031 * g + fat * full), .02)
        if cuff is not None: n = c - b; d = smax(d, plane(P, c - n * cuff, n), .004)
        return d

    def legs(s, P, fat=.008, straight=.6, cut=0.0):
        r = None
        for k in (-1, 1):
            a, b, c = s.hj[k], np.asarray(s.kn[k], float), np.asarray(s.an[k], float); g = s.leg; d = smin(limb(P, a, b, .084 * g + fat, .055 * g + fat), limb(P, b, c, .055 * g + fat, .038 * g + fat + .016 * straight), .025); n = c - b; d = smax(d, plane(P, c + n / np.linalg.norm(n) * (.012 - cut), n), .004); r = d if r is None else smin(r, d, .012)
        return r

    def box(s, pad=.10, lo=None, hi=None, arms=True, legs=False):
        p = [s.T.out((x, y, z)) for x in (-.18, .18) for y in (-.13, .13) for z in (-.14, .56)]
        if arms: p += [s.sh[k] for k in s.sh] + [np.asarray(v, float) for v in (*s.el.values(), *s.wr.values())]
        if legs: p += [np.asarray(v, float) for v in (*s.kn.values(), *s.an.values())]
        p = np.array(p); a, b = p.min(0) - pad, p.max(0) + pad; a[2] = max(a[2], .0)
        return a if lo is None else np.asarray(lo, float), b if hi is None else np.asarray(hi, float)


def near(P, c, r): return np.exp(-((np.linalg.norm(P - np.asarray(c, float), axis=1) / r) ** 2))


def creases(B, P, seed=1, depth=.006, legs=False):
    """Cloth gathers at elbows, arm pits and waist, or at knees and ankles."""
    d = 0
    if legs:
        for k in (-1, 1): d = d + folds(P, (0, .2, 1), 16, depth, seed + k) * near(P, B.kn[k], .13) + folds(P, (.1, .1, 1), 20, depth * 1.1, seed + 5 + k) * near(P, B.an[k], .12) + folds(P, (k * .6, 0, 1), 13, depth, seed + 9 + k) * near(P, B.hj[k], .13)
    else:
        for k in (-1, 1):
            f = np.asarray(B.wr[k], float) - B.sh[k]; d = d + folds(P, f / np.linalg.norm(f), 17, depth, seed + k) * near(P, B.el[k], .11) + folds(P, (k * .7, .1, .7), 13, depth, seed + 3 + k) * near(P, B.sh[k] + (B.T.M @ V(-k * .03, 0, -.10)), .10)
        d = d + folds(P, (.15, .1, 1), 11, depth * .8, seed + 7) * near(P, B.T.out((0, -.05, .12)), .17)
    return d


def poly2(x, z, pts):
    """Signed distance to a flat polygon."""
    p = np.asarray(pts, float); d = np.full(len(x), 9.); ins = np.zeros(len(x), bool)
    for (x0, z0), (x1, z1) in zip(p, np.roll(p, -1, 0)):
        ex, ez = x1 - x0, z1 - z0; t = np.clip(((x - x0) * ex + (z - z0) * ez) / (ex * ex + ez * ez), 0, 1); d = np.minimum(d, np.hypot(x - x0 - t * ex, z - z0 - t * ez)); c = ((z0 > z) != (z1 > z)) & (x < (x1 - x0) * (z - z0) / (z1 - z0 + 1e-12) + x0); ins ^= c
    return np.where(ins, -d, d)


def patch(f, F, pts, a, b, mirror=False, back=False, round_=.003):
    """A piece of cloth lying on the solid f, from a to b above it, cut to a shape seen from the front of the frame F."""
    def g(P):
        q = F.to(P); x = np.abs(q[:, 0]) if mirror else q[:, 0]; d = f(P); return smax(smax(np.abs(d - (a + b) / 2) - (b - a) / 2, poly2(x, q[:, 2], pts), round_), -q[:, 1] if back else q[:, 1], .001)
    return g


def onto(f, F, x, z, back=False, lift=0.0):
    """The frame of a small thing pinned to the front of f at (x, z)."""
    y = np.linspace(-.35, .1, 900) * (-1 if back else 1); d = f(F.out(np.stack([np.full(900, x), y, np.full(900, z)], 1))); i = int(np.argmax(d < lift)); p = F.out((x, y[i], z)); e = .004; n = np.array([f((p + e * v)[None])[0] - f((p - e * v)[None])[0] for v in np.eye(3)]); n /= np.linalg.norm(n)
    Y = -n; Z = F.M @ V(0, 0, 1); Z = Z - (Z @ Y) * Y; Z /= np.linalg.norm(Z); return At(p, np.stack([np.cross(Y, Z), Y, Z], 1))


def pin(root, name, A, bm, m, **k):
    """Put a small bmesh, made round the frame's middle, in its place."""
    M = Matrix([[*A.M[i], A.o[i]] for i in range(3)] + [[0, 0, 0, 1]]); bm.transform(Matrix.Scale(SCALE[0], 4) @ M); return from_bm(name, bm, root, m, **k)


def buttons(root, name, f, F, xz, m, r=.0055):
    for i, (x, z) in enumerate(xz, 1): bm = bmesh.new(); bm_lathe(bm, [(0, -.0026), (r * .8, -.0026), (r, -.0016), (r, .0015), (0, .0015)], 14, axis="y"); pin(root, f"{name}_{i}", onto(f, F, x, z), bm, m)


# ---- hair and scarves, in the head's frame
def hairline(x, y, top=.190, side=.112, nape=.040, arch=8.5):
    """Lowest height of the hair at a point: an arch over the forehead, down in front of the ear, up over it and down to the nape."""
    t = np.clip((y + .062) / .040, 0, 1); front = top - arch * np.minimum(np.abs(x), .07) ** 2; sides = np.interp(y, [-.040, -.018, .004, .016, .030, .060], [side + .012, side, side + .006, side - .004, nape + .020, nape]); return front * (1 - t) + sides * t


def streaks(c, name, n=256):
    """Fine strands for hair."""
    rs = np.random.RandomState(5); a = rs.rand(n); b = np.repeat(rs.rand(n // 4), 4); k = .72 + .34 * a + .22 * b; k = np.tile(k, (n, 1)); k = k * (1 + .05 * np.sin(np.linspace(0, 2 * math.pi, n))[:, None]); return painted(name, np.clip(hx(c) * k[..., None] + .010, 0, 1), .62, .15)


def short_hair(look, top=.020, sides=.007, part=.35, line=.190, side=.112, sweep=1):
    def f(p):
        up = np.clip((p[:, 2] - .135) / .07, 0, 1); t = sides + (top - sides) * up ** 1.2; c = np.sin(p[:, 0] * 260 * sweep + p[:, 1] * 90 + 2.2 * np.sin(p[:, 1] * 55)) * .0016 * (.4 + up) + np.sin(p[:, 2] * 210 + p[:, 1] * 120) * .0007
        d = skull(p, look, False) - t + c - .006 * np.exp(-((p[:, 0] - .03 * part) / .05) ** 2) * up * (p[:, 1] < 0); return smax(d, hairline(p[:, 0], p[:, 1], line, side) - p[:, 2], .006)
    return f


def beard(look, t=.0065, moustache=True):
    def f(p):
        ax = np.abs(p[:, 0]); d = skull(p, look) - t + .0008 * np.sin(p[:, 0] * 900) * np.sin(p[:, 2] * 700); top = np.interp(p[:, 1], [-.10, -.085, -.06, -.03, 0], [.050, .055, .062, .082, .112]); cut = np.maximum(p[:, 2] - top, p[:, 1] - .004)
        if moustache: cut = np.minimum(cut, np.maximum(np.abs(p[:, 2] - (.0655 - .22 * ax)) - .0062, ax - .030))
        m = egg(p, (0, -.094, .0500), (.0260, .030, .0100)); return smax(smax(d, cut, .004), -m, .003)
    return f


def scarf(look, B, H, seed=2, open_=(.0560, .0830), low=.10):
    """A head scarf: close round the face, soft over the head, wrapped round the neck and laid on the shoulders."""
    nb = B.T.out((0, .010, .50))
    def f(P):
        p = H.to(P); hd = smin(egg(p, (0, .016, .138), (.0880, .1070, .0990)), egg(p, (0, -.012, .070), (.0760, .0860, .0880)), .03); hd = hd + folds(p, (.25, .55, .8), 9, .0045, seed) * np.clip((p[:, 1] + .09) / .06, 0, 1)
        q = B.T.to(P); nk = limb(P, H.out((0, .006, .030)), nb, .084, .118, ((0, 1, 0), .88)); nk = nk + folds(P, (.45, .1, 1), 12, .015, seed + 1, .7); fr = np.clip(.5 - q[:, 1] / .06, 0, 1); ax = np.abs(q[:, 0]); dr = smax(melt(.03, B.trunk(P), B.sleeve(P, -1, .008), B.sleeve(P, 1, .008)) - .019 + folds(P, (.6, 0, .7), 10, .012, seed + 2, .8), (.335 + .75 * ax + 2.2 * ax ** 2) * (1 - fr) + (.415 - low + .65 * ax + 2.6 * ax ** 2) * fr + .008 * np.sin(q[:, 0] * 60) - q[:, 2], .012)
        d = melt(.030, hd, nk, dr); x, z = p[:, 0] / open_[0], (p[:, 2] - .094) / open_[1]; fo = (np.hypot(x, z) - 1) * .06; return smax(d, -np.maximum(fo, p[:, 1] + .030), .006)
    return f


def shoe(root, name, at, yaw, m, sole, kind="shoe", size=1.0, pitch=0.0):
    """A foot on the floor: at is the floor under the ankle, toes to -Y turned by yaw."""
    A = At(at, turn(yaw, pitch)); z = size
    def out2(q, g): return np.minimum(np.hypot(q[:, 0] / (.0450 + g), (q[:, 1] + .100) / (.0980 + g)) - 1, np.hypot(q[:, 0] / (.0360 + g), (q[:, 1] + .010) / (.0560 + g)) - 1) * .04
    def up(P):
        q = A.to(P) / z; d = melt(.030, egg(q, (0, -.120, .030), (.0430, .0790, .0330)), egg(q, (0, -.050, .048), (.0370, .0750, .0420)), egg(q, (0, .004, .050), (.0350, .0480, .0500)))
        if kind == "shoe": d = smin(d, limb(q, (0, .0, .050), (0, .004, .090), .036, .037), .015)
        else: d = smax(d, -egg(q, (0, -.030, .100), (.0290, .0560, .0580)), .004)
        return smax(d, .010 - q[:, 2], .002) * z
    lo, hi = A.o + V(-.12, -.24, -.03) * z, A.o + V(.12, .12, .15) * z; skin_of(name, up, lo, hi, .0030 * z, root, m, 700, uv=.3)
    skin_of(name.replace("shoe", "sole"), lambda P: (lambda q: smax(smax(out2(q, .002), q[:, 2] - .014, .002), -q[:, 2], .001) * z)(A.to(P) / z), lo, hi, .0035 * z, root, sole, 260, uv=.3)


def trousers(B, root, m, fat=.010, straight=.8, over=.008, tris=2200, uv=.06, lo=(-.26, -.24, .04), hi=(.26, .26, 1.02), depth=.006, name="trousers"):
    f = lambda P: smin(B.legs(P, fat, straight), smax(B.trunk(P) - over, B.T.to(P)[:, 2] - .02, .01), .03) + creases(B, P, 5, depth, True); skin_of(name, f, lo, hi, .0060, root, m, tris, uv=uv); return f


def collar(root, H, B, m, r=.060, z=.535, h=.030, wing=True, name="collar", front=.012):
    """A shirt collar: a band round the neck, open in front, with its two points."""
    F = At(B.T.out((0, .014, z)), B.T.M @ turn(0, 14))
    def f(P):
        q = F.to(P); rad = np.hypot(q[:, 0], q[:, 1] * 1.02) - r - .18 * np.maximum(-q[:, 2], 0); band = np.maximum(np.abs(rad) - .0032, np.abs(q[:, 2]) - h / 2); band = smax(band, -np.maximum(np.abs(q[:, 0]) - front - .25 * np.maximum(q[:, 2], 0), q[:, 1]), .002)
        if wing: w = np.maximum(np.abs(rad - .0070) - .0026, poly2(np.abs(q[:, 0]), q[:, 2], [(front - .002, h / 2), (.070, h / 2 + .004), (.066, -.012), (.040, -.034), (front + .004, -.006)])); w = np.maximum(w, q[:, 1]); band = np.minimum(band, w)
        return band
    skin_of(name, f, F.o - .11, F.o + .11, .0024, root, m, 700, uv=.1)


def feet(B, root, m, sole, kind="shoe", size=1.0, yaw=7, floor=0.0):
    for k, n in ((-1, "left"), (1, "right")): shoe(root, f"shoe_{n}", (B.an[k][0], B.an[k][1], floor), k * yaw, m, sole, kind, size)
