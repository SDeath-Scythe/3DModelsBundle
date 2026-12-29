"""An open book with printed pages and a ribbon."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from books import *
a = args()
root = start("open-book")
cloth = mat("book_green", "#2f4a38", .72, normal="linen_n.jpg", nstr=.35)
page = mat("print_page", "#ffffff", .85, tex="print_page.jpg")
red = mat("ribbon", "#8a2f2a", .55, sheen=.3)
W, H, C = .150, .225, .0026                              # one page, and the cover board
for s, n, th in ((-1, "left", .019), (1, "right", .014)):
    N = 26; us = [(i / N) ** 1.5 for i in range(N + 1)]
    top = lambda u: C + .0006 + th * min(1, .12 + .88 * math.sin(min(1, u / .30) * math.pi / 2)) * (1 - .10 * u)
    bm = bmesh.new(); lay = bm.loops.layers.uv.new("UVMap"); R = []
    for y in (-H / 2, H / 2):
        R.append(([bm.verts.new((s * (u * W + .0004), y, top(u))) for u in us], [bm.verts.new((s * (u * (W - .0040) + .0004), y, C + .0003)) for u in us]))
    def quad(vs, uv):
        f = bm.faces.new(vs)
        for l in f.loops: l[lay].uv = uv(l.vert.co)
    plain = lambda c: (.04, .5 + c.y)
    for i in range(N):
        quad([R[0][0][i], R[0][0][i + 1], R[1][0][i + 1], R[1][0][i]], lambda c: ((s * c.x / W) if s > 0 else 1 - (s * c.x / W), c.y / H + .5))
        quad([R[0][1][i], R[0][1][i + 1], R[1][1][i + 1], R[1][1][i]], plain)
        for r in R: quad([r[0][i], r[0][i + 1], r[1][i + 1], r[1][i]], plain)
    for i in (0, N): quad([R[0][0][i], R[1][0][i], R[1][1][i], R[0][1][i]], plain)
    from_bm(f"pages_{n}", bm, root, page, smooth=40, keep_uv=True)
    box(f"cover_{n}", (W - .002, H + .008, C), (s * (W / 2 + .0045), 0, C / 2 + .0001), root, cloth, bevel=.0008, uv=.05)
box("cover_spine", (.0106, H + .008, .0024), (0, 0, .0013), root, cloth, bevel=.0004, uv=.05)
y0 = H / 2 + .001
def ztop(x): u = x / W; return C + .0006 + .014 * min(1, .12 + .88 * math.sin(min(1, u / .30) * math.pi / 2)) * (1 - .10 * u)
path = [(.0040 + .020 * t + .006 * math.sin(3 * t), y0 - (H + .028) * t) for t in (i / 40 for i in range(41))]
path = [(.0010, .1140)] + path; path.insert(next(i for i, p in enumerate(path) if p[1] < -.1133), (next(p[0] for p in path if p[1] < -.1133) - .0002, -.1133))
L = [Vector((x - .003, y, ztop(x - .003) + .0008 if y > -H / 2 - .001 else 0)) for x, y in path]
def drop(p, x):
    if p[1] > H / 2 + .0011: return .0030
    over = -H / 2 - .0008 - p[1]
    return max(.0008, ztop(x) + .0007 - max(0, over) * 1.1)
bm = bmesh.new(); A = [[bm.verts.new((p[0] + o, p[1], drop(p, p[0] + o) + h)) for o, h in ((-.003, 0), (.003, 0), (.003, .0005), (-.003, .0005))] for p in path]
for p, q in zip(A, A[1:]):
    for i in range(4): bm.faces.new([p[i], p[(i + 1) % 4], q[(i + 1) % 4], q[i]])
bm.faces.new(A[0]); bm.faces.new(A[-1][::-1]); from_bm("ribbon", bm, root, red, smooth=60)
finish(a, {
    "02_closeup_pages": dict(direction=(.2, -1, .8), box=((-.05, -.10, .0), (.10, .02, .02)), lens=70),
    "03_edge": dict(direction=(-.6, -1, .18), box=((-.16, -.12, 0), (.02, -.08, .022)), lens=70),
}, hero=(-.35, -1, .75))
