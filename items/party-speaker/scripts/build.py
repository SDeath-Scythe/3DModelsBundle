"""A tall black loudspeaker on a round foot with a pole. 0.5 m wide, 2.0 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from party import *
a = args()
root = start("party-speaker")
bk = black(); st = mat("steel_black", "#1d1d20", .4, metal=.6); gr = mat("grille_black", "#2d2e33", .6, metal=.3)
lathe("foot", [(0, 0), (.245, 0), (.250, .004), (.250, .010), (.244, .016), (.060, .022), (.032, .040), (0, .040)], root, st, 80); cyl("pole_low", .0190, .62, (0, 0, .0404), root, st, 28); cyl("pole_collar", .0270, .060, (0, 0, .6400), root, st, 32, bev=.004); cyl("pole_high", .0150, .66, (0, 0, .7004), root, st, 28); cyl("pole_cup", .0290, .050, (0, 0, 1.3100), root, st, 32, bev=.004)
P = [(-.18, -.17), (.18, -.17), (.18, .02), (.11, .17), (-.11, .17), (-.18, .02)]; prism("case", P, 1.3604, 2.000, root, bk, plane="xy", bevel=.014, seg=3)
prism("grille_frame", rounded_rect(.325, .600, .020, 5), -.1790, -.1704, root, st, loc=(0, 0, 1.680)); bm = bmesh.new()
for i in range(17):
    for j in range(32):
        x, z = -.144 + .018 * i, 1.680 - .279 + .018 * j; bm_cyl(bm, .0052, -.1802, -.1792, 6, (x, 0, z), axis="y")
from_bm("grille_holes", bm, root, mat("hole_black", "#08080a", .9))
for s in (-1, 1): box(f"handle_{'left' if s < 0 else 'right'}", (.0060, .030, .150), (s * .1834, -.060, 1.70), root, st, bevel=.0025)
finish(a, {"02_front": dict(direction=(-.4, -1, .1), box=((-.2, -.2, 1.36), (.2, .2, 2.0)), lens=65)}, hero=(-.5, -1, .2))
