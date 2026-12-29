"""Hotel hairdryer: a white wall unit with a fork that holds the dryer by its handle, and a coiled cord. Back on y = 0, z = 0 is the middle of the wall unit."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("hairdryer")
white = mat("plastic_white", "#f1f1ee", .32, coat=.3)
grey = mat("plastic_grey", "#a9adb0", .45)
dark = mat("plastic_dark", "#2c2e31", .5)
black = mat("plastic_black", "#1b1c1e", .42)
steel = mat("metal_silver", "#cfcfce", .25, metal=1)
glow = mat("light_green", "#5fe08a", .4, emit="#4fe07d", estr=1.5)
X = Vector((1, 0, 0))
# wall unit
def rr(w, h, r, y, z=0): return [Vector((x, y, zz + z)) for x, zz in rounded_rect(w, h, r, 7)]
BW, BH = .104, .176
loft("wall_plate", [rr(BW, BH, .014, 0), rr(BW, BH, .014, -.0040), rr(BW - .003, BH - .003, .0125, -.0052)], root, grey, smooth=40)
loft("wall_unit", [rr(BW - .005, BH - .005, .013, -.0050), rr(BW - .005, BH - .005, .013, -.0300), rr(BW - .008, BH - .008, .0125, -.0350), rr(BW - .018, BH - .018, .011, -.0385), rr(BW - .036, BH - .036, .009, -.0395)], root, white, smooth=50)
# fork: two arms round the handle
CY = -.0900; ZF = .020; G = .0178
arm_o = [(-.034, -.0360), (-.034, CY + .004)] + [(-.034 + .0061 * (1 - math.cos(t)), CY - .012 - .010 * math.sin(t)) for t in (math.pi * i / 8 for i in range(9))]
half = [(-.034, -.0375), (-.034, CY - .016), (-.0325, CY - .0205), (-.0290, CY - .0225), (-.0250, CY - .0215), (-.0215, CY - .0170), (-G - .0012, CY - .010)]
inner = [(-G * math.cos(t), CY + G * math.sin(t)) for t in (math.pi / 2 * i / 8 for i in range(9))]
left = half + inner
fork = left + [(-x, y) for x, y in left[::-1][1:]]
prism("fork", fork, ZF - .009, ZF + .003, root, white, plane="xy", bevel=.0022, seg=3, smooth=45)
# small light on the unit
cyl("light", .0028, -.0014, (.030, -.0388, -.055), root, glow, 20, axis="y")
box("rating_plate", (.040, .0008, .016), (-.012, -.0397, -.055), root, grey, bevel=.0002)
# dryer, lying across the front with its handle down through the fork
D = empty("dryer", root, (0, CY, ZF + .0030))
R = .0350; ZB = R + .0012                                   # barrel axis above the fork
lathe("dryer_barrel", [(0, -.0700), (R - .0060, -.0700), (R - .0015, -.0680), (R, -.0630), (R + .0012, -.0200), (R + .0004, .0150), (R - .0045, .0450), (R - .0095, .0720), (R - .0105, .0800), (R - .0135, .0806), (R - .0135, .0600), (0, .0590)], root, white, 72, loc=(0, 0, ZB), axis="x", parent=D, smooth=40)
lathe("dryer_trim", [(R - .0100, .0775), (R - .0086, .0775), (R - .0086, .0830), (R - .0100, .0840), (R - .0128, .0840), (R - .0128, .0775)], root, steel, 64, loc=(0, 0, ZB), axis="x", parent=D, smooth=40)
# mouth: a grid of bars inside, then a flat nozzle
bm = bmesh.new()
for i in range(-2, 3): bm_box(bm, (.002, .0015, 2 * math.sqrt(max((R - .0140) ** 2 - (i * .0075) ** 2, 0))), (.0640, i * .0075, 0), 0)
for i in range(-2, 3): bm_box(bm, (.002, 2 * math.sqrt(max((R - .0140) ** 2 - (i * .0075) ** 2, 0)), .0015), (.0665, 0, i * .0075), 0)
from_bm("dryer_mouth_grid", bm, root, dark, loc=(0, 0, ZB), parent=D)
def oval(x, w, h, e=2.0, n=48):
    return [Vector((x, math.copysign(abs(math.cos(t)) ** (2 / e), math.cos(t)) * w, math.copysign(abs(math.sin(t)) ** (2 / e), math.sin(t)) * h)) for t in (2 * math.pi * i / n for i in range(n))]
r0 = R - .0130
loft("dryer_nozzle", [oval(.0700, r0 - .0004, r0 - .0004), oval(.0838, r0 - .0006, r0 - .0006), oval(.0842, r0 + .0030, r0 + .0030), oval(.0920, r0 + .0026, r0 + .0010), oval(.1060, .0270, .0125, 2.6), oval(.1210, .0300, .0068, 3.4),
     oval(.1210, .0285, .0052, 3.4), oval(.1060, .0255, .0108, 2.6), oval(.0920, r0 + .0010, r0 - .0008), oval(.0842, r0 - .0020, r0 - .0020), oval(.0700, r0 - .0020, r0 - .0020)], root, black, closed=True, loc=(0, 0, ZB), parent=D, smooth=40)
# air intake at the back: ring, rings of slots
lathe("dryer_intake", [(0, -.0702), (.0265, -.0702), (.0265, -.0722), (.0235, -.0732), (.0225, -.0716), (0, -.0716)], root, dark, 64, loc=(0, 0, ZB), axis="x", parent=D, smooth=40)
bm = bmesh.new()
for r_ in (.0060, .0110, .0160, .0208): bm_lathe(bm, [(r_ - .0009, -.0708), (r_ + .0009, -.0708), (r_ + .0009, -.0734), (r_ - .0009, -.0734), (r_ - .0009, -.0708)], 48, axis="x")
for i in range(6): 
    t = math.pi * i / 6; q = Matrix.Rotation(t, 4, "X"); n0 = len(bm.verts); bm_box(bm, (.0018, .0440, .0014), (-.0722, 0, 0), 0); bm.verts.ensure_lookup_table()
    for v in bm.verts[n0:]: v.co = q @ v.co
from_bm("dryer_intake_grid", bm, root, grey, loc=(0, 0, ZB), parent=D)
# handle, a little bent
def hr(x, z, w, d): return [Vector((x + u, v, z)) for u, v in rounded_rect(w, d, min(w, d) * .46, 7)]
loft("dryer_handle", [hr(-.0040, ZB - .0200, .0400, .0300), hr(-.0030, ZB - .0310, .0370, .0300), hr(-.0010, .0020, .0318, .0290), hr(0, -.0060, .0308, .0285), hr(.0010, -.0400, .0310, .0285), hr(.0004, -.0800, .0300, .0275), hr(-.0010, -.1080, .0280, .0260), hr(-.0012, -.1130, .0240, .0220)], root, white, smooth=60, parent=D)
box("dryer_switch_panel", (.0170, .0020, .0560), (.0008, -.0146, -.0460), root, dark, bevel=.0009, parent=D)
for i, z in enumerate((-.0320, -.0580)):
    box(f"dryer_switch_{i+1}", (.0100, .0050, .0140), (.0008, -.0168, z), root, grey if i else steel, bevel=.0012, parent=D)
    box(f"dryer_switch_{i+1}_grip", (.0080, .0014, .0016), (.0008, -.0198, z), root, dark, bevel=.0003, parent=D)
lathe("cord_relief_handle", [(0, 0), (.0058, 0), (.0052, -.0060), (.0040, -.0180), (0, -.0180)][::-1], root, dark, 24, loc=(-.0012, 0, -.1120), parent=D)
# coiled cord: straight, coiled, straight
zh = ZF + .0030 - .1300
A = [Vector(p) for p in ((-.0012, CY, zh + .006), (-.0010, CY, zh - .020), (.0080, CY + .004, zh - .100), (.0300, CY + .020, zh - .185), (.0540, -.045, zh - .170), (.0520, -.0260, zh - .080), (.0320, -.0200, -.1180), (.0300, -.0200, -.0830))]
P = smooth_path(A, 60); Ls = [0]
for p, q in zip(P, P[1:]): Ls.append(Ls[-1] + (q - p).length)
T = Ls[-1]; turns = 62; out = []; N = turns * 13; j = 0; nrm = Vector((0, 1, 0))
for i in range(N + 1):
    s = T * i / N
    while j < len(Ls) - 2 and Ls[j + 1] < s: j += 1
    p = P[j].lerp(P[j + 1], (s - Ls[j]) / max(Ls[j + 1] - Ls[j], 1e-9)); t = (P[min(j + 3, len(P) - 1)] - P[max(j - 3, 0)]).normalized()
    nrm = (nrm - t * nrm.dot(t)).normalized(); b = t.cross(nrm)
    e = min(1, max(0, (s - .018) / .016), max(0, (T - .014 - s) / .016)); th = 2 * math.pi * turns * i / N
    out.append(p + (nrm * math.cos(th) + b * math.sin(th)) * .0062 * e)
tube("cord", out, .0019, root, dark, 7)
lathe("cord_relief_unit", [(0, 0), (.0062, 0), (.0056, -.0030), (.0042, -.0120), (0, -.0120)][::-1], root, dark, 24, loc=(.0300, -.0200, -.0850))
finish(a, {
    "02_closeup_dryer": dict(direction=(-.6, -1, .4), box=((-.09, -.13, -.02), (.12, -.0, .10)), lens=75),
    "03_from_the_nozzle": dict(direction=(1, -.8, .3), box=((-.06, -.13, -.10), (.13, 0, .10)), lens=70),
}, hero=(-.7, -1, .25), lift=1.2)
