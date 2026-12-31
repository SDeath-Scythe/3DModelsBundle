"""Swing door for a kitchen: a pale blue-grey leaf with a round window, steel kick plates and a push plate, in a steel frame. It has no handle and swings both ways.
It fits the opening of the wall section with a door. The leaf hangs on the pivot "door_leaf" in the middle of the wall."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
LW, LH, LT, FD = .890, 2.040, .044, .1214
JAMB, OW, OH = .032, .906, 2.059
a = args()
root = start("swing-door")
leaf = mat("laminate_blue_grey", "#9fb0b4", .42, coat=.15)
edge = mat("rubber_edge", "#2b2e30", .7)
steel = mat("metal_satin", "#c4c4c2", .30, metal=1)
brushed = mat("steel_brushed", "#b5b9bb", .38, metal=1)
glass = mat("glass_clear", "#d9e6e6", .04, trans=.9, alpha=.30)
for sx, s in ((-1, "left"), (1, "right")):
    box(f"frame_jamb_{s}", (JAMB, FD, OH), (sx * (OW / 2 + JAMB / 2), 0, OH / 2), root, brushed, bevel=.002)
    for y, n in ((-FD / 2 - .0063, "front"), (FD / 2 + .0063, "back")): box(f"trim_{n}_{s}", (.058, .012, OH + .006), (sx * (OW / 2 + .006 + .029), y, (OH + .006) / 2), root, brushed, bevel=.003, seg=3)
box("frame_head", (OW + 2 * JAMB, FD, JAMB), (0, 0, OH + JAMB / 2 + .0002), root, brushed, bevel=.002)
for y, n in ((-FD / 2 - .0063, "front"), (FD / 2 + .0063, "back")): box(f"trim_{n}_head", (OW + .012 + .116, .012, .058), (0, y, OH + .0064 + .029), root, brushed, bevel=.003, seg=3)
pv = empty("door_leaf", root, (-OW / 2 + .036, 0, 0)); X0, Z0 = -.028, .010
L = lambda x, y, z: (X0 + x, y, Z0 + z)
CX, CZ, R = LW / 2, 1.50, .165
# leaf with a round hole: a ring of faces from the circle out to the rectangle
bm = bmesh.new(); N = 64; g = .011
def rect(t):
    c, s = math.cos(t), math.sin(t); xs, zs = (LW - g - CX) if c > 0 else (CX - g), (LH - g - CZ) if s > 0 else (CZ - g)
    k = min(xs / abs(c) if abs(c) > 1e-9 else 9, zs / abs(s) if abs(s) > 1e-9 else 9); return CX + k * c, CZ + k * s
ang = sorted({2 * math.pi * i / N for i in range(N)} | {math.atan2(z - CZ, x - CX) % (2 * math.pi) for x in (g, LW - g) for z in (g, LH - g)})
V = [[bm.verts.new((x, y, z)) for x, z in p] for y in (-LT / 2, LT / 2) for p in ([rect(t) for t in ang], [(CX + R * math.cos(t), CZ + R * math.sin(t)) for t in ang])]
for k in range(len(ang)):
    j = (k + 1) % len(ang)
    for q in ((V[0][k], V[0][j], V[1][j], V[1][k]), (V[2][k], V[3][k], V[3][j], V[2][j]), (V[0][k], V[2][k], V[2][j], V[0][j]), (V[1][k], V[1][j], V[3][j], V[3][k])): bm.faces.new(q)
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
from_bm("leaf", bm, root, leaf, loc=L(0, 0, 0), parent=pv)
for x, s in ((g / 2, "hinge"), (LW - g / 2, "free")): box(f"leaf_edge_{s}", (g - .0004, LT, LH), L(x, 0, LH / 2), root, edge, bevel=.003, seg=3, parent=pv)
for z, s in ((g / 2, "bottom"), (LH - g / 2, "top")): box(f"leaf_edge_{s}", (LW - 2 * g - .0004, LT, g - .0004), L(LW / 2, 0, z), root, edge, bevel=.002, parent=pv)
lathe("window_glass", [(0, -.004), (R - .002, -.004), (R - .002, .004), (0, .004)], root, glass, 48, loc=L(CX, 0, CZ), axis="y", parent=pv)
for sg, n in ((-1, "front"), (1, "back")):
    y = sg * LT / 2; q = lambda r, d: (r, y + sg * d)
    P = [q(R - .006, -.004), q(R - .006, .008), q(R - .002, .0105), q(R + .020, .0105), q(R + .026, .006), q(R + .026, .0002), q(R - .006, -.004)]
    lathe(f"window_ring_{n}", P if sg > 0 else P[::-1], root, steel, 64, loc=L(CX, 0, CZ), axis="y", parent=pv)
    lo, hi = sorted((y + sg * .0002, y + sg * .0018))
    prism(f"kick_plate_{n}", rounded_rect(LW - .05, .300, .006, 4), lo, hi, root, brushed, bevel=.0005, loc=L(LW / 2, 0, .172), parent=pv)
    prism(f"push_plate_{n}", rounded_rect(.100, .360, .012, 5), lo, hi, root, brushed, bevel=.0005, loc=L(LW - .085, 0, 1.12), parent=pv)
    prism(f"bumper_{n}", rounded_rect(LW - .100, .060, .020, 6), *sorted((y + sg * .0002, y + sg * .0120)), root, edge, bevel=.004, seg=3, loc=L(LW / 2 + .025, 0, .86), parent=pv)
# it turns on a pin in the floor and one in the frame
rod("pin_floor", .018, .0092, (0, 0, .0046), root, steel, 24, parent=pv); rod("pin_top", .010, .0088, (0, 0, OH - .0045), root, steel, 24, parent=pv)
finish(a, {
    "02_closeup_window": dict(direction=(-.55, -1, .2), box=((-.25, -.05, 1.25), (.25, .05, 1.75)), lens=75),
    "03_closeup_plates": dict(direction=(.6, -1, .25), box=((0, -.05, .1), (.5, .05, 1.35)), lens=65),
}, hero=(-.55, -1, .16))
