"""A sitting teddy bear in brown plush. 0.34 m wide, 0.42 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from play import *
a = args()
root = start("teddy-bear")
pl, lg = mat("plush_brown", "#a8744a", .95, normal="velvet_n.jpg", nstr=.5, sheen=.6), mat("plush_light", "#e2c49c", .95, normal="velvet_n.jpg", nstr=.4, sheen=.5); dk = mat("button_dark", "#241a15", .2, coat=.6)
def e(nm, size, c, m=pl, rot=(0, 0, 0), sub=3, lump=.01): bm = bmesh.new(); blob(bm, size, c, rot, lump=lump, sub=sub, seed=len(nm)); from_bm(nm, bm, root, m, smooth=80)
e("body", (.200, .180, .220), (0, .010, .112)); e("belly", (.140, .060, .150), (0, -.062, .112), lg); e("head", (.190, .170, .170), (0, -.005, .292)); e("muzzle", (.085, .065, .065), (0, -.085, .272), lg)
for s in (-1, 1):
    k = "left" if s < 0 else "right"; e(f"ear_{k}", (.070, .034, .070), (s * .078, .008, .366)); e(f"ear_in_{k}", (.044, .016, .044), (s * .078, -.0100, .367), lg, sub=2)
    e(f"leg_{k}", (.085, .175, .085), (s * .088, -.092, .0430), rot=(0, 0, (s * 18))); e(f"sole_{k}", (.062, .018, .062), (s * .114, -.1750, .0460), lg, rot=(0, 0, (s * 18)), sub=2)
    e(f"arm_{k}", (.070, .070, .165), (s * .118, -.022, .150), rot=((-24), (-s * 30), 0)); bm = bmesh.new(); blob(bm, (.018, .012, .018), (s * .038, -.0850, .308), lump=0, sub=2); from_bm(f"eye_{k}", bm, root, dk, smooth=80)
bm = bmesh.new(); blob(bm, (.026, .016, .018), (0, -.1180, .286), lump=0, sub=2); from_bm("nose", bm, root, dk, smooth=80); tube("mouth", smooth_path([(-.016, -.1120, .262), (-.006, -.1168, .2585), (0, -.1180, .268), (.006, -.1168, .2585), (.016, -.1120, .262)], 4), .0014, root, dk, 6)
rb = mat("ribbon_coral", "#e07a5f", .5, sheen=.3); lathe("ribbon", [(.062, -.010), (.072, -.010), (.0745, 0), (.072, .010), (.062, .010), (.062, -.010)], root, rb, 44, loc=(0, 0, .2150))
for s in (-1, 1): bm = bmesh.new(); blob(bm, (.055, .020, .036), (s * .028, -.086, .2150), (0, (s * 12), 0), lump=0, sub=2); from_bm(f"bow_{1 if s < 0 else 2}", bm, root, rb, smooth=80)
bm = bmesh.new(); blob(bm, (.020, .022, .022), (0, -.090, .2150), lump=0, sub=2); from_bm("bow_knot", bm, root, rb, smooth=80)
finish(a, {"02_face": dict(direction=(-.25, -1, .1), box=((-.1, -.12, .2), (.1, 0, .4)), lens=80)}, hero=(-.45, -1, .25))
