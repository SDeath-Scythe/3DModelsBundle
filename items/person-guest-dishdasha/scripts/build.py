"""A guest in a white dishdasha and an embroidered cap, hands behind his back. 1.74 m tall with the cap."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from people import *
a = args(); root = start("person-guest-dishdasha"); SCALE[0] = .985
look = dict(skin="#a8714b", hair="#4a4644", brow_color="#2b2523", eye="#3b2417", jaw=1.08, nose=1.18, lips=.9, smile=.7, lid=.86, brow=.0044, brow_z=.1322, lines=.35, lip="#94564a", blush=.6)
B = Body(MAN, (0, .01, .93), (0, 1, 0), elbow={-1: (-.285, .110, 1.140), 1: (.285, .110, 1.140)}, wrist={-1: (-.075, .222, 1.010), 1: (.070, .255, 1.030)}, knee={-1: (-.095, .002, .50), 1: (.095, .002, .50)}, ankle={-1: (-.100, .035, .095), 1: (.105, .020, .095)})
white, trim, skin, strap, sole = mat("dishdasha_white", "#f6f3ec", .74, normal="linen_n.jpg", nstr=.12, sheen=.1), mat("trim_cream", "#d9cdb4", .7), mat("skin", look["skin"], .55), mat("sandal_brown", "#5a3a24", .5), mat("sole_dark", "#2a1c12", .7); H = At(B.T.out((0, .004, .562)), turn(-10, 2), 1.03)
ROBE = [(-.875, .012, .215, .165), (-.60, .010, .198, .150), (-.30, .008, .186, .140), (-.05, .006, .180, .133), (.08, .000, .172, .128), (.24, -.006, .180, .128), (.35, -.002, .196, .134), (.43, .006, .190, .120), (.485, .014, .150, .094), (.525, .018, .096, .074), (.550, .019, .068, .063)]
def robe(P):
    q = B.T.to(P); t = np.arctan2(q[:, 1], q[:, 0]); d = rings(q, ROBE) + .011 * np.clip((.0 - q[:, 2]) / .8, 0, 1) * (np.sin(t * 7 + .9 * np.sin(q[:, 2] * 5)) + .5 * np.sin(t * 13 + 2)); return melt(.035, d, B.sleeve(P, -1, .020, .03, 1.5), B.sleeve(P, 1, .020, .03, 1.5)) + creases(B, P, 3, .010)
skin_of("dishdasha", robe, (-.37, -.24, .05), (.37, .33, 1.50), .0062, root, white, 6200, uv=.1)
base = lambda P: robe(P); skin_of("neck_trim", lambda P: smax(np.abs(limb(P, B.T.out((0, .016, .520)), B.T.out((0, .017, .556)), .068, .064)) - .0035, np.abs(B.T.to(P)[:, 2] - .542) - .0075, .002), B.T.out((-.1, -.1, .5)), B.T.out((.1, .12, .6)), .0026, root, trim, 500)
skin_of("front_trim", patch(base, B.T, [(-.0070, .530), (.0070, .530), (.0070, .360), (0, .345), (-.0070, .360)], -.002, .0035), B.T.out((-.03, -.2, .33)), B.T.out((.03, 0, .55)), .0022, root, trim, 300)
bm = bmesh.new(); bm_lathe(bm, [(0, .012), (.0025, .006), (.0040, -.020), (.0075, -.070), (.0085, -.095), (0, -.095)], 12); pin(root, "tassel", (lambda q: At(q.out((.004, -.0085, .0)), q.M))(onto(base, B.T, .028, .440)), bm, trim, smooth=50)
head(root, H, look, (B.T.out((0, .016, .53)), .058, .052), 5000); bd = beard(look, .0070); skin_of("beard", lambda P: bd(H.to(P)), H.o - .11, H.o + V(.11, .11, .16), .0022, root, streaks("#57504c", "hair_grey"), 2400, uv=.05)
hair = short_hair(look, .007, .006, side=.108); skin_of("hair", lambda P: smax(hair(H.to(P)), H.to(P)[:, 2] - .180, .002), H.o - .13, H.o + V(.13, .15, .24), .0030, root, streaks("#57504c", "hair_grey"), 1300, uv=.05)
# the cap: stitched stars and arches of our own
n = 512; y, x = np.mgrid[0:n // 2, 0:n]; u, v = x / n * 12, (y + .5) / (n // 2); C = np.ones((n // 2, n, 3)) * hx("#f3eee2"); cu = np.abs(u % 1 - .5)
def ink(c, m): C[m] = hx(c)
ink("#3f6f86", np.abs(np.hypot(cu * 1.25, (v - .78) * 1.05) - .42) < .035); ink("#b98a3e", np.abs(np.hypot(cu * 1.25, (v - .78) * 1.05) - .30) < .025); ink("#9a3f34", (np.abs(cu) + np.abs(v - .52) * .8) < .10); ink("#3f6f86", np.abs((np.abs((u + .5) % 1 - .5) + np.abs(v - .30) * .9) - .16) < .03); ink("#b98a3e", (np.abs(v - .93) < .025) | (np.abs(v - .07) < .025)); C *= (.93 + .07 * np.sin(x * 1.6) * np.sin(y * 1.6))[..., None]
cap, top = painted("cap_stitched", C, .85), mat("cap_cream", "#ece5d5", .85, normal="linen_n.jpg", nstr=.3); A = At(H.out((0, .010, .178)), H.M @ turn(0, -7), H.k); N = 56; bm = bmesh.new(); lay = bm.loops.layers.uv.new("UVMap"); rows = [(0, .0845, .1000), (.0015, .0858, .1013), (.060, .0820, .0970), (.066, .0790, .0940)]; vs = [[bm.verts.new(A.out((rx * math.cos(2 * math.pi * i / N), ry * math.sin(2 * math.pi * i / N), z)) * SCALE[0]) for i in range(N)] for z, rx, ry in rows]
for j in range(3):
    for i in range(N):
        f = bm.faces.new((vs[j][i], vs[j][(i + 1) % N], vs[j + 1][(i + 1) % N], vs[j + 1][i]))
        for l, (ii, jj) in zip(f.loops, ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))): l[lay].uv = (ii / N, 1 - (rows[jj][0] / .066))
from_bm("cap_side", bm, root, cap, smooth=50, keep_uv=True); bm = bmesh.new(); bm_lathe(bm, [(0, .070), (.045, .069), (.072, .066), (.0800, .062), (.0780, .058), (0, .058)], N); [setattr(q, "co", Vector((q.co.x * .99, q.co.y * 1.175, q.co.z)) * H.k) for q in bm.verts]; pin(root, "cap_top", At(A.o, A.M), bm, top, smooth=50)
hand(root, "hand_left", hand_at(V(-.070, .226, 1.008), (1, .22, -.35), (.1, 1, .1), 1), skin, side=-1, curl=(.25, .3, .35, .4)); hand(root, "hand_right", hand_at(V(.064, .262, 1.028), (-1, .16, -.35), (-.1, 1, .1), 1), skin, side=1, curl=(.25, .3, .35, .4))
for k, nm in ((-1, "left"), (1, "right")):
    an = B.an[k]; F = At((an[0], an[1], 0), turn(k * 8)); ft = lambda P: (lambda q: smax(melt(.022, egg(q, (0, -.115, .030), (.0400, .0820, .0210)), egg(q, (0, -.040, .045), (.0330, .0720, .0330)), egg(q, (0, .010, .045), (.0310, .0400, .0400)), limb(q, (0, .006, .05), (0, .006, .13), .033, .036)) + .0035 * np.exp(-((q[:, 0] - k * np.array(0)) * 0) ** 2) * (np.abs(np.sin(q[:, 0] * 205)) < .25) * (q[:, 1] < -.150), .012 - q[:, 2], .002))(F.to(P))
    lo, hi = F.o + V(-.12, -.24, -.02), F.o + V(.12, .12, .16); skin_of(f"foot_{nm}", ft, lo, hi, .0032, root, skin, 700); skin_of(f"sandal_{nm}", lambda P: smax(np.abs(ft(P) - .0028) - .0028, np.abs(F.to(P)[:, 1] + .100 + .5 * np.abs(F.to(P)[:, 0])) - .020, .002), lo + V(0, 0, .03), hi, .0030, root, strap, 500)
    bm = bmesh.new(); bm_prism(bm, [(x * .050 * (1 if y_ < 0 else .86), y_) for x, y_ in [(math.cos(t), -.055 + .150 * math.sin(t)) for t in [2 * math.pi * i / 40 for i in range(40)]]], 0, .0125, plane="xy"); pin(root, f"sandal_sole_{nm}", F, bm, sole)
finish(a, {"02_face": dict(direction=(-.35, -1, .05), box=((-.16, -.16, 1.40), (.16, 0, 1.77)), lens=85), "03_back": dict(direction=(.35, 1, .2), box=((-.3, -.1, .85), (.3, .3, 1.35)), lens=70)}, hero=(-.45, -1, .12))
