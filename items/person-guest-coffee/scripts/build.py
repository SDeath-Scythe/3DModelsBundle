"""A guest at a table with her cup: terracotta dress, long dark hair. Made for a seat 0.45 m and a table 0.75 m high; the middle of the seat is the origin."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from people import *
a = args(); root = start("person-guest-coffee"); SCALE[0] = .97
look = dict(skin="#b97f5a", hair="#1b1210", eye="#3b2417", jaw=.74, nose=.90, lips=1.15, smile=1.0, lid=.98, lash=1.5, brow=.0030, brow_z=.1345, lip="#a14a48", gaze=(-3, 4))
B = Body(WOMAN, (0, .070, .560), (0, 2, 0), elbow={-1: (-.235, -.080, .800), 1: (.215, -.100, .815)}, wrist={-1: (-.085, -.300, .800), 1: (.055, -.300, .985)}, knee={-1: (-.085, -.360, .530), 1: (.085, -.360, .530)}, ankle={-1: (-.075, -.300, .095), 1: (.085, -.330, .095)}, bust=1.0, arm=.86, leg=.92)
terra, skin, shoe_m, sole, gold, china, cof = mat("dress_terracotta", "#b2583d", .80, normal="linen_n.jpg", nstr=.25, sheen=.25), mat("skin", look["skin"], .55), mat("shoe_sand", "#c7a27c", .4, coat=.2), mat("sole_dark", "#2a1c12", .7), mat("earring_gold", "#cfa44f", .22, 1), mat("china_white", "#f6f3ee", .15, coat=.6), mat("coffee", "#3a2114", .15, coat=.5)
H = At(B.T.out((0, .002, .562)), turn(-14, 4), 1.05); q0 = B.T
def skirt(P):
    r = None
    for k in (-1, 1): h, n = B.hj[k] + V(0, 0, -.005), np.asarray(B.kn[k], float); r = limb(P, h, n + V(0, .01, 0), .100, .078) if r is None else smin(r, limb(P, h, n + V(0, .01, 0), .100, .078), .06)
    m_, e_ = V(0, -.345, .455), V(0, -.345, .270); d = limb(P, m_, e_, .148, .165, ((0, 1, 0), .55)); d = smax(d, .270 - P[:, 2], .006); d = smin(r, d + .009 * np.sin(np.arctan2(P[:, 1] + .33, P[:, 0]) * 9) * np.clip((.55 - P[:, 2]) / .25, 0, 1), .05); return smin(d, smax(B.trunk(P) - .010, B.T.to(P)[:, 2] - .08, .01), .05) + folds(P, (.5, .6, .4), 7, .008, 4) * .6
skin_of("skirt", skirt, (-.30, -.52, .24), (.30, .28, .80), .0065, root, terra, 4200, uv=.1)
top = lambda P: melt(.030, B.trunk(P) - .006, B.sleeve(P, -1, .012, .05), B.sleeve(P, 1, .012, .05)) + creases(B, P, 3, .009); skin_of("top", lambda P: smax(smax(top(P), .0 - B.T.to(P)[:, 2], .01), -(np.hypot(B.T.to(P)[:, 0] / .078, (B.T.to(P)[:, 2] - .545) / .085) - 1) * .07 - 9 * np.maximum(B.T.to(P)[:, 1] - .05, 0), .004), *B.box(.10), .0055, root, terra, 4600, uv=.1)
skin_of("chest", lambda P: smax(B.trunk(P), .40 - B.T.to(P)[:, 2], .004), B.T.out((-.15, -.15, .38)), B.T.out((.15, .13, .58)), .0045, root, skin, 900); skin_of("belt", lambda P: smax(np.abs(top(P)) - .004, np.abs(B.T.to(P)[:, 2] - .105) - .012, .002), B.T.out((-.2, -.2, .07)), B.T.out((.2, .2, .14)), .0035, root, mat("belt_brown", "#5b3020", .5), 700)
for k, n in ((-1, "left"), (1, "right")):
    skin_of(f"leg_{n}", lambda P: smin(limb(P, V(*B.kn[k]) - V(0, 0, .17), B.an[k], .041, .030), egg(P, V(*B.kn[k]) + V(0, .022, -.175), (.040, .042, .09)), .03), V(*B.an[k]) + V(-.08, -.12, -.04), V(*B.kn[k]) + V(.08, .10, .0), .0045, root, skin, 600); shoe(root, f"shoe_{n}", (B.an[k][0], B.an[k][1], 0), k * 5, shoe_m, sole, "flat", .93)
head(root, H, look, (B.T.out((0, .014, .53)), .048, .046), 5000); hb = short_hair(look, .016, .012, line=.194, side=.088)
def hair(P):
    p = H.to(P); ax = np.abs(p[:, 0]); side_ = melt(.03, egg(p, (0, .050, .060), (.0960, .0700, .1250)), egg(p, (0, .066, -.060), (.0980, .0420, .1150))) + .0035 * np.sin(p[:, 0] * 130 + 9 * np.sin(p[:, 2] * 17)) + .0014 * np.sin(p[:, 0] * 430); side_ = smax(side_, -(p[:, 1] + .012 - .15 * np.maximum(.06 - p[:, 2], 0)), .012); return melt(.018, smax(hb(p), -np.maximum(p[:, 1] + .036, p[:, 2] - .140), .008), side_)
skin_of("hair", lambda P: np.maximum(hair(P), -(skull(H.to(P), look, False) + .004)), H.out((-.14, -.13, -.20)) - .05, H.out((.14, .17, .27)) + .05, .0034, root, streaks(look["hair"], "hair_dark"), 4200, uv=.05)
for s, n in ((-1, "left"), (1, "right")): bm = bmesh.new(); bm_tube(bm, [(.0095 * math.cos(t), 0, -.0095 + .0095 * math.sin(t)) for t in [2 * math.pi * i / 20 for i in range(20)]], .0013, 8, closed=True); pin(root, f"earring_{n}", At(H.out((s * .0800, .004, .078)), H.M @ turn(70)), bm, gold)
c = V(.000, -.395, 1.030); hand(root, "hand_right", hand_at(B.wr[1], (-.25, -1, .35), (1, -.2, .1), 1), skin, side=-1, size=.92, curl=(.55, .58, .6, .62), thumb=(.1, .5)); hand(root, "hand_left", hand_at(V(-.085, -.300, .797), (.45, -1, -.06), (0, -.2, 1), 1), skin, side=1, size=.92, curl=(.06, .08, .1, .12), thumb=(.3, .1))
bm = bmesh.new(); bm_lathe(bm, [(0, -.036), (.020, -.036), (.0215, -.033), (.034, -.005), (.0385, .030), (.0370, .0305), (.0325, -.003), (.019, -.030), (0, -.030)], 32); pin(root, "cup", At(c), bm, china, smooth=50); bm = bmesh.new(); bm_lathe(bm, [(0, .018), (.0352, .018), (.0340, .014), (0, .014)], 28); pin(root, "coffee", At(c), bm, cof)
bm = bmesh.new(); bm_tube(bm, smooth_path([(.036, 0, .018), (.056, 0, .016), (.060, 0, -.002), (.046, 0, -.016), (.030, 0, -.014)], 6), .0032, 8); pin(root, "cup_handle", At(c, turn(-60)), bm, china, smooth=60)
finish(a, {"02_face": dict(direction=(-.45, -1, .05), box=((-.18, -.20, .98), (.18, 0, 1.38)), lens=85), "03_cup": dict(direction=(-.6, -1, .5), box=((-.2, -.5, .75), (.25, -.2, 1.12)), lens=70)}, hero=(-.55, -1, .25))
