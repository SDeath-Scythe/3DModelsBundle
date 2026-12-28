"""Canvas print with a blue and gold agate picture (our own artwork) wrapped round a wood stretcher. Back on y = 0, origin at the bottom middle."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, H, D = 1.20, .80, .035
BAR = .040

a = args()
root = start("canvas-art")
art = mat("print_agate", "#ffffff", .62, tex="art_agate_blue.jpg", normal="linen_n.jpg", nstr=.12)
canvas = mat("fabric_canvas", "#e9e4d8", .85, normal="linen_n.jpg", nstr=.3)
wood = mat("wood_pine", "#d9b98c", .65)
steel = mat("metal_silver", "#cfcfce", .3, metal=1)

# wrapped canvas: front picture runs round the edges, as a real gallery wrap does
bm = bmesh.new(); lay = bm.loops.layers.uv.new("UVMap")
r = .004
nx, nz = 24, 16
prof = [(-D, 0)]                                    # (y, how far outward from the front edge)
def ring(inset, y): return [(sx * (W / 2 - inset), y, H / 2 + sz * (H / 2 - inset)) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
steps = [(r, -D, 0), (r * .3, -D + r * .3, .004), (0, -D + r, .007), (0, 0, D)]
R_ = [[bm.verts.new(p) for p in ring(i, y)] for i, y, _ in steps]
def uv(p, wrap):
    # picture area incl. the wrapped edges; mirrored content is avoided by scaling the print to the full sheet
    fx, fz = W + 2 * D, H + 2 * D
    x, z = p.x, p.z - H / 2
    return x, z, fx, fz
f = bm.faces.new(R_[0])
for l in f.loops: l[lay].uv = ((l.vert.co.x + W / 2 + D) / (W + 2 * D), (l.vert.co.z + D) / (H + 2 * D))
for (r0, s0), (r1, s1) in zip(zip(R_, steps), zip(R_[1:], steps[1:])):
    for i in range(4):
        j = (i + 1) % 4
        f = bm.faces.new([r0[i], r0[j], r1[j], r1[i]])
        out = ((0, -1), (1, 0), (0, 1), (-1, 0))[i]
        for l in f.loops:
            e = s0[2] if l.vert in r0 else s1[2]
            l[lay].uv = ((l.vert.co.x + out[0] * e + W / 2 + D) / (W + 2 * D), (l.vert.co.z + out[1] * e + D) / (H + 2 * D))
# folded back edge
back = [bm.verts.new(p) for p in ring(.025, 0)]
inn = [bm.verts.new(p) for p in ring(.025, -.0008)]
fr = [bm.verts.new(p) for p in ring(.0012, -D + .0040)]
ie = [bm.verts.new(p) for p in ring(.0012, -.0008)]
for A, B in ((R_[-1], back), (back, inn), (inn, ie), (ie, fr)):
    for i in range(4):
        j = (i + 1) % 4; bm.faces.new([A[i], A[j], B[j], B[i]])
bm.faces.new(fr)
ob = from_bm("canvas_print", bm, root, [art], keep_uv=True, smooth=30)
IN = .0016
for sz, s in ((0, "bottom"), (1, "top")):
    box(f"stretcher_{s}", (W - 2 * IN, D - .0066, BAR), (0, -.0010 - (D - .0066) / 2, IN + BAR / 2 + sz * (H - 2 * IN - BAR)), root, wood, bevel=.0008)
for sx, s in ((-1, "left"), (1, "right")):
    box(f"stretcher_{s}", (BAR, D - .0066, H - 2 * IN - 2 * BAR - .0006), (sx * (W / 2 - IN - BAR / 2), -.0010 - (D - .0066) / 2, H / 2), root, wood, bevel=.0008)
box("stretcher_middle", (BAR, D - .0090, H - 2 * IN - 2 * BAR - .0006), (0, -.0010 - (D - .0090) / 2, H / 2), root, wood, bevel=.0008)
for sx, s in ((-1, "left"), (1, "right")):
    tube(f"hanger_{s}", [(sx * .30 + .011 * math.cos(t), -.0022, H - BAR - .002 + .012 * math.sin(t)) for t in [2 * math.pi * i / 24 for i in range(24)]], .0010, root, steel, 8, closed=True)

finish(a, {
    "02_closeup_corner": dict(direction=(.7, -1, .35), box=((.35, -.04, .5), (.62, 0, .82)), lens=70),
    "03_back": dict(direction=(.4, 1, .2), box=((-.6, -.035, 0), (.6, 0, .8)), lens=60),
}, hero=(-.45, -1, .12), lift=1.2)
