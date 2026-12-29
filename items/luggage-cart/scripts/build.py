"""Brass hotel luggage cart with a curved top bar, hanging rail and carpeted deck on four wheels."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

L, D, H = 1.10, .62, 1.80
DECK = .235

a = args()
root = start("luggage-cart")
brass = mat("metal_brass", "#c79a4b", .2, metal=1)
carpet = mat("carpet_red", "#6e1f22", .95, normal="velvet_n.jpg", nstr=.7, sheen=.3)
black = mat("rubber_black", "#1c1b1a", .6)
bump = mat("rubber_bumper", "#2a2726", .7)
def rr(l, d, r, z): return [Vector((x, y, z)) for x, y in rounded_rect(l, d, r, 10)]
loft("deck", [rr(L - .034, D - .034, .083, DECK - .050), rr(L - .030, D - .030, .085, DECK - .046), rr(L - .030, D - .030, .085, DECK - .0045)], root, brass, uv=.4)
loft("deck_carpet", [rr(L - .050, D - .050, .075, DECK - .0042), rr(L - .050, D - .050, .075, DECK + .003), rr(L - .056, D - .056, .072, DECK + .006)], root, carpet, uv=.3)
tube("bumper", [Vector((x, y, DECK - .025)) for x, y in rounded_rect(L - .0125, D - .0125, .0940, 14)], .0085, root, bump, 12, closed=True, uv=.2)
X, Y = L / 2 - .085, D / 2 - .085
# two hoops, front to back, meet the long top bar
for sx, s in ((-1, "left"), (1, "right")):
    pts = [Vector((sx * X, -Y, DECK + .0065)), Vector((sx * X, -Y, 1.30))] 
    arc = [Vector((sx * X, -Y * math.cos(math.pi * i / 24), 1.45 + (H - .012 - 1.45) * math.sin(math.pi * i / 24) ** .8)) for i in range(25)]
    line = [Vector((sx * X, -Y, DECK + .0065)), Vector((sx * X, -Y, .8)), Vector((sx * X, -Y, 1.2))] + arc + [Vector((sx * X, Y, 1.2)), Vector((sx * X, Y, .8)), Vector((sx * X, Y, DECK + .0065))]
    tube(f"hoop_{s}", smooth_path(line, 3), .0160, root, brass, 20)
    for sy, q in ((-1, "front"), (1, "back")):
        lathe(f"post_foot_{s}_{q}", [(.0162, .0065), (.036, .0065), (.036, .010), (.030, .016), (.022, .020), (.020, .034), (.0162, .036), (.0162, .0065)], root, brass, 32, loc=(sx * X, sy * Y, DECK))
    lathe(f"knob_{s}", [(0, .0165), (.0100, .0165), (.0100, .024), (.0180, .030), (.0225, .042), (.0200, .054), (.0110, .062), (0, .064)], root, brass, 32, loc=(sx * X, 0, H - .012))
bm = bmesh.new(); bm_cyl(bm, .0125, -X + .0155, X - .0155, 24, axis="x"); from_bm("hanging_rail", bm, root, brass, loc=(0, 0, H - .012))
for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
    c = empty(f"wheel_{i+1}", root, (sx * (X - .03), sy * (Y - .01), 0)); c.rotation_euler = (0, 0, math.radians((15, -25, 10, 40)[i]))
    lathe(f"wheel_{i+1}_plate", [(0, .166), (.022, .166), (.040, .176), (.042, .1845), (0, .1845)], root, brass, 28, parent=c)
    for s in (-1, 1): prism(f"wheel_{i+1}_fork_{'ab'[s > 0]}", [(-.022, .1655), (.018, .1655), (.044, .085), (.040, .068), (.024, .068), (.016, .085)], s * .0225 - .002, s * .0225 + .002, root, brass, bevel=.0006, parent=c)
    lathe(f"wheel_{i+1}_tyre", [(0, -.0165), (.066, -.0165), (.0745, -.0130), (.0765, 0), (.0745, .0130), (.066, .0165), (0, .0165)], root, black, 48, axis="y", loc=(.030, 0, .0765), parent=c)
    for s in (-1, 1): lathe(f"wheel_{i+1}_hub_{'ab'[s > 0]}", [(0, s * .0168), (.030, s * .0168), (.028, s * .0185), (.010, s * .0200), (0, s * .0200)], root, brass, 28, axis="y", loc=(.030, 0, .0765), parent=c)
    cyl(f"wheel_{i+1}_axle", .0055, .0560, (.030, -.0280, .0765), root, brass, 14, axis="y", parent=c)

finish(a, {
    "02_closeup_top": dict(direction=(-.7, -1, .2), box=((-.5, -.25, 1.4), (-.1, .25, 1.86)), lens=60),
    "03_deck": dict(direction=(-.6, -1, .5), box=((-.56, -.33, 0), (-.05, .1, .35)), lens=60),
}, hero=(-.6, -1, .28))
