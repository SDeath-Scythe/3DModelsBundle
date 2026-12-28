"""Bedside telephone: white desk phone with a corded handset, keypad, message light and a speed dial panel."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, D = .165, .215
H_BACK, H_FRONT = .062, .026

a = args()
root = start("telephone")
white = mat("plastic_white", "#ecebe6", .38)
key = mat("plastic_key", "#f6f5f2", .42)
grey = mat("plastic_grey", "#8b8d8f", .45)
dark = mat("plastic_dark", "#242424", .5)
red = mat("light_message", "#b5281f", .25, emit="#ff3b2a", estr=.8)
SL = math.atan2(H_BACK - H_FRONT, D)               # slope of the face

# body: wedge with rounded edges
bm = bmesh.new()
f = [(-D / 2, .004), (D / 2, .004), (D / 2, H_BACK), (-D / 2, H_FRONT)]
bm_prism(bm, f, -W / 2, W / 2, plane="yz")
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
bmesh.ops.bevel(bm, geom=list(bm.edges), offset=.007, segments=4, profile=.5, affect="EDGES", clamp_overlap=True)
from_bm("body", bm, root, white, smooth=50)
for i, (x, y) in enumerate(((-1, -1), (1, -1), (-1, 1), (1, 1))):
    cyl(f"foot_{i+1}", .008, .0045, (x * (W / 2 - .018), y * (D / 2 - .022), 0), root, dark, 18)

pl = empty("face", root, (0, 0, (H_BACK + H_FRONT) / 2))
pl.rotation_euler = (SL, 0, 0)
def on(n, poly, d0, d1, m, x, y, bev=.0006, **k):
    return prism(n, poly, d0, d1, root, m, plane="xy", bevel=bev, loc=(x, y, 0), parent=pl, smooth=40, **k)
# keypad 3 x 4 with raised marks, right of the handset
KX, KY = .030, -.018
on("keypad_panel", rounded_rect(.082, .098, .006, 5), .0003, .0014, grey, KX, KY, bev=.0004)
SEG = {"0": "abcdef", "1": "bc", "2": "abged", "3": "abgcd", "4": "fgbc", "5": "afgcd", "6": "afgedc", "7": "abc", "8": "abcdefg", "9": "abcdfg"}
marks = bmesh.new()
def glyph(c, x, y, z, w=.0034, h=.0056, s=.0009):
    P = {"a": (0, h / 2, 1), "g": (0, 0, 1), "d": (0, -h / 2, 1), "b": (w / 2, h / 4, 0), "c": (w / 2, -h / 4, 0), "f": (-w / 2, h / 4, 0), "e": (-w / 2, -h / 4, 0)}
    if c in SEG:
        for k in SEG[c]:
            dx, dy, hz = P[k]
            bm_box(marks, (w + s, s, .0003) if hz else (s, h / 2 + s, .0003), (x + dx, y + dy, z + (0 if hz else .00004)))
    elif c == "*":
        for an in (0, 60, 120):
            r = bm_box(marks, (.0046, s, .0003), (0, 0, 0)); R_ = Matrix.Translation((x, y, z + an * 1e-6)) @ Matrix.Rotation(math.radians(an), 4, "Z")
            for v in {v for f_ in r for v in f_.verts}: v.co = R_ @ v.co
    else:
        for d in (-.0011, .0011):
            bm_box(marks, (s * .8, .0052, .0003), (x + d, y, z)); bm_box(marks, (.0052, s * .8, .0003), (x, y + d, z + .00004))
for i, c in enumerate("123456789*0#"):
    x, y = KX + (i % 3 - 1) * .0245, KY + .034 - (i // 3) * .0225
    on(f"key_{'star' if c == '*' else 'hash' if c == '#' else c}", rounded_rect(.0185, .0150, .003, 4), .0016, .0052, key, x, y, bev=.0012)
    glyph(c, x, y, .00535)
from_bm("key_marks", marks, root, dark, parent=pl, smooth=0)
# speed dial column above, message light, small display strip
for i in range(3):
    on(f"service_key_{i+1}", rounded_rect(.0225, .0085, .002, 4), .0004, .0032, key, KX + (i - 1) * .0265, KY + .062, bev=.0008)
on("label_strip", rounded_rect(.082, .012, .002, 4), .0003, .0012, dark, KX, KY + .078, bev=.0003)
on("message_light", rounded_rect(.018, .006, .0028, 5), .0004, .0034, red, KX + .030, KY + .092, bev=.001)

# handset on the left, standing over two cradle wells
HX = -.052
for y, n in ((.070, "ear"), (-.072, "mouth")):
    on(f"cradle_{n}", rounded_rect(.052, .048, .014, 6), .0003, .0030, white, HX, y, bev=.0012)
hs = empty("handset", root, (HX, 0, .0022), parent=pl)
sec = []
N, S = 28, 44
bm = bmesh.new()
rings = []
for i in range(S + 1):
    t = i / S; y = -.104 + .208 * t
    e = abs(2 * t - 1)
    cap = min(1, min(t, 1 - t) * S / 4.5); c = math.sqrt(max(0, 1 - (1 - cap) ** 2)) if cap < 1 else 1
    grip = 1 / (1 + math.exp((e - .55) * 16))      # 1 in the middle
    w = (.047 - .013 * grip) * (.55 + .45 * c)
    zt = .047 + .003 * (1 - e * e) - .010 * (1 - c)
    zb = .0005 + .025 * grip + .006 * (1 - c)
    rg = []
    for k in range(N):
        an = 2 * math.pi * k / N; ca, sa = math.cos(an), math.sin(an); q = .62
        rg.append(bm.verts.new((w / 2 * math.copysign(abs(ca) ** q, ca), y, (zt + zb) / 2 + (zt - zb) / 2 * math.copysign(abs(sa) ** q, sa))))
    rings.append(rg)
for r0, r1 in zip(rings, rings[1:]):
    for k in range(N): bm.faces.new([r0[k], r0[(k + 1) % N], r1[(k + 1) % N], r1[k]])
bm.faces.new(rings[0]); bm.faces.new(rings[-1][::-1])
from_bm("handset_shell", bm, root, white, parent=hs, smooth=60)
# coiled cord from the handset's lower end round to the body's side
path = smooth_path([(HX, -D / 2 - .001, .040), (HX - .004, -D / 2 - .020, .024), (HX - .030, -D / 2 - .026, .0115), (HX - .062, -D / 2 + .010, .0100), (HX - .062, -D / 2 + .070, .0100), (HX - .046, -.012, .0120), (-W / 2 - .003, .012, .016)], 60)
L = [0]
for p, q in zip(path, path[1:]): L.append(L[-1] + (q - p).length)
turns = 46; pts = []; M_ = turns * 12; j = 0
for i in range(M_ + 1):
    s = L[-1] * i / M_
    while j < len(L) - 2 and L[j + 1] < s: j += 1
    u = (s - L[j]) / max(1e-9, L[j + 1] - L[j]); c = path[j].lerp(path[j + 1], u)
    tg = (path[min(j + 2, len(path) - 1)] - path[max(j - 1, 0)]).normalized()
    n1 = tg.cross(Vector((0, 0, 1))); n1 = n1.normalized() if n1.length > .1 else Vector((1, 0, 0)); n2 = tg.cross(n1).normalized()
    fade = min(1, i / 14, (M_ - i) / 14); an = 2 * math.pi * i / 12
    pts.append(c + (n1 * math.cos(an) + n2 * math.sin(an)) * .0052 * fade)
tube("cord", pts, .0016, root, white, 6, smooth=80)

finish(a, {
    "02_closeup_keys": dict(direction=(.3, -1, 1.1), box=((-.02, -.07, .03), (.08, .04, .06)), lens=80),
    "03_handset": dict(direction=(-1, -.7, .6), box=((-.11, -.13, 0), (-.02, .1, .09)), lens=75),
}, hero=(-.55, -1, .75))
