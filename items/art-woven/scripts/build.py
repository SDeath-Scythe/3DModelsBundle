"""Woven wall hanging: cream wool on a round stick, with braids, a diamond in two colors and long tassels cut to a point."""
import sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from artframes import *

W, TOP, LOW = .62, .92, .40                           # width of the weave, its top edge, its lower edge
a = args(); root = start("art-woven")
wool = mat("fabric_wool_cream", "#e4d9c4", .95, normal="linen_n.jpg", nstr=.4); warm = mat("fabric_wool_warm", "#b4694a", .95, normal="linen_n.jpg", nstr=.4); sand = mat("fabric_wool_sand", "#c9a677", .95, normal="linen_n.jpg", nstr=.4)
wood = mat("wood_oak", "#cba677", .5, tex="wood_honey.jpg"); cord = mat("cord_cotton", "#d9cdb6", .9)
Y = -.018; ROW = .0104; rows = int(round((TOP - LOW) / ROW)); COLS = 40
rod("stick", .0120, .76, (0, Y, TOP + .012), root, wood, 24, .002, axis="x", uv=.4)
for s, n in ((-1, "left"), (1, "right")): lathe(f"stick_end_{n}", [(0, 0), (.0135, 0), (.0165, .004), (.0165, .012), (.010, .020), (0, .022)], root, wood, 24, loc=(s * .3775 - (.0 if s > 0 else .0), Y, TOP + .012), axis="x", rot=None if s > 0 else (0, 0, math.pi))
def color(i, j):                                      # which wool a stitch has: a diamond in the middle and two bands
    z = i / rows; x = abs((j + .5) / COLS - .5) * 2; d = abs(z - .46) / .26 + x / .74
    if .70 < d < 1.0 or d < .30: return 1
    if .40 < d < .60: return 2
    if z < .085 or .895 < z < .955: return 2
    return 0
bms = [bmesh.new() for _ in range(3)]; lays = [b.loops.layers.uv.new("UVMap") for b in bms]
def bump(bm, c, rx, ry, rz, n=6, tilt=0):
    """One fat stitch: half of a soft lozenge that faces the room."""
    V = [[bm.verts.new((c[0] + rx * math.sin(t) * math.cos(p) + tilt * rz * math.cos(t), c[1] - ry * math.sin(t) * math.sin(p), c[2] + rz * math.cos(t))) for p in [math.pi * q / (n - 2) for q in range(n - 1)]] for t in (.62, 1.5708, 2.52)]
    a_, b_ = bm.verts.new((c[0] + tilt * rz, c[1], c[2] + rz)), bm.verts.new((c[0] - tilt * rz, c[1], c[2] - rz))
    for A, B in zip(V, V[1:]):
        for q in range(n - 2): bm.faces.new((A[q], A[q + 1], B[q + 1], B[q]))
    for q in range(n - 2): bm.faces.new((a_, V[0][q + 1], V[0][q])); bm.faces.new((b_, V[-1][q], V[-1][q + 1]))
cw = W / COLS
for i in range(rows):
    for j in range(COLS): k = color(i, j); bump(bms[k], (-W / 2 + (j + .5) * cw, Y + .002, LOW + (i + .5) * ROW), cw * .54, .0050, ROW * .66, 5, .55 if (i + j) % 2 else -.55)
for n, b, m in (("cream", bms[0], wool), ("warm", bms[1], warm), ("sand", bms[2], sand)): from_bm(f"stitches_{n}", b, root, m, smooth=70, uv=.12)
box("weave_back", (W - .004, .0050, TOP - LOW), (0, Y + .0045, (TOP + LOW) / 2), root, wool, bevel=.002, uv=.12)
for i in range(16):                                   # loops that hold the weave on the stick
    x = -W / 2 + .02 + i * (W - .04) / 15; tube(f"loop_{i + 1}", [(x, Y + .0150 * math.cos(t), TOP + .010 + .0155 * math.sin(t)) for t in [2 * math.pi * q / 18 for q in range(18)]], .0036, root, wool, 8, closed=True, uv=.1)
rs = random.Random(3)
def braid(name, z, m, r=.0058, amp=.0062):
    for s in range(3):
        P = [(-W / 2 + W * u, Y - .0085 - .0040 * math.sin(2 * (u * 58 + s * 2.094)), z + amp * math.sin(u * 58 + s * 2.094)) for u in [q / 112 for q in range(113)]]; tube(f"braid_{name}_{s + 1}", P, r, root, m, 6, uv=.1)
braid("top", TOP - .078, wool); braid("low", LOW + .062, wool)
B = [bmesh.new(), bmesh.new(), bmesh.new()]; NT = 40  # tassels: every one is a bundle of five strands
for i in range(NT):
    x = -W / 2 + (i + .5) * W / NT; end = .055 + .27 * abs(x) / (W / 2) + rs.uniform(-.008, .008); k = 1 if i % 10 in (4, 5) else 2 if i % 10 in (3, 6) else 0
    for q in range(5):
        t = 2 * math.pi * q / 5 + rs.random(); sw = rs.uniform(-.006, .006); P = []
        for u in [v / 6 for v in range(7)]: s = .0032 + .0030 * u; P.append((x + s * math.cos(t) + sw * u * u, Y + .001 + s * math.sin(t) * .9 + .002 * math.sin(u * 5 + q), LOW + .004 - (LOW + .004 - end - rs.uniform(-.004, .004) * (u == 1)) * u))
        bm_tube(B[k], P, .0030, 5)
    bump(B[k], (x, Y - .001, LOW - .012), .0085, .0100, .0085, 6)
for n, b, m in (("cream", B[0], wool), ("warm", B[1], warm), ("sand", B[2], sand)): from_bm(f"tassels_{n}", b, root, m, smooth=70, uv=.12)
tube("cord", [(-.345, Y, TOP + .014), (-.340, Y - .002, TOP + .030), (0, -.006, TOP + .175), (.340, Y - .002, TOP + .030), (.345, Y, TOP + .014)], .0026, root, cord, 8, uv=.1)
for s, n in ((-1, "left"), (1, "right")): tube(f"cord_wrap_{n}", [(s * .345 + .0022 * (q / 10 - 2), Y + .0140 * math.cos(q * .63), TOP + .012 + .0140 * math.sin(q * .63)) for q in range(41)], .0024, root, cord, 7, uv=.1)
rod("nail", .0035, .0140, (0, -.0070, TOP + .172), root, mat("metal_brass", "#b8935a", .34, metal=1), 14, axis="y")
finish(a, {"02_closeup_weave": dict(direction=(.4, -1, .2), box=((-.15, -.03, .48), (.2, 0, .78)), lens=70), "03_tassels": dict(direction=(-.3, -1, .1), box=((-.3, -.03, .02), (.3, 0, .46)), lens=60)}, hero=(-.4, -1, .12), lift=1.0)
