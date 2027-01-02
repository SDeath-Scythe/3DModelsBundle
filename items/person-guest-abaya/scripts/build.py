"""A guest in a long plum abaya with a gold edge, a rose head scarf and a handbag. 1.66 m tall."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from people import *
a = args(); root = start("person-guest-abaya"); SCALE[0] = .945
look = dict(ears=False, skin="#c08a63", hair="#1d1512", eye="#3f2718", jaw=.76, nose=.92, lips=1.15, smile=1.0, lid=1.0, lash=1.6, brow=.0031, brow_z=.1345, lip="#a8484f", gaze=(-4, 0))
B = Body(WOMAN, (0, .01, .93), (0, 1, 0), elbow={-1: (-.235, .060, 1.150), 1: (.240, .020, 1.150)}, wrist={-1: (-.262, -.010, .915), 1: (.176, -.212, 1.175)}, knee={-1: (-.080, .002, .50), 1: (.080, .002, .50)}, ankle={-1: (-.085, .030, .095), 1: (.090, .010, .095)}, bust=.9, arm=.90)
plum, gold, rose, skin = mat("abaya_plum", "#3d2233", .78, normal="linen_n.jpg", nstr=.2, sheen=.3), mat("edge_gold", "#c39a52", .40, .6), mat("scarf_rose", "#c99a94", .78, normal="linen_n.jpg", nstr=.2, sheen=.3), mat("skin", look["skin"], .55); leather, brass, shoe_m, sole = mat("bag_leather", "#a8623a", .45, normal="velvet_n.jpg", nstr=.15, coat=.15), mat("clasp_brass", "#c9a45c", .25, 1), mat("shoe_nude", "#a87e62", .35, coat=.3), mat("sole_dark", "#2a1c12", .7)
H = At(B.T.out((0, .004, .562)), turn(12, 2), 1.05)
ROBE = [(-.890, .012, .245, .195), (-.60, .010, .214, .168), (-.30, .008, .190, .146), (-.05, .008, .176, .130), (.10, .004, .160, .118), (.24, -.002, .158, .114), (.34, .000, .164, .116), (.43, .008, .156, .104), (.485, .016, .122, .082), (.525, .020, .082, .066)]
def body(P):
    q = B.T.to(P); t = np.arctan2(q[:, 1], q[:, 0]); return B.trunk(P, ROBE) + .016 * np.clip((.05 - q[:, 2]) / .8, 0, 1) * (np.sin(t * 8 + 1.1 * np.sin(q[:, 2] * 5)) + .5 * np.sin(t * 15 + 2))
def wide(P, k):
    b, c = np.asarray(B.el[k], float), np.asarray(B.wr[k], float); n = (c - b) / np.linalg.norm(c - b); d = smin(limb(P, B.sh[k], b, .064, .062), limb(P, b, c, .062, .074), .02); d = smax(d, plane(P, c - n * .012, n), .003); return smax(d, -np.maximum(limb(P, b + n * .10, c + n * .03, .050, .069), -plane(P, b + n * .13, n)), .003)
robe = lambda P: melt(.035, body(P), wide(P, -1), wide(P, 1)) + creases(B, P, 3, .010)
skin_of("abaya", robe, (-.40, -.34, .03), (.40, .30, 1.50), .0062, root, plum, 6400, uv=.1)
skin_of("front_edge", patch(body, B.T, [(-.0110, .47), (.0110, .47), (.0110, -.90), (-.0110, -.90)], -.003, .0030), (-.03, -.28, .035), (.03, 0, 1.43), .0040, root, gold, 1200)
for k, n in ((-1, "left"), (1, "right")):
    b, c = np.asarray(B.el[k], float), np.asarray(B.wr[k], float); d_ = (c - b) / np.linalg.norm(c - b); skin_of(f"cuff_edge_{n}", lambda P: smax(np.abs(wide(P, k) - .0015) - .0025, np.abs(plane(P, c - d_ * .034, d_)) - .009, .001), c - .13, c + .13, .0032, root, gold, 500); skin_of(f"sleeve_under_{n}", lambda P: B.sleeve(P, k, .006, .0), np.minimum(b, c) - .08, np.maximum(b, c) + .08, .0045, root, mat("under_sleeve", "#2b1a26", .8), 400)
skin_of("scarf", scarf(look, B, H, 4), B.T.out((-.24, -.23, .24)), B.T.out((.24, .22, .84)), .0042, root, rose, 4600, uv=.12); head(root, H, look, (B.T.out((0, .014, .53)), .050, .046), 4600)
hand(root, "hand_left", hand_at(B.wr[-1], (.02, -.12, -1), (-1, -.15, 0), 1), skin, side=1, size=.92); hand(root, "hand_right", hand_at(B.wr[1], (-.55, -.75, .25), (.3, -.25, 1), 1), skin, side=-1, size=.92, curl=(.45, .5, .55, .6), thumb=(.1, .6)); feet(B, root, shoe_m, sole, "flat", .93)
# the handbag hangs in the crook of her arm
c = V(.222, -.085, .985); A = At(c, turn(78)); w = lambda P: (lambda q: smax(block(q, (0, 0, -.070), (.125 + 0 * .1, .052, .085), .018) + .10 * np.maximum(q[:, 2] + .07, 0) * .6, -q[:, 2] - .16, .004))(A.to(P)); skin_of("bag", w, c - V(.18, .18, .18), c + V(.18, .18, .05), .0045, root, leather, 900, uv=.1)
skin_of("bag_flap", lambda P: smax(np.abs(w(P) - .0015) - .0030, np.maximum(np.maximum(-A.to(P)[:, 2] - .075 - .03 * np.cos(A.to(P)[:, 0] * 12), A.to(P)[:, 1] - .03), 0 - 1), .002), c - V(.18, .18, .15), c + V(.18, .18, .05), .0038, root, leather, 900, uv=.1)
for i, y in enumerate((-.028, .028), 1): bm = bmesh.new(); bm_tube(bm, smooth_path([(-.072, y, .000), (-.068, y, .070), (-.040, y * .9, .150), (0, y * .8, .172), (.040, y * .9, .150), (.068, y, .070), (.072, y, .000)], 6), .0052, 10); pin(root, f"bag_handle_{i}", A, bm, leather, smooth=60)
bm = bmesh.new(); bm_box(bm, (.034, .006, .018), (0, -.0560, -.072), .002); pin(root, "bag_clasp", A, bm, brass)
finish(a, {"02_face": dict(direction=(-.25, -1, .05), box=((-.16, -.16, 1.30), (.16, 0, 1.69)), lens=85), "03_handbag": dict(direction=(.7, -1, .25), box=((.05, -.25, .75), (.35, .1, 1.2)), lens=70)}, hero=(.45, -1, .12))
