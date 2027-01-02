"""A receptionist who waits with folded hands: dark blue suit, cream head scarf, a name badge. 1.68 m tall."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from people import *
a = args(); root = start("person-receptionist"); SCALE[0] = .955
look = dict(ears=False, skin="#d3a07a", hair="#2a1c15", eye="#4a2f1c", jaw=.74, nose=.86, lips=1.12, smile=.85, lid=.98, lash=1.5, brow=.0027, brow_z=.1345, lip="#b4595a", gaze=(0, 2))
B = Body(WOMAN, (0, .01, .93), (0, 1, 0), elbow={-1: (-.222, .045, 1.150), 1: (.222, .045, 1.150)}, wrist={-1: (-.066, -.168, 1.060), 1: (.062, -.196, 1.078)}, knee={-1: (-.080, .002, .50), 1: (.080, .002, .50)}, ankle={-1: (-.082, .030, .095), 1: (.082, .030, .095)}, bust=1.0, arm=.88, leg=.92)
suit, white, cream = mat("suit_blue", "#22304a", .82, normal="weave_n.jpg", nstr=.25, sheen=.15), mat("shirt_white", "#f3efe8", .75), mat("scarf_cream", "#dcc9ae", .78, normal="linen_n.jpg", nstr=.2, sheen=.25)
skin, brass, dark, shoe_m, sole = mat("skin", look["skin"], .55), mat("badge_brass", "#c9a45c", .28, 1), mat("button_dark", "#141b2b", .35), mat("shoe_black", "#17161a", .30, coat=.4), mat("sole_dark", "#0e0d0f", .7)
H = At(B.T.out((0, .004, .562)), turn(0, 3), 1.05)
JACKET = [(-.150, .006, .186, .128), (-.06, .008, .184, .130), (.05, .006, .166, .118), (.15, -.002, .139, .100), (.24, -.004, .148, .106), (.34, .000, .160, .111), (.43, .008, .157, .102), (.485, .016, .122, .082), (.520, .020, .084, .068)]
def body(P): return B.trunk(P, JACKET)
def jacket(P):
    d = melt(.030, body(P), B.sleeve(P, -1, .010, .03), B.sleeve(P, 1, .010, .03)) + creases(B, P, 3, .007); q = B.T.to(P); v = np.maximum(np.abs(q[:, 0]) - (q[:, 2] - .215) * .30, q[:, 1]) * .95
    hem = np.maximum(np.abs(q[:, 0]) - (-.085 - q[:, 2]) * .35, q[:, 1]); return smax(smax(d, -v, .003), -hem, .003)
lo, hi = B.box(.09); skin_of("jacket", jacket, lo, hi, .0055, root, suit, 5200, uv=.06)
skin_of("blouse", lambda P: smax(B.trunk(P), .16 - B.T.to(P)[:, 2], .004), *B.box(.03, arms=False), .006, root, white, 700)
small = (B.T.out((-.16, -.20, .05)) - .02, B.T.out((.16, .06, .54)) + .02); LAP = [(.004, .205), (.050, .345), (.088, .375), (.072, .405), (.100, .428), (.066, .500), (.040, .470), (.018, .300)]
skin_of("lapels", patch(body, B.T, LAP, -.002, .0052, mirror=True), *small, .0030, root, suit, 1300, uv=.06)
legs = lambda P: smin(B.legs(P, .010, .8), smax(B.trunk(P) - .008, B.T.to(P)[:, 2] + .02, .01), .03) + creases(B, P, 5, .006, True)
skin_of("trousers", legs, (-.24, -.22, .05), (.24, .24, 1.0), .0060, root, suit, 2200, uv=.06)
skin_of("scarf", scarf(look, B, H), B.T.out((-.23, -.22, .26)), B.T.out((.23, .22, .84)), .0042, root, cream, 4600, uv=.12)
head(root, H, look, (B.T.out((0, .014, .53)), .050, .046), 4600)
hand(root, "hand_left", hand_at((-.060, -.176, 1.058), (1, -.16, -.36), (-.1, -1, .25), 1), skin, side=1, size=.92, curl=(.10, .12, .16, .22), thumb=(.1, .3), spread=.02)
hand(root, "hand_right", hand_at((.056, -.206, 1.074), (-1, -.10, -.36), (.1, -1, .25), -1), skin, side=-1, size=.92, curl=(.10, .12, .16, .22), thumb=(.1, .3), spread=.02)
for k, n in ((-1, "left"), (1, "right")): skin_of(f"cuff_{n}", lambda P: B.sleeve(P, k, .004, -.03), np.asarray(B.wr[k]) - .07, np.asarray(B.wr[k]) + .07, .0035, root, white, 300); shoe(root, f"shoe_{n}", (k * .082, .030, 0), k * 7, shoe_m, sole, "flat", .93)
buttons(root, "button", body, B.T, [(.006, .175), (.006, .095)], dark, .0085)
A = onto(body, B.T, .098, .340); bm = bmesh.new(); bm_box(bm, (.058, .004, .018), (0, -.006, 0), .0015); pin(root, "badge", A, bm, brass)
finish(a, {"02_face": dict(direction=(-.35, -1, .05), box=((-.16, -.16, 1.32), (.16, 0, 1.70)), lens=85), "03_hands": dict(direction=(-.5, -1, .35), box=((-.16, -.25, .90), (.16, 0, 1.15)), lens=80)}, hero=(-.45, -1, .12))
