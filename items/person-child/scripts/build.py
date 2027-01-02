"""A girl of about six with a ball: yellow top, denim pinafore, two bunches. 1.16 m tall."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from people import *
a = args(); root = start("person-child"); SCALE[0] = .655
look = dict(skin="#d9a27a", hair="#3a2217", eye="#3f2718", jaw=.66, nose=.60, lips=.90, smile=1.25, cheek=1.3, lid=1.34, lash=.9, brow=.0023, brow_z=.1385, lip="#c26a66", blush=1.5)
B = Body(CHILD, (0, .01, .865), (0, 0, 0), elbow={-1: (-.225, -.020, 1.120), 1: (.225, -.020, 1.120)}, wrist={-1: (-.125, -.215, 1.050), 1: (.125, -.215, 1.050)}, knee={-1: (-.085, -.005, .48), 1: (.085, -.005, .48)}, ankle={-1: (-.088, .020, .105), 1: (.088, .020, .105)}, arm=.92, leg=.92, hip=.080)
yel, den, skin, sock, shoe_m, sole, red, cream, brass = mat("top_yellow", "#eebb45", .85, normal="linen_n.jpg", nstr=.3, sheen=.2), mat("pinafore_denim", "#4a6b93", .85, normal="weave_n.jpg", nstr=.4), mat("skin", look["skin"], .55), mat("sock_white", "#f5f2ec", .9), mat("shoe_coral", "#e07a5f", .5), mat("sole_white", "#f0ebe0", .6), mat("ball_coral", "#e2674f", .35, coat=.3), mat("ball_cream", "#f6edda", .35, coat=.3), mat("clip_brass", "#cfa44f", .3, 1)
H = At(B.T.out((0, .004, .545)), turn(0, 2), 1.33, 1.17); top = lambda P: melt(.030, B.trunk(P) - .008, B.sleeve(P, -1, .020, .52), B.sleeve(P, 1, .020, .52)) + creases(B, P, 3, .010)
skin_of("top", lambda P: smax(top(P), .05 - B.T.to(P)[:, 2], .01), *B.box(.09), .0075, root, yel, 3000, uv=.15); skin_of("top_neck", lambda P: smax(np.abs(limb(P, B.T.out((0, .014, .50)), B.T.out((0, .016, .55)), .066, .060)) - .006, np.abs(B.T.to(P)[:, 2] - .520) - .012, .004), B.T.out((-.1, -.1, .48)), B.T.out((.1, .12, .58)), .0042, root, yel, 500)
DR = [(-.330, .004, .285, .235), (-.15, .002, .230, .185), (.02, -.002, .185, .146), (.10, -.006, .175, .140), (.24, -.006, .176, .136), (.36, .000, .172, .126), (.44, .008, .152, .108)]
body = lambda P: B.trunk(P, DR) - .004
def dress(P):
    q = B.T.to(P); t = np.arctan2(q[:, 1], q[:, 0]); x, z = np.abs(q[:, 0]), q[:, 2]; d = body(P) + .014 * np.clip((.05 - z) / .3, 0, 1) * np.sin(t * 11); up = np.interp(z, [.10, .22, .385], [.30, .118, .088]); d = smax(smax(d, x - up, .006), z - .385, .005); return smax(d, -(body(P) + .032), .002)
skin_of("pinafore", dress, (-.34, -.30, .50), (.34, .30, 1.28), .0070, root, den, 4200, uv=.1); skin_of("straps", lambda P: smax(np.abs(top(P) - .004) - .0045, np.abs(np.abs(B.T.to(P)[:, 0]) - .078) - .015 + 9 * np.maximum(.345 - B.T.to(P)[:, 2], 0), .002), B.T.out((-.13, -.2, .33)), B.T.out((.13, .2, .56)), .0048, root, den, 900, uv=.1)
skin_of("pocket", patch(dress, B.T, [(-.055, .285), (.055, .285), (.050, .200), (.030, .185), (-.030, .185), (-.050, .200)], -.002, .006), B.T.out((-.09, -.25, .16)), B.T.out((.09, 0, .31)), .0040, root, den, 500, uv=.1); buttons(root, "clip", dress, B.T, [(-.076, .362), (.076, .362)], brass, .013)
for k, n in ((-1, "left"), (1, "right")):
    K, A_ = V(*B.kn[k]), V(*B.an[k]); leg = lambda P: smin(limb(P, B.hj[k], K, .075, .050), limb(P, K, A_, .050, .034), .03); skin_of(f"leg_{n}", lambda P: smax(leg(P), .19 - P[:, 2], .003), A_ + V(-.1, -.1, .05), K + V(.1, .1, .2), .0060, root, skin, 600); skin_of(f"sock_{n}", lambda P: smax(leg(P) - .005, P[:, 2] - .24, .005), A_ + V(-.09, -.1, -.05), A_ + V(.09, .1, .16), .0055, root, sock, 300)
    shoe(root, f"shoe_{n}", (A_[0], A_[1], 0), k * 8, shoe_m, sole, size=.95); b, c = V(*B.el[k]), V(*B.wr[k]); skin_of(f"forearm_{n}", lambda P: limb(P, b, c, .038, .028), np.minimum(b, c) - .05, np.maximum(b, c) + .05, .0055, root, skin, 300)
    hand(root, f"hand_{n}", hand_at(c, (-k * .22, -1, -.05), (k, -.2, .15), 1), skin, side=-k, size=.92, curl=(.16, .18, .2, .22), thumb=(.3, .2), spread=.10)
head(root, H, look, (B.T.out((0, .014, .53)), .050, .044), 5000); hb = short_hair(look, .012, .009, line=.186, side=.100)
def hair(P):
    p = H.to(P); q = np.stack([np.abs(p[:, 0]), p[:, 1], p[:, 2]], 1); b1 = melt(.012, egg(q, (.100, .030, .120), (.024, .026, .026)), limb(q, (.108, .034, .105), (.122, .030, .020), .026, .011)) + .0015 * np.sin(p[:, 1] * 300 + p[:, 2] * 60); return melt(.008, smax(hb(p), -np.maximum(p[:, 1] + .036, p[:, 2] - .140), .008), b1)
skin_of("hair", hair, H.out((-.16, -.13, -.02)), H.out((.16, .15, .27)), .0042, root, streaks(look["hair"], "hair_brown"), 3600, uv=.06)
for s, n in ((-1, "left"), (1, "right")): bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=.016); pin(root, f"bobble_{n}", At(H.out((s * .098, .032, .118))), bm, shoe_m, smooth=80)
c = V(0, -.345, 1.040); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=36, v_segments=18, radius=.118)
for f in bm.faces: f.material_index = int(math.atan2(f.calc_center_median().y, f.calc_center_median().x) / (math.pi / 3) + 12.001) % 2
pin(root, "ball", At(c, turn(20, 24, 12)), bm, [red, cream], smooth=80)
finish(a, {"02_face": dict(direction=(-.35, -1, .05), box=((-.16, -.16, .84), (.16, 0, 1.18)), lens=85), "03_ball": dict(direction=(.6, -1, .4), box=((-.2, -.35, .5), (.2, 0, .9)), lens=70)}, hero=(-.45, -1, .15))
