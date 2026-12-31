"""The dark door plates with a brass picture and a word, all in one size: 160 x 220 mm. The back is on y = 0."""
from lettering import *

W, H, C = .160, .220, .030                                          # C = height of the picture's middle
Y0, Y1 = -.0138, -.0108                                             # front and back of the brass


def plate(key):
    root = start(key)
    dark = mat("plate_dark", "#22262b", .38, coat=.3); brass = mat("brass_brushed", "#c8a45c", .28, metal=1)
    prism("back_box", rounded_rect(W - .012, H - .012, .010, 5), -.0050, 0, root, dark)
    prism("plate", rounded_rect(W, H, .016, 8), -.0110, -.0052, root, dark, bevel=.0015, seg=3)
    return root, brass


def circle(r, x=0, z=0, n=48): return [(x + r * math.cos(2 * math.pi * i / n), z + r * math.sin(2 * math.pi * i / n)) for i in range(n)]


def shape(name, pts, root, m, up=0): return prism(name, pts, Y0 - up, Y1, root, m, bevel=.0005)


def frame(name, outer, inner, root, m):
    """A flat piece with a hole in it; both outlines have the same number of points."""
    bm = bmesh.new(); n = len(outer)
    V = [[bm.verts.new((x, y, z)) for x, z in p] for y in (Y0, Y1) for p in (outer, inner)]
    for k in range(n):
        j = (k + 1) % n
        for q in ((V[0][k], V[0][j], V[1][j], V[1][k]), (V[2][k], V[3][k], V[3][j], V[2][j]), (V[0][k], V[2][k], V[2][j], V[0][j]), (V[1][k], V[1][j], V[3][j], V[3][k])): bm.faces.new(q)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return from_bm(name, bm, root, m)


def moved(pts, x, z): return [(a + x, b + z) for a, b in pts]


def word(text, root, m, size=.0205, z=-.0720): return letters("word", text, size, root, m, (0, -.0113, z), spacing=1.14, res=6)


def done(a): finish(a, {
    "02_closeup": dict(direction=(-.5, -1, .3), box=((-.055, -.014, -.02), (.055, 0, .085)), lens=80),
    "03_side": dict(direction=(-1, -.4, .2), box=((-.08, -.014, -.11), (.08, 0, .11)), lens=80),
}, hero=(-.5, -1, .2))
