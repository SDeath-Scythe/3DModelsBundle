"""A drinks card standing in a walnut block. 0.13 m wide, 0.23 m high."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from bar import *
a = args()
root = start("drink-menu")
wd = walnut(); cd = mat("card_cream", "#f4ecdb", .75); K, G, R_ = mat("label_ink", "#3a2c24", .7), mat("label_gold", "#b48a3c", .35, metal=.8), mat("ink_red", "#8c1d1a", .7)
box("block", (.140, .050, .028), (0, 0, .0140), root, wd, bevel=.003, grain="x"); box("card", (.120, .0016, .215), (0, 0, .1302), root, cd, bevel=.0003)
def pr(n, x, z, w, h, m):
    for s in (-1, 1): box(f"{n}_{'front' if s < 0 else 'back'}", (w, .0003, h), (x * -s, s * .0011, z), root, m, bevel=0)
for z in (.2300, .0340): pr(f"rule_{round(z*1000)}", 0, z, .108, .0012, G)
for s in (-1, 1): pr(f"edge_{'left' if s < 0 else 'right'}", s * .0534, .1320, .0012, .1946, G)
for q in (-1, 1):                                                      # a small drawn glass at the head of the card
    prism(f"glass_{'front' if q < 0 else 'back'}", [(-.014, .016), (.014, .016), (.0012, .002), (.0012, -.010), (.007, -.0115), (-.007, -.0115), (-.0012, -.010), (-.0012, .002)][::1], q * .0010, q * .0014, root, R_, loc=(0, 0, .2060))
pr("title", 0, .1840, .056, .0060, K)
for g in range(3):
    z = .1680 - .0440 * g; pr(f"head_{g}", -.030, z, .030, .0036, R_)
    for j in range(4): w = .066 - .008 * ((j * 5 + g * 3) % 4); pr(f"line_{g}_{j}", -.045 + w / 2, z - .0085 - .0074 * j, w, .0020, K); pr(f"price_{g}_{j}", .041, z - .0085 - .0074 * j, .010, .0020, K)
finish(a, {"02_card": dict(direction=(-.25, -1, .15), box=((-.06, -.01, .03), (.06, .01, .235)), lens=85)}, hero=(-.45, -1, .3))
