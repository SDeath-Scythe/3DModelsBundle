"""A bar blender with a black base, a dial and a button, a clear jug with a handle and four steel blades, and a soft lid."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("blender")
k, rb, s = mat("body_black", "#232325", .35), mat("rubber_black", "#1d1d1d", .85), steel(); g = sheer(.10); ink, dk, red = mat("print_white", "#f2f2ee", .6), mat("print_dark", "#2a2a2b", .6), mat("button_red", "#8a2f2a", .5); V = Vector
def sq(w, r, z, n=6):
    """A square with round corners; its front edge has extra points, so that it can bend out into a lip."""
    R = rounded_rect(w, w, r, n); O = []
    for p, q in zip(R, R[1:] + R[:1]): O += [(*p, z)] + ([(p[0] + (q[0] - p[0]) * i / 12, p[1], z) for i in range(1, 12)] if abs(p[1] - q[1]) < 1e-6 and p[1] < 0 and abs(p[0] - q[0]) > .02 else [])
    return O
loft("base", [sq(.196, .030, .008), sq(.204, .032, .012), sq(.204, .032, .030), sq(.196, .034, .100), sq(.160, .036, .160), sq(.136, .036, .176), sq(.128, .034, .180)], root, k, smooth=35)
bm = bmesh.new(); [bm_cyl(bm, .014, .011, .0078, 16, (x, y, 0)) for x in (-.07, .07) for y in (-.07, .07)]; from_bm("feet", bm, root, rb, smooth=30)
loft("coupling", [sq(.100, .030, .1802), sq(.100, .030, .188), sq(.094, .030, .192)], root, rb, smooth=35); cyl("coupling_gear", .016, .008, (0, 0, .1922), root, s, 12)
tilt = .114; P0 = V((0, -.1005, .066)); F = empty("dial", root, P0)
rod("dial_ring", .0330, .0080, (0, -.1005, .066), root, s, 48, bev=.001, axis="y")
b = lathe("dial_knob", [(0, 0), (.0230, 0), (.0230, .004), (.0205, .020), (.0180, .022), (0, .022)], root, rb, 36, parent=F, smooth=35); aim(b, (0, -.0042, 0), (0, -1, 0)); box("dial_mark", (.0022, .0010, .013), (0, -.0265, .0100), root, ink, bevel=.0002, parent=F)
for i, x in enumerate((-.062, .062)): rod(f"button_{i+1}", .0100, .0120, (x, -.1000, .066), root, s if i else red, 24, bev=.001, axis="y")
J = empty("jug", root, (0, 0, .1926)); q = .0004
loft("jug_collar", [sq(.118, .034, .0006), sq(.122, .035, .004), sq(.122, .035, .026), sq(.118, .034, .030)], root, k, smooth=35, parent=J)
O = [sq(.112, .034, .0304), sq(.116, .034, .060), sq(.140, .034, .240), sq(.143, .034, .246), sq(.143, .034, .252)]; I = [sq(.137, .031, .252), sq(.134, .031, .240), sq(.110, .031, .060), sq(.104, .030, .038)]
def lip(R, a_): return [(x, y - a_ * max(0, 1 - abs(x) / .028) * (1 if y < -.05 else 0), z) for x, y, z in R]
for i in (3, 4): O[i] = lip(O[i], .014)
I[0] = lip(I[0], .014); loft("jug_glass", O + I, root, g, smooth=40, parent=J)
for x, z in ((.0690, .222), (.0598, .086)): box(f"handle_plate_{'high' if z > .1 else 'low'}", (.0044, .024, .030), (x + .0016, 0, z), root, k, bevel=.0012, parent=J)
H = smooth_path([(.0715, 0, .222), (.092, 0, .226), (.110, 0, .208), (.108, 0, .150), (.096, 0, .100), (.078, 0, .085), (.0622, 0, .086)], 4); tube("jug_handle", H, .0095, root, k, 14, parent=J)
cyl("blade_post", .0085, .016, (0, 0, .0382), root, s, 20, parent=J); cyl("blade_nut", .0070, .0060, (0, 0, .0592), root, s, 6, parent=J)
for i in range(4):
    t = math.pi / 2 * i + .4; d = V((math.cos(t), math.sin(t), 0)); w = V((-d.y, d.x, 0)); up = 1 if i % 2 else -.45; bm = bmesh.new(); R = []
    for l, h_, wd in ((.004, 0, .0060), (.016, 0, .0060), (.034, .012 * up, .0050), (.040, .018 * up, .0012)):
        c = d * l + V((0, 0, .0545 + .0012 * (i % 2) + h_)); R.append([bm.verts.new(c + w * a_ * wd + V((0, 0, b_ * .0005))) for a_, b_ in ((-1, -1), (1, -1), (1, 1), (-1, 1))])
    for u, v in zip(R, R[1:]): [bm.faces.new((u[j], u[(j + 1) % 4], v[(j + 1) % 4], v[j])) for j in range(4)]
    bm.faces.new(R[0]); bm.faces.new(R[-1]); from_bm(f"blade_{i+1}", bm, root, s, smooth=30, parent=J)
for i in range(6):
    z = .085 + .024 * i; y = -(.116 + .024 * (z - .060) / .180) / 2 - .0006; box(f"scale_{i+1}", (.024 if i % 2 else .014, .0006, .0020), (-.014 if i % 2 else -.019, y, z), root, dk, bevel=0, parent=J)
    if i % 2: solid(f"scale_number_{i+1}", str((i + 1) * 200), .0130, .0006, root, dk, (.020, y, z)).parent = J
loft("lid", [sq(.1330, .030, .2420), sq(.1335, .030, .2522)], root, rb, smooth=35, parent=J); loft("lid_top", [sq(.152, .038, .2524), sq(.154, .039, .256), sq(.154, .039, .264), sq(.146, .037, .268)], root, rb, smooth=35, parent=J)
lathe("lid_cap", [(0, .2682), (.026, .2682), (.028, .270), (.028, .282), (.025, .285), (0, .285)], root, g, 32, parent=J)
finish(a, {"02_closeup_dial": dict(direction=(-.4, -1, .25), box=((-.1, -.13, 0), (.1, 0, .18)), lens=65),
           "03_closeup_jug": dict(direction=(-.4, -1, .5), box=((-.08, -.08, .2), (.12, .08, .48)), lens=60)}, hero=(-.5, -1, .28))
