"""Dumbbell tower: two notched black plates hold six pairs of hex dumbbells, heavy at the bottom and light at the top."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

a = args()
root = start("dumbbell-rack")
steel = mat("steel_dark", "#4a4d52", .42, metal=.6)
rubber = mat("rubber_black", "#1c1c1e", .7)
chrome = mat("metal_chrome", "#d6d8da", .16, metal=1)
disc = mat("disc_grey", "#4a4d52", .42, metal=.6)
foot = mat("plastic_black", "#1d1e21", .5)
H = 1.12
S = (.150, .140, .130, .118, .106, .094)                  # size of the heads across their flats, bottom to top
ZS = []
z = .165
for i, s in enumerate(S):
    ZS.append(z)
    if i < 5: z += (s + S[i + 1]) / 2 * 1.155 / 1.155 + .030
R = .0142                                                 # handle radius
C, D = .042, .098                                         # half depth of the post, distance of the handles from its middle
def side(sg):
    """Outline of one edge of the plate, going up, with a hook at every dumbbell."""
    p = [(C, .0300)]
    for zc in ZS:
        lo, r = zc - R - .0008, R + .0008
        p += [(C, zc - .055), (D + .012, zc - .036), (D + .026, zc - .020), (D + .026, zc + .014), (D + r + .0008, zc + .014)]
        p += [(D + r * math.cos(t), zc + r * math.sin(t)) for t in [math.radians(-180 * k / 10) for k in range(11)]]
        p += [(D - r - .0008, zc + .014), (C, zc + .030)]
    p.append((C, H))
    return [(sg * y, z) for y, z in p]
outline = side(1) + side(-1)[::-1]
for sx, s in ((-1, "left"), (1, "right")): prism(f"side_plate_{s}", outline, sx * .046 - .003, sx * .046 + .003, root, steel, plane="yz", bevel=.0008, seg=1)
box("base_plate", (.42, .44, .0125), (0, 0, .0237), root, steel, bevel=.003)
for i, (x, y) in enumerate(((-.18, -.19), (.18, -.19), (-.18, .19), (.18, .19))): cyl(f"foot_{i+1}", .020, .0172, (x, y, .0004), root, foot, 20, bev=.002)
box("top_plate", (.30, .27, .008), (0, 0, H + .0042), root, steel, bevel=.003)
for i, z in enumerate((.10, .42, .74, 1.04)):
    cyl(f"spacer_{i+1}", .011, .086, (-.043, 0, z), root, steel, 18, axis="x")
    for sx, s in ((-1, "left"), (1, "right")): cyl(f"bolt_{i+1}_{s}", .012, .006, (sx * .0522 - .003, 0, z), root, chrome, 6, bev=.001, axis="x")
def bell(name, y, z, s):
    k = empty(name, root, (0, y, z))
    prof = [(-.0665, .0125), (-.045, R - .0014), (0, R), (.045, R - .0014), (.0665, .0125)]
    lathe(f"{name}_handle", [(0, -.0660)] + [(r, x) for x, r in prof] + [(0, .0660)], root, chrome, 24, axis="x", parent=k)
    L = s * .62
    for sx, q in ((-1, "left"), (1, "right")):
        r = s / math.sqrt(3); b = .012
        rg = lambda x, f: [Vector((sx * x, r * f * math.cos(math.radians(60 * i)), r * f * math.sin(math.radians(60 * i)))) for i in range(6)]      # flat side down
        loft(f"{name}_head_{q}", [rg(.0560, .80), rg(.0575 + b * .4, .93), rg(.0560 + b * 1.4, 1), rg(.056 + L - b * 1.4, 1), rg(.056 + L - b * .4, .93), rg(.056 + L, .80)], root, rubber, smooth=30, parent=k)
        lathe(f"{name}_disc_{q}", [(0, 0), (s * .30, 0), (s * .29, .0022), (0, .0022)], root, disc, 28, loc=(sx * (.056 + L - .0002), 0, 0), rot=(0, math.radians(90 * sx), 0), parent=k)
for i, (s, z) in enumerate(zip(S, ZS)):
    bell(f"dumbbell_front_{i+1}", -D, z - .002, s); bell(f"dumbbell_back_{i+1}", D, z - .002, s)
finish(a, {
    "02_closeup_hooks": dict(direction=(-.8, -1, .45), box=((-.16, -.2, .60), (.16, .05, 1.0)), lens=70),
    "03_heads": dict(direction=(-1, -.35, .2), box=((-.16, -.2, .05), (.1, .2, .55)), lens=60),
}, hero=(-.7, -1, .4))
