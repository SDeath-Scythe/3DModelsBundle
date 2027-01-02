"""A guest who has just arrived: camel coat, cream jumper, jeans, hair in a low bun. Her hand is ready for a suitcase handle 1.00 m high. 1.70 m tall."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from people import *
a = args(); root = start("person-guest-arriving"); SCALE[0] = .970
look = dict(skin="#e2b08c", hair="#4a2c1b", eye="#50633f", jaw=.74, nose=.88, lips=1.05, smile=.9, lid=1.0, lash=1.4, brow=.0028, brow_z=.1345, lip="#b86462", gaze=(3, 0))
B = Body(WOMAN, (0, .01, .93), (0, 1, 0), elbow={-1: (-.225, .055, 1.150), 1: (.232, .100, 1.165)}, wrist={-1: (-.250, -.030, .920), 1: (.285, .060, 1.005 + .06)}, knee={-1: (-.080, -.040, .50), 1: (.085, .030, .50)}, ankle={-1: (-.085, -.060, .095), 1: (.090, .110, .100)}, bust=.95, arm=.88, leg=.90)
camel, cream, denim = mat("coat_camel", "#b88a5a", .85, normal="weave_n.jpg", nstr=.2, sheen=.35), mat("jumper_cream", "#efe6d6", .9, normal="linen_n.jpg", nstr=.5, sheen=.3), mat("jeans_blue", "#3b5273", .85, normal="weave_n.jpg", nstr=.35); skin, shoe_m, sole, horn = mat("skin", look["skin"], .55), mat("shoe_white", "#eeeae2", .45), mat("sole_white", "#dcd6ca", .6), mat("button_horn", "#4e3322", .35)
H = At(B.T.out((0, .004, .562)), turn(8, 2), 1.05); COAT = [(-.480, .020, .232, .178), (-.25, .016, .208, .158), (-.05, .012, .190, .142), (.10, .004, .168, .124), (.24, -.002, .166, .120), (.34, .000, .174, .122), (.43, .008, .164, .108), (.485, .016, .126, .086), (.520, .020, .086, .070)]
body = lambda P: B.trunk(P, COAT) - .007
def coat(P):
    q = B.T.to(P); t = np.arctan2(q[:, 1], q[:, 0]); d = melt(.030, body(P) + .006 * np.clip((.1 - q[:, 2]) / .5, 0, 1) * np.sin(t * 7), B.sleeve(P, -1, .016, .03), B.sleeve(P, 1, .016, .03)) + creases(B, P, 3, .009); x, z = np.abs(q[:, 0]), q[:, 2]; gap = np.interp(z, [-.50, -.1, .2, .40, .50], [.085, .050, .045, .060, .060]); return smax(d, -np.maximum(x - gap, q[:, 1] + .02) * .95, .004)
skin_of("coat", coat, (-.40, -.28, .42), (.44, .32, 1.50), .0060, root, camel, 6200, uv=.07); LAP = [(.046, -.05), (.072, .20), (.104, .330), (.084, .365), (.106, .392), (.074, .490), (.050, .480), (.052, .20)]
skin_of("lapels", patch(body, B.T, LAP, -.002, .0075, mirror=True), B.T.out((-.15, -.22, -.10)), B.T.out((.15, .05, .53)), .0035, root, camel, 1500, uv=.07)
skin_of("jumper", lambda P: smax(smax(B.trunk(P) + .002 + .4 * creases(B, P, 9, .008), np.abs(B.T.to(P)[:, 0]) - .125, .01), -.06 - B.T.to(P)[:, 2], .01), *B.box(.03, arms=False), .006, root, cream, 1600, uv=.1); skin_of("jumper_neck", lambda P: smax(np.abs(limb(P, B.T.out((0, .014, .50)), B.T.out((0, .010, .58)), .062, .056)) - .0065, np.abs(B.T.to(P)[:, 2] - .540) - .026, .005), B.T.out((-.1, -.1, .48)), B.T.out((.1, .12, .62)), .0032, root, cream, 800, uv=.1)
trousers(B, root, denim, .004, .15, tris=2400, lo=(-.26, -.24, .04), hi=(.26, .30, 1.02)); head(root, H, look, (B.T.out((0, .014, .53)), .048, .046), 4800)
hr = short_hair(look, .024, .013, part=-.9, line=.190, side=.098); bun = V(0, .118, .100); skin_of("hair", lambda P: (lambda p: melt(.012, smax(hr(p), -np.maximum(p[:, 1] + .036, p[:, 2] - .140), .008), limb(np.stack([np.abs(p[:, 0]), p[:, 1], p[:, 2]], 1), (.0735, -.050, .155), (.0790, -.030, .066), .0085, .0035), egg(p, bun, (.042, .036, .038)) + .0022 * np.sin(np.arctan2(p[:, 0], p[:, 2] - .1) * 3 + np.hypot(p[:, 0], p[:, 2] - .1) * 190)))(H.to(P)), H.out((-.12, -.13, 0)) - .02, H.out((.12, .18, .27)) + .02, .0030, root, streaks(look["hair"], "hair_brown"), 3200, uv=.05)
hand(root, "hand_left", hand_at(B.wr[-1], (.02, -.16, -1), (-1, -.15, 0), 1), skin, side=1, size=.92); hand(root, "hand_right", hand_at(B.wr[1], (.10, .0, -1), (1, .0, .1), 1), skin, side=-1, size=.92, curl=(.75, .8, .85, .9), thumb=(.0, .9)); feet(B, root, shoe_m, sole, "shoe", .93, yaw=4)
gold = mat("earring_gold", "#cfa44f", .22, 1)
for s, n in ((-1, "left"), (1, "right")): bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=.0055); pin(root, f"earring_{n}", At(H.out((s * .0835, .006, .082))), bm, gold, smooth=80)
buttons(root, "button", body, B.T, [(.068, .10), (.066, -.02)], horn, .0095)
finish(a, {"02_face": dict(direction=(-.35, -1, .05), box=((-.16, -.16, 1.34), (.16, 0, 1.73)), lens=85), "03_side": dict(direction=(1, -.35, .1), lens=70)}, hero=(.45, -1, .12))
