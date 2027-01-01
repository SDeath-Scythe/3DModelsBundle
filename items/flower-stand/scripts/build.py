"""A tall gold stand with a ball of flowers on top, for the aisle and the stage. 0.5 m wide, 1.55 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from party import *
a = args()
root = start("flower-stand")
g = gold(); S = .24
box("foot", (S, S, .012), (0, 0, .0062), root, g, bevel=.002)
for i, (x, y) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))): box(f"post_{i+1}", (.012, .012, 1.020), (x * (S / 2 - .0062), y * (S / 2 - .0062), .5226), root, g, bevel=.0015)
box("plate", (S + .010, S + .010, .012), (0, 0, 1.0390), root, g, bevel=.002); lathe("bowl", [(0, 0), (.060, 0), (.075, .010), (.100, .060), (.105, .075), (.098, .078), (0, .078)], root, mat("bowl_white", "#f6f3ec", .35, coat=.4), 48, loc=(0, 0, 1.0452))
flowers("ball", on_ball(.165, 62, (0, 0, 1.285), zmin=-.80), root, 6, (.095, .135), green=1.5, leafs=(.07, .12), sink=.15); blob_ = bmesh.new(); blob(blob_, (.30, .30, .30), (0, 0, 1.285), lump=.02, sub=2); from_bm("moss", blob_, root, mat("moss_green", "#4c6238", .9), smooth=60)
finish(a, {"02_flowers": dict(direction=(-.3, -1, .3), box=((-.25, -.25, 1.05), (.25, .25, 1.55)), lens=70)}, hero=(-.45, -1, .25))
