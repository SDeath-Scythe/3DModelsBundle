"""A light oak armchair with one wide flat band bent round the back and the arms, slanted legs and a grey padded seat."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("curved-oak-chair")
m, c = oak(), mat("canvas_grey", "#a9a7a2", .92, normal="linen_n.jpg", nstr=.5, sheen=.15)
P = arc_path(.560, .44, .755, y0=.235, zf=.705, square=2.3, n=8)
def sec(t):
    u = abs(2 * t - 1); k = max(0, min(1, (u - .18) / .62)); k = k * k * (3 - 2 * k); s = 1 if t > .5 else -1
    return flat(.026 + .004 * k, .085 - .020 * k, .010, 4, rot=s * k * math.radians(78))
sweep("back_and_arms", P, sec, root, m, uv=.7)
for s, n in ((-1, "left"), (1, "right")):
    leg(f"leg_front_{n}", (s * .262, -.250, 0), (s * .274, -.150, .7000), .0150, .0210, root, m, n=20, sq=5); leg(f"leg_back_{n}", (s * .275, .312, 0), (s * .208, .108, .7400), .0150, .0160, root, m, n=20, sq=5)
    sweep(f"side_rail_{n}", [(s * .2700, -.1920, .4050), (s * .2440, .2050, .4050)], flat(.022, .050), root, m)
sweep("front_rail", [(-.2700, -.1900, .4050), (.2700, -.1900, .4050)], flat(.022, .050), root, m); sweep("back_rail", [(-.2420, .2050, .4050), (.2420, .2050, .4050)], flat(.022, .050), root, m)
puff("seat", .515, .435, .4315, .4760, .018, root, c, n=64, e=5, crown=.012, c=(0, .005), grow=.05, uv=.3)
finish(a, {"02_closeup_back": dict(direction=(.7, 1, .5), box=((-.28, .0, .6), (.28, .26, .82)), lens=65),
           "03_closeup_arm": dict(direction=(-1, -.8, .5), box=((-.3, -.25, .4), (-.15, .1, .78)), lens=65)}, hero=(-.75, -1, .5))
