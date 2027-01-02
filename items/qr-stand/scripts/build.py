"""A small clear acrylic stand for the table with a white card, a printed square code in rust red and a line that says it is the menu."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("qr-stand")
rnd = random.Random(21); g = sheer(.10); pa, ink = mat("paper_white", "#fbf9f4", .7), mat("print_ink", "#8a3b2a", .6); W, H = .090, .130
P = empty("leaning_part", root, (0, .016, .0102)); P.rotation_euler = (-.16, 0, 0)
top("foot", rounded_rect(W + .006, .060, .006, 5), 0, .0100, root, g, bevel=.001)
def sheet(n, w, h, y0, y1, z, m_, r=.004): prism(n, [(x, z + q) for x, q in rounded_rect(w, h, r, 5, (0, h / 2))], y0, y1, root, m_, plane="xz", parent=P)
sheet("plate_front", W, H + .006, -.0055, -.0025, -.0030, g); sheet("plate_back", W, H + .006, .0005, .0035, -.0030, g); sheet("card", W - .010, H - .010, -.0016, -.0004, .0080, pa, .003)
n = 21; c = .0026; x0, zt = -n * c / 2, .1090
def eye(i, j): return any(a_ <= i < a_ + 7 and b_ <= j < b_ + 7 for a_, b_ in ((0, 0), (n - 7, 0), (0, n - 7)))
def near(i, j): return any(a_ - 1 <= i < a_ + 8 and b_ - 1 <= j < b_ + 8 for a_, b_ in ((0, 0), (n - 7, 0), (0, n - 7)))
bm = bmesh.new()
for j in range(n):                                                                                   # one bar for each run of dark squares
    i = 0
    while i < n:
        k_ = i
        while k_ < n and not near(k_, j) and (k_ + j) % 23 != 0 and rnd.random() < .56: k_ += 1
        if k_ > i: bm_box(bm, ((k_ - i) * c, .0004, c * .98), (x0 + (i + k_) / 2 * c, -.00185, zt - (j + .5) * c), 0)
        i = k_ + 1
from_bm("code", bm, root, ink, smooth=0, parent=P)
for q, (i, j) in enumerate(((0, 0), (n - 7, 0), (0, n - 7))):
    cx, cz = x0 + (i + 3.5) * c, zt - (j + 3.5) * c; o_ = lambda s: [(cx + x, cz + z) for x, z in rounded_rect(s, s, .0012, 4)]
    bm = bmesh.new(); A, B_ = ([[bm.verts.new((x, y, z)) for x, z in o_(s)] for s in (7 * c, 5 * c)] for y in (-.00205, -.00165)); N = len(A[0])
    for u in range(N): v = (u + 1) % N; [bm.faces.new(f) for f in ((A[0][u], A[0][v], A[1][v], A[1][u]), (B_[0][v], B_[0][u], B_[1][u], B_[1][v]), (A[0][v], A[0][u], B_[0][u], B_[0][v]), (A[1][u], A[1][v], B_[1][v], B_[1][u]))]
    from_bm(f"code_corner_{q+1}", bm, root, ink, smooth=30, parent=P); prism(f"code_dot_{q+1}", [(cx + x, cz + z) for x, z in rounded_rect(3 * c, 3 * c, .0010, 4)], -.00205, -.00165, root, ink, plane="xz", parent=P)
for nm, tx, s, z in (("word_menu", "MENU", .0100, .0400), ("word_camera", "Point your camera here", .0066, .0262)): ob = solid(nm, tx, s, .0004, root, ink, (0, -.00165, z)); ob.parent = P
finish(a, {"02_closeup_code": dict(direction=(-.3, -1, .3), box=((-.045, -.02, .05), (.045, .03, .14)), lens=75),
           "03_closeup_foot": dict(direction=(-.7, -1, .5), box=((-.05, -.03, 0), (.05, .03, .05)), lens=70)}, hero=(-.45, -1, .35))
