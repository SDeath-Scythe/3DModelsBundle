"""Bathroom toiletries on a small walnut tray: three bottles, a wrapped soap, two cartons and a jar of cotton."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
from lettering import letters
a = args()
root = start("toiletries")
wood = mat("wood_walnut", "#ffffff", .42, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.35)
cap = mat("plastic_black", "#1b1c1e", .42)
ink = mat("ink_dark", "#33302c", .7)
label = mat("paper_white", "#f6f3ec", .7)
amber = mat("bottle_amber", "#9a5a24", .10, alpha=.72, coat=.5)
green = mat("bottle_green_clear", "#7d9a72", .10, alpha=.72, coat=.5)
cream = mat("bottle_cream", "#efe4cf", .28, coat=.4)
kraft = mat("paper_kraft", "#c8a77c", .8)
glass = mat("glass_clear", "#f3f8f6", .06, alpha=.16, double=True)
cotton = mat("cotton_white", "#fbfaf7", 1, normal="velvet_n.jpg", nstr=.6)
steel = mat("metal_silver", "#cfcfce", .25, metal=1)
W, D = .300, .140; Z = .0082
# tray turned from one piece: a floor with a raised rim
def rr(d, z, r=.018): return [Vector((x, y, z)) for x, y in rounded_rect(W - 2 * d, D - 2 * d, max(r - d, .003), 6)]
loft("tray", [rr(.004, 0), rr(.0008, .0014), rr(0, .004), rr(0, .0170), rr(.0010, .0190), rr(.0040, .0190), rr(.0050, .0175), rr(.0062, .0095), rr(.0085, .0082)], root, wood, smooth=35, uv=1.2)
def bottle(n, x, y, m, text, ang=0):
    P = empty(f"bottle_{n}", root, (x, y, Z)); P.rotation_euler.z = math.radians(ang); r, h = .0185, .072
    lathe(f"bottle_{n}_body", [(0, 0), (r - .003, 0), (r - .0008, .0008), (r, .0030), (r, h - .008), (r - .0015, h - .003), (r - .006, h + .0010), (.0085, h + .0030), (.0080, h + .0080), (0, h + .0080)], root, m, 48, parent=P)
    lathe(f"bottle_{n}_cap", [(0, h + .0040), (.0112, h + .0040), (.0116, h + .0050), (.0116, h + .0215), (.0106, h + .0228), (0, h + .0228)], root, cap, 40, parent=P)
    # paper label: a strip round the front of the bottle
    q = [math.radians(-90 + i * 5) for i in range(-15, 16)]
    out = [(math.cos(t) * (r + .0007), math.sin(t) * (r + .0007)) for t in q] + [(math.cos(t) * (r + .0001), math.sin(t) * (r + .0001)) for t in q[::-1]]
    prism(f"bottle_{n}_label", out, .016, .052, root, label, plane="xy", parent=P)
    letters(f"bottle_{n}_words", text, .0046, root, ink, (0, 0, .036), wrap=r + .0012, parent=P)
    bm = bmesh.new()
    for zz in (.0290, .0430):
        t = [math.radians(-90 + i * 6) for i in range(-8, 9)]
        for t0, t1 in zip(t, t[1:]): bm.faces.new([bm.verts.new((math.cos(p) * (r + .0012), math.sin(p) * (r + .0012), z_)) for p, z_ in ((t0, zz), (t1, zz), (t1, zz + .0005), (t0, zz + .0005))])
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)
    from_bm(f"bottle_{n}_lines", bm, root, ink, parent=P)
bottle(1, -.118, .026, amber, "SHAMPOO", 6); bottle(2, -.072, .034, green, "CONDITIONER", -4); bottle(3, -.026, .026, cream, "BODY LOTION", 3)
# soap: a round bar in pleated paper with a round sticker
S = (-.088, -.030, Z)
bm = bmesh.new(); n = 96; prof = [(.0010, 0), (.0225, 0), (.0252, .0030), (.0260, .0085), (.0250, .0140), (.0222, .0170), (.0120, .0178), (.0010, .0170)]; rings = []
for r, z in prof: rings.append([bm.verts.new(((r + (.0006 if i % 4 < 2 else 0) * min(1, r / .02)) * math.cos(2 * math.pi * i / n), (r + (.0006 if i % 4 < 2 else 0) * min(1, r / .02)) * math.sin(2 * math.pi * i / n), z + (.0004 if i % 4 < 2 and z > .012 else 0))) for i in range(n)])
for r0, r1 in zip(rings, rings[1:]):
    for i in range(n): bm.faces.new((r0[i], r0[(i + 1) % n], r1[(i + 1) % n], r1[i]))
bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
from_bm("soap", bm, root, label, loc=S, smooth=25)
cyl("soap_sticker", .0125, .0010, (S[0], S[1], S[2] + .0178), root, kraft, 40, bev=.0003)
letters("soap_words", "SOAP", .0058, root, ink, (S[0], S[1], S[2] + .0192), flat=True)
# two cartons
def carton(nm, x, y, size, m, words, ang, z=Z):
    P = empty(nm, root, (x, y, z)); P.rotation_euler.z = math.radians(ang)
    box(f"{nm}_box", size, (0, 0, size[2] / 2), root, m, bevel=.0008, parent=P)
    box(f"{nm}_band", (size[0] + .0008, size[1] + .0008, size[2] * .16), (0, 0, size[2] * .86), root, label if m is kraft else kraft, bevel=.0003, parent=P)
    for i, w_ in enumerate(words): letters(f"{nm}_words_{i+1}", w_, .0054, root, ink, (0, -size[1] / 2 - .0004, size[2] * (.52 - .16 * i)), parent=P)
carton("shower_cap", .032, .036, (.048, .018, .062), kraft, ("SHOWER", "CAP"), -5)
carton("sewing_kit", -.012, -.030, (.056, .020, .036), label, ("SEWING", "KIT"), 8)
# glass jar with cotton pads and a steel lid
J = (.098, .002, Z); jr, jh = .036, .074
lathe("jar", [(0, 0), (jr - .004, 0), (jr - .001, .0012), (jr, .004), (jr, jh - .004), (jr - .001, jh), (jr - .0026, jh), (jr - .0030, jh - .004), (jr - .0030, .0070), (jr - .006, .0050), (0, .0045)], root, glass, 56, loc=J)
for i in range(9): lathe(f"cotton_{i+1}", [(0, 0), (.0275, 0), (.0290, .0014), (.0290, .0042), (.0275, .0056), (0, .0056)], root, cotton, 36, loc=(J[0] + .0016 * math.sin(i * 2.4), J[1] + .0016 * math.cos(i * 1.7), Z + .0053 + i * .0061), uv=.5)
lathe("jar_lid", [(0, 0), (jr + .0006, 0), (jr + .0012, .0010), (jr + .0010, .0040), (jr - .002, .0062), (.010, .0080), (0, .0082)], root, steel, 56, loc=(J[0], J[1], Z + jh + .0002))
lathe("jar_knob", [(0, 0), (.0040, 0), (.0035, .0035), (.0070, .0070), (.0074, .0100), (.0050, .0125), (0, .0130)], root, steel, 32, smooth=70, loc=(J[0], J[1], Z + jh + .0078))
finish(a, {
    "02_closeup_bottles": dict(direction=(-.2, -1, .35), box=((-.14, -.06, 0), (0, .05, .11)), lens=80),
    "03_closeup_jar": dict(direction=(.4, -1, .5), box=((.0, -.05, 0), (.14, .05, .11)), lens=80),
}, hero=(-.35, -1, .55))
