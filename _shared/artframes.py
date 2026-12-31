"""Frames and pictures for wall art. Every piece hangs with its back on y = 0 and its origin at the middle of its lower edge."""
from hotelkit import *


def moulding(name, W, H, prof, root, m, z0=0.0, uv=.5):
    """A mitred frame W x H outside. prof = [(how far in from the outside edge, y)], going round the closed section of the bar."""
    bm = bmesh.new(); lay = bm.loops.layers.uv.new("UVMap"); n = len(prof)
    corners = lambda i, y: [(sx * (W / 2 - i), y, z0 + H / 2 + sz * (H / 2 - i)) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    R = [[bm.verts.new(p) for p in corners(i, y)] for i, y in prof]; run = [0]
    for (a, b), (c, d) in zip(prof, prof[1:] + prof[:1]): run.append(run[-1] + math.hypot(c - a, d - b))
    for k in range(n):
        A, B = R[k], R[(k + 1) % n]
        for i in range(4):
            j = (i + 1) % 4; f = bm.faces.new((A[i], A[j], B[j], B[i])); ax = i % 2
            for l in f.loops: q = l.vert.co; l[lay].uv = ((run[k] if l.vert in A else run[k + 1]) / uv + i * .23, (q.x if ax == 0 else q.z) / uv)
    return from_bm(name, bm, root, m, keep_uv=True, smooth=28)


def picture(name, w, h, y, root, m, z=0.0, at=(0, 0, 1, 1), t=.0012, x=0.0):
    """A printed sheet, w x h, its face at y and its lower edge at z. at = the part of the picture that it shows (u0, v0, u1, v1)."""
    bm = bmesh.new(); lay = bm.loops.layers.uv.new("UVMap")
    P = [(-w / 2, 0), (w / 2, 0), (w / 2, h), (-w / 2, h)]
    a, b = [[bm.verts.new((x + p, q, z + r)) for p, r in P] for q in (y, y + t)]
    for f in [a, b[::-1]] + [(a[j], a[i], b[i], b[j]) for i, j in ((0, 1), (1, 2), (2, 3), (3, 0))]: bm.faces.new(f)
    for f in bm.faces:
        for l in f.loops: c = l.vert.co; l[lay].uv = (at[0] + (at[2] - at[0]) * ((c.x - x) / w + .5), at[1] + (at[3] - at[1]) * (c.z - z) / h)
    return from_bm(name, bm, root, m, keep_uv=True, smooth=20)


def mount(name, W, H, w, h, y, root, m, z=0.0, t=.0024):
    """The card round a picture: W x H outside, with a sloping cut w x h."""
    i, k = (W - w) / 2, (H - h) / 2; s = t * .8; bm = bmesh.new()
    ring = lambda a, b, q: [bm.verts.new((sx * (W / 2 - a), q, z + H / 2 + sz * (H / 2 - b))) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    R = [ring(0, 0, y), ring(i - s, k - s, y), ring(i, k, y + t), ring(0, 0, y + t)]
    for A, B in zip(R, R[1:] + R[:1]):
        for p in range(4): q = (p + 1) % 4; bm.faces.new((A[p], A[q], B[q], B[p]))
    return from_bm(name, bm, root, m, smooth=20)


def framed(root, W, H, frame, name, bar=.022, depth=.028, card=None, at=(0, 0, 1, 1), glass=True, inner=None, paper="#f2eee4", lip=.006):
    """A framed print behind glass. card = width of the mount round it (left/right, top/bottom), None = no mount; inner = a second, thin strip inside the frame."""
    e = .0008; moulding("frame", W, H, [(0, -e), (0, -depth + .0022), (.0009, -depth + .0007), (.0026, -depth), (bar - .0022, -depth), (bar - .0008, -depth + .0008), (bar, -depth + .0024), (bar, -.0170), (bar - lip, -.0166), (bar - lip, -e)], root, frame)
    iw, ih = W - 2 * bar, H - 2 * bar; g = lip - .0010; yb = -.0068
    art = mat("print_" + name, "#ffffff", .75, tex=f"art_{name}.jpg")
    box("backing", (iw + 2 * g, .0050, ih + 2 * g), (0, -.0010 - .0025, H / 2), root, mat("board_backing", "#a98f6d", .9), bevel=0)
    if card:
        w, h = iw - 2 * card[0], ih - 2 * card[1]
        picture("print", w + .012, h + .012, yb - .0012, root, art, (H - h - .012) / 2, at); mount("mount", iw + 2 * g, ih + 2 * g, w, h, yb - .0040, root, mat("paper_mount", paper, .9), bar - g)
    else: picture("print", iw + 2 * g, ih + 2 * g, yb - .0012, root, art, bar - g, at)
    if inner: moulding("inner_strip", iw - .0010, ih - .0010, [(0, -.0160), (.0050, -.0160), (.0050, -.0125), (0, -.0125)], root, inner, bar + .0005)
    if glass: box("glass", (iw + 2 * g, .0018, ih + 2 * g), (0, -.0150 if not inner else -.0116, H / 2), root, mat("glass_clear", "#e8efee", .03, alpha=.07), bevel=0)
    hangers(root, W, H)


def hangers(root, W, H, y=-.0004):
    """Two small steel plates at the back, near the top."""
    steel = mat("metal_silver", "#cfcfce", .3, metal=1)
    for sx, s in ((-1, "left"), (1, "right")): box(f"hanger_{s}", (.012, .0008, .030), (sx * W * .32, y, H - .040), root, steel, bevel=0)


def shots(W, H, D=.03, corner=.20):
    return {"02_closeup_corner": dict(direction=(.7, -1, .35), box=((W / 2 - corner, -D, H - corner), (W / 2, 0, H)), lens=70),
            "03_back": dict(direction=(.4, 1, .2), box=((-W / 2, -D, 0), (W / 2, 0, H)), lens=60)}
