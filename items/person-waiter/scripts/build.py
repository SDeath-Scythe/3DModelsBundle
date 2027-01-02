"""A waiter with a tray of drinks: white shirt, black waistcoat and bow tie, long grey apron. 1.78 m tall."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from people import *
a = args(); root = start("person-waiter"); SCALE[0] = 1.02
look = dict(skin="#b57f58", hair="#15100e", eye="#3b2417", jaw=1.10, nose=1.10, lips=.95, smile=.8, lid=.95, brow=.0042, brow_z=.1325, beard_shade=.30, lip="#9c5a4c")
B = Body(MAN, (0, .01, .93), (0, 0, 0), elbow={-1: (-.262, .050, 1.130), 1: (.262, .010, 1.150)}, wrist={-1: (-.285, -.020, .890), 1: (.300, -.222, 1.205)}, knee={-1: (-.095, .002, .50), 1: (.100, -.010, .50)}, ankle={-1: (-.105, .035, .095), 1: (.115, .010, .095)})
white, vest, grey, black = mat("shirt_white", "#f4f1ea", .72, normal="linen_n.jpg", nstr=.15), mat("waistcoat_black", "#1b1b20", .80, normal="weave_n.jpg", nstr=.25, sheen=.1), mat("apron_grey", "#4b4f56", .85, normal="linen_n.jpg", nstr=.35), mat("trousers_black", "#17171b", .85)
skin, shoe_m, sole, silver = mat("skin", look["skin"], .55), mat("shoe_black", "#141316", .28, coat=.4), mat("sole_dark", "#0e0d0f", .7), mat("tray_steel", "#d6d8da", .22, 1); H = At(B.T.out((0, .004, .562)), turn(8, 4), 1.03)
shirt = lambda P: melt(.030, B.trunk(P) - .006, B.sleeve(P, -1, .014, .02), B.sleeve(P, 1, .014, .02)) + creases(B, P, 3, .009); skin_of("shirt", lambda P: smax(shirt(P), -.02 - B.T.to(P)[:, 2], .004), *B.box(.09), .0055, root, white, 4200, uv=.1)
VEST = [(-.060, .002, .182, .132), (.03, .000, .172, .124), (.12, -.004, .163, .118), (.24, -.006, .178, .126), (.35, -.002, .197, .134), (.43, .006, .186, .121), (.485, .014, .146, .096), (.525, .018, .100, .080)]
vbody = lambda P: np.minimum(B.trunk(P, VEST), shirt(P) - .006 + .5 * np.maximum(.33 - B.T.to(P)[:, 2], 0))
def waistcoat(P):
    q = B.T.to(P); x, z = np.abs(q[:, 0]), q[:, 2]; v = np.maximum(x - (z - .245) * .34, q[:, 1]); arm = np.hypot((x - .205) / .080, (z - .415) / .120) - 1; hem = np.maximum(x - (-.01 - z) * .7, q[:, 1]); return smax(smax(smax(vbody(P), -v * .94, .003), -arm * .08, .004), np.maximum(-hem, -.045 - z), .003)
skin_of("waistcoat", waistcoat, (-.24, -.18, .84), (.24, .2, 1.50), .0045, root, vest, 2400, uv=.06); buttons(root, "button", vbody, B.T, [(0, .222 - .052 * i) for i in range(4)], black, .0062)
trousers(B, root, black); base = lambda P: smin(B.legs(P, .014, .8), B.trunk(P, VEST) - .004, .05)
hull = [(-.60, -.02, .190, .125), (-.30, -.012, .196, .135), (-.08, .000, .192, .139), (.04, .000, .181, .133), (.10, -.002, .176, .128)]
def apron(P):
    q = B.T.to(P); d = rings(q, hull) + .006 * np.sin(q[:, 0] * 62 + 1.5 * np.sin(q[:, 2] * 7)) * np.clip((.02 - q[:, 2]) / .3, 0, 1); return smax(smax(np.abs(d) - .0024, q[:, 1] - .045, .002), np.maximum(-.56 - q[:, 2], q[:, 2] - .060), .002)
skin_of("apron", apron, (-.25, -.20, .34), (.25, .1, 1.02), .0035, root, grey, 2600, uv=.12); skin_of("apron_band", lambda P: smax(np.abs(rings(B.T.to(P), hull) - .003) - .0028, np.abs(B.T.to(P)[:, 2] - .050) - .019, .002), (-.24, -.2, .93), (.24, .2, 1.03), .004, root, grey, 800, uv=.12)
collar(root, H, B, white, .061)
bm = bmesh.new(); A = At(B.T.out((0, -.066, .520)), turn(0, 10))
for s in (-1, 1): bm_loft = [(s * .004, .008, .006), (s * .020, .0135, .008), (s * .044, .0190, .006), (s * .047, .0175, .003)]; rs = [[bm.verts.new((x, -.006 + r * math.cos(t), h * math.sin(t))) for t in [2 * math.pi * i / 12 for i in range(12)]] for x, h, r in bm_loft]; [bm.faces.new((p[i], p[(i + 1) % 12], q[(i + 1) % 12], q[i])) for p, q in zip(rs, rs[1:]) for i in range(12)]; bm.faces.new(rs[0]); bm.faces.new(rs[-1])
bm_box(bm, (.014, .016, .017), (0, -.008, 0), .004); pin(root, "bow_tie", A, bm, vest, smooth=50)
head(root, H, look, (B.T.out((0, .016, .53)), .057, .052), 5000); hair = short_hair(look, .024, .006); skin_of("hair", lambda P: hair(H.to(P)), H.o - .13, H.o + V(.13, .15, .28), .0030, root, streaks(look["hair"], "hair_black"), 2600, uv=.05)
hand(root, "hand_left", hand_at(B.wr[-1], (-.05, -.10, -1), (-1, -.15, 0), -1), skin, side=1, curl=(.18, .24, .30, .36)); hand(root, "hand_right", hand_at(V(.300, -.226, 1.1985), (-.05, -1, .0), (0, .1, -1), 1), skin, side=-1, curl=(.0, .0, .0, .0), thumb=(.5, -.2), spread=.22)
feet(B, root, shoe_m, sole, size=1.03); c = (.296, -.330, 1.2260)
bm = bmesh.new(); bm_lathe(bm, [(0, 0), (.160, 0), (.168, .003), (.176, .013), (.179, .0135), (.177, .0155), (.172, .0150), (.163, .0050), (0, .0032)], 56); pin(root, "tray", At(c), bm, silver, smooth=40)
glass, tea, juice = mat("glass_clear", "#eef4f4", .04, alpha=.28), mat("drink_lemon", "#e6c65a", .15, coat=.5), mat("drink_berry", "#b23a4a", .15, coat=.5)
for i, (x, y, d) in enumerate(((-.060, -.030, tea), (.050, -.060, juice), (.010, .060, tea)), 1):
    A = At(V(*c) + V(x, y, .0034)); bm = bmesh.new(); bm_lathe(bm, [(0, 0), (.026, 0), (.028, .003), (.0335, .118), (.0322, .118), (.0268, .008), (0, .008)], 24); pin(root, f"glass_{i}", A, bm, glass, smooth=40); bm = bmesh.new(); bm_lathe(bm, [(0, .0085), (.0262, .0085), (.0308, .094), (0, .094)], 20); pin(root, f"drink_{i}", A, bm, d, smooth=40)
finish(a, {"02_face": dict(direction=(-.4, -1, .05), box=((-.16, -.16, 1.46), (.16, 0, 1.80)), lens=85), "03_tray": dict(direction=(.5, -1, .4), box=((.1, -.5, 1.1), (.48, -.1, 1.42)), lens=70)}, hero=(.45, -1, .12))
