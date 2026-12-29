"""Banquet chair: gold metal frame, brown padded seat and a rounded padded back. It faces the front."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("banquet-chair")
gold = mat("metal_gold", "#c79a4b", .28, metal=1)
fab = mat("fabric_brown", "#4a3228", .85, normal="linen_n.jpg", nstr=.45, sheen=.25)
pipe = mat("fabric_piping", "#2e1f19", .8)
black = mat("rubber_black", "#151516", .7)
r = .0110
B0, B1 = Vector((0, .165, .43)), Vector((0, .262, .925))     # line of the back frame: seat height, top
bk = (B1 - B0).normalized()                                  # up along the back
at = lambda x, h: Vector((x, *(B0 + bk * h).yz))
Lb = (B1 - B0).length
# back frame: one bent tube from foot to foot over the crown
half = [Vector((.198, .235, .012)), Vector((.197, .190, .26)), Vector((.196, .167, .40)), at(.195, .06), at(.201, Lb - .22), at(.202, Lb - .15), at(.186, Lb - .100), at(.110, Lb - .046), at(.040, Lb - .008), at(0, Lb)]
pts = smooth_path(half + [Vector((-p.x, p.y, p.z)) for p in half[-2::-1]], 5)
tube("frame_back", pts, r, root, gold, 16, smooth=60)
for sx, s in ((-1, "left"), (1, "right")):
    p = smooth_path([Vector((sx * .205, -.215, .012)), Vector((sx * .203, -.200, .25)), Vector((sx * .201, -.196, .375)), Vector((sx * .199, -.180, .405)), Vector((sx * .198, -.145, .412)), Vector((sx * .197, .02, .412)), Vector((sx * .1965, .1655, .412))], 6)
    tube(f"leg_front_{s}", p, r, root, gold, 16, smooth=60)
    for y, z, b_, x in ((-.2155, 0, "front", .205), (.2355, 0, "back", .198)): lathe(f"foot_{b_}_{s}", [(0, .0004), (.0135, .0004), (.0150, .004), (.0150, .030), (.0112, .032), (.0112, .014), (0, .014)], root, black, 20, loc=(sx * x, y, 0))
    tube(f"stretcher_{s}", [(sx * .2017, -.1975, .33), (sx * .1965, .178, .33)], .0070, root, gold, 12)
for y, s in ((-.150, "front"), (.120, "back")): tube(f"seat_bar_{s}", [(-.1975, y, .412), (.1975, y, .412)], .0085, root, gold, 14)
# seat
rr = lambda w, d, q, z: [Vector((x, y - .028, z)) for x, y in rounded_rect(w, d, min(q, w * .45), 8)]
box("seat_board", (.385, .375, .010), (0, -.028, .4262), root, black, bevel=.002)
W, D = .430, .415
loft("seat_pad", [rr(W - .030, D - .030, .04, .4315), rr(W - .006, D - .006, .05, .4345), rr(W, D, .05, .443), rr(W, D, .05, .462), rr(W - .010, D - .010, .05, .474), rr(W - .040, D - .040, .05, .4825), rr(W - .12, D - .12, .04, .490), rr(W - .28, D - .28, .03, .4935)], root, fab, uv=.15, smooth=70)
tube("seat_piping", [p + Vector((0, 0, 0)) for p in rr(W + .002, D + .002, .051, .452)], .0032, root, pipe, 8, closed=True)
# back pad: same crown outline as the frame, inside it
fr = [(p.x, (p - B0).dot(bk)) for p in pts]                 # the frame line as (x, height up the back)
o0 = []
for i in range(1, len(fr) - 1):
    tx, th = fr[i + 1][0] - fr[i - 1][0], fr[i + 1][1] - fr[i - 1][1]; n_ = math.hypot(tx, th)
    if fr[i][1] > .13 and i <= len(fr) // 2: o0.append((fr[i][0] - .0148 * th / n_, fr[i][1] + .0148 * tx / n_))
o0 = [(o0[0][0], .115)] + o0; o0 += [(-x, h) for x, h in o0[-2::-1]]
def outline(d): return [(x * (1 - d / .18), .300 + (h - .300) * (1 - d / .185)) for x, h in o0]
nb = Vector((0, -bk.z, bk.y))                                # towards the sitter
ring = lambda d, t: [at(x, h) + nb * t for x, h in outline(d)]
loft("back_pad", [ring(.040, -.0135), ring(.006, -.0130), ring(.001, -.008), ring(0, 0), ring(.001, .014), ring(.008, .024), ring(.030, .031), ring(.070, .036)], root, fab, uv=.15, smooth=70)
tube("back_piping", ring(-.0008, .002), .0030, root, pipe, 8, closed=True)
for sx, s in ((-1, "left"), (1, "right")):
    for h in (.18, .30): 
        p = at(sx * .186, h); cyl(f"back_pin_{s}_{'low' if h < .2 else 'high'}", .004, .012, (p.x - .006 + sx * .004, p.y, p.z), root, gold, 12, axis="x")
finish(a, {
    "02_closeup_back": dict(direction=(-.5, -1, .3), box=((-.21, .1, .6), (.21, .3, .93)), lens=65),
    "03_seat_and_legs": dict(direction=(-.8, -1, .15), box=((-.22, -.25, .15), (.22, .2, .5)), lens=60),
}, hero=(-.6, -1, .35))
