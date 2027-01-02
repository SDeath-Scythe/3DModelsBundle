"""A dark walnut armchair with one wide bent board that makes the low back and the arms, and a dark padded seat."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("low-back-chair")
m, le = walnut("#b39a8c"), mat("leather_dark", "#4a3c34", .5, normal="velvet_n.jpg", nstr=.15)
P = arc_path(.535, .43, .700, y0=.225, zf=.690, square=2.5, n=7)
def sec(t):
    u = abs(2 * t - 1); k = max(0, min(1, (u - .30) / .50)); k = k * k * (3 - 2 * k); h = .165 * (1 - k) + .030 * k; w = .020 * (1 - k) + .042 * k
    return [(x, y + (.165 * .5 - h * .5) * 0 - h * .5 + .020) for x, y in rounded_rect(w, h, min(w, h) * .38, 4)]
sweep("back_and_arms", P, sec, root, m, uv=.7)
for s, n in ((-1, "left"), (1, "right")):
    leg(f"leg_front_{n}", (s * .285, -.255, 0), (s * .268, -.180, .6880), .0125, .0185, root, m, n=20, sq=2.6); leg(f"leg_back_{n}", (s * .261, .300, 0), (s * .162, .171, .5900), .0125, .0095, root, m, n=20, sq=2.6)
    sweep(f"side_rail_{n}", [(s * .2745, -.217, .4000), (s * .1935, .2110, .4000)], flat(.020, .048), root, m)
sweep("front_rail", [(-.2735, -.2130, .4000), (.2735, -.2130, .4000)], flat(.020, .048), root, m); sweep("back_rail", [(-.1930, .2110, .4000), (.1930, .2110, .4000)], flat(.020, .048), root, m)
puff("seat", .535, .455, .4255, .4720, .018, root, le, n=64, e=4.5, crown=.010, c=(0, -.010), grow=.10)
finish(a, {"02_closeup_back": dict(direction=(.7, 1, .45), box=((-.28, .0, .5), (.28, .25, .74)), lens=65),
           "03_closeup_arm": dict(direction=(-1, -.8, .4), box=((-.3, -.25, .4), (-.15, .1, .74)), lens=65)}, hero=(-.75, -1, .5))
