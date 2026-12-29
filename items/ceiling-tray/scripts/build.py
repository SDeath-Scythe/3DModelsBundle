"""Reception tray ceiling: a stepped white frame with warm light in the cove, and beams with downlights across the middle. The lowest face is z = 0 and it goes up from there."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, D = 3.60, 3.60
STEP1, STEP2 = .42, .16                 # width of the lower frame and of the second step
H1, H2 = .14, .28                       # height of the second step and of the upper ceiling
BEAMS = 5

a = args()
root = start("ceiling-tray")
white = mat("paint_ceiling", "#f3f1ec", .9, normal="paint_n.jpg", nstr=.12)
taupe = mat("paint_taupe", "#a39a8f", .85)
warm = mat("light_cove", "#ffd9a0", .5, emit="#ffc27a", estr=2.2)
glow = mat("light_cove_wash", "#ffe2b8", .8, emit="#ffc27a", estr=.5)
lens = mat("light_lens", "#fff4e0", .3, emit="#ffe9c8", estr=3)
steel = mat("metal_white", "#e9e8e5", .4)

def frame(name, w, d, b, z0, z1, m):
    """Rectangular ring, mitred: b = band width."""
    o = [(-w / 2, -d / 2), (w / 2, -d / 2), (w / 2, d / 2), (-w / 2, d / 2)]; i_ = [(-w / 2 + b, -d / 2 + b), (w / 2 - b, -d / 2 + b), (w / 2 - b, d / 2 - b), (-w / 2 + b, d / 2 - b)]
    bm = bmesh.new(); V = {(k, z): [bm.verts.new((x, y, zz)) for x, y in P] for k, P in (("o", o), ("i", i_)) for z, zz in ((0, z0), (1, z1))}
    for q in range(4):
        r = (q + 1) % 4
        for A in ((V["o", 0], V["i", 0]), (V["i", 0], V["i", 1]), (V["i", 1], V["o", 1]), (V["o", 1], V["o", 0])): bm.faces.new((A[0][q], A[0][r], A[1][r], A[1][q]))
    return from_bm(name, bm, root, m, uv=.4)
frame("frame_low", W, D, STEP1, 0, .030, white)
frame("frame_low_lip", W - 2 * STEP1 + .060, D - 2 * STEP1 + .060, .028, .0303, .0750, white)       # hides the light strip
w2, d2 = W - 2 * STEP1 + .32, D - 2 * STEP1 + .32
frame("cove_light", w2 - .060, d2 - .060, .022, .0303, .0440, warm)
frame("cove_side", w2 + .030, d2 + .030, .030, .0305, H1 - .0003, white)
frame("cove_glow", w2 - .0312, d2 - .0312, .002, .0306, H1 - .0006, glow)        # the lit wall of the cove, seen from below
frame("frame_middle", w2 + .030, d2 + .030, .175 + STEP2, H1, H1 + .024, white)
for i in range(8):                      # light that washes over the second step and fades away from the cove
    frame(f"cove_wash_{i+1}", w2 - .040 - .060 * i, d2 - .040 - .060 * i, .0296, H1 - .0012, H1 - .0006, mat(f"light_wash_{i+1}", "#f3f1ec", .9, emit="#ffc27a", estr=.5 * (1 - i / 8) ** 1.5))
w3, d3 = w2 + .030 - 2 * (.175 + STEP2), d2 + .030 - 2 * (.175 + STEP2)
frame("upper_side", w3 + .030, d3 + .030, .014, H1 + .0243, H2 - .0003, white)
box("upper_ceiling", (w3 + .030, d3 + .030, .020), (0, 0, H2 + .010), root, white, bevel=0, uv=.4)
frame("outer_side", W, D, .018, .0303, H2 + .020, white)
# beams run front to back under the upper ceiling
for i in range(BEAMS):
    x = -w3 / 2 + w3 * (i + .5) / BEAMS
    box(f"beam_{i+1}", (.170, d3 - .002, .010), (x, 0, H1 + .040), root, white, bevel=.001, uv=.4)
    for sx, s in ((-1, "left"), (1, "right")): box(f"beam_{i+1}_side_{s}", (.012, d3 - .002, H2 - H1 - .0456), (x + sx * .0786, 0, (H1 + .0453 + H2 - .0003) / 2), root, taupe, bevel=0)
    for k in range(3):
        y = d3 * (-.32 + .32 * k)
        lathe(f"downlight_{i+1}_{k+1}_ring", [(.0300, -.0062), (.0400, -.0062), (.0440, -.0045), (.0445, -.0020), (.0445, -.0003), (.0300, -.0003), (.0300, -.0062)], root, steel, 32, loc=(x, y, H1 + .035))
        cyl(f"downlight_{i+1}_{k+1}_lens", .0296, .0025, (x, y, H1 + .0305), root, lens, 32)

finish(a, {
    "02_closeup_cove": dict(direction=(-.5, -1, -.75), box=((.6, .9, 0), (1.8, 1.8, .3)), lens=50),
    "03_beams": dict(direction=(-.5, -1, -.9), box=((-.8, -.8, .1), (.8, .8, .3)), lens=50),
}, hero=(-.5, -1, -.62), lift=3.6)
