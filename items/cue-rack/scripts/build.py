"""Wall rack with six cues, a shelf for the balls and two cubes of chalk. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

from pool import *
a = args()
root = start("cue-rack")
wood = mat("wood_dark", "#6b4a38", .38, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.25, coat=.15)
felt = mat("felt_green", "#2f6a34", .95)
brass = mat("metal_brass", "#b98d43", .3, metal=1)
chalk = mat("chalk_blue", "#3f78b5", .95)
rubber = mat("rubber_black", "#121213", .7)
W, H, D = .78, 1.40, .115
for sx, s in ((-1, "left"), (1, "right")): box(f"back_board_{s}", (.073, .016, H - .100), (sx * (W / 2 - .0380), -.0100, .090 + (H - .100) / 2), root, wood, bevel=.002, grain="z")
box("back_top", (W, .020, .160), (0, -.0102, H - .055), root, wood, bevel=.003, grain="x")
box("back_bottom", (W, .020, .150), (0, -.0102, .075), root, wood, bevel=.003, grain="x")
box("shelf", (W, D, .030), (0, -.0202 - D / 2, .055), root, wood, bevel=.004, grain="x")
box("shelf_felt", (W - .03, D - .022, .002), (0, -.0202 - D / 2, .0712), root, felt, bevel=0)
box("shelf_lip", (W, .012, .022), (0, -.0202 - D + .0060, .0812), root, wood, bevel=.002, grain="x")
box("top_shelf", (W + .04, .050, .020), (0, -.0252, H + .0352), root, wood, bevel=.004, grain="x")
cm = cue_mats()
XS = [-.300 + .12 * i for i in range(6)]
Y = -.0202 - .050
box("clip_bar", (W, .030, .034), (0, -.0354, 1.330), root, wood, bevel=.004, grain="x")
for i, x in enumerate(XS):
    # an open rubber clip on the bar holds the thin end
    r = .0098
    ring = lambda q, z: [Vector((x + q * math.cos(t), Y + q * math.sin(t), z)) for t in [math.radians(-50 + 280 * j / 20) for j in range(21)]]
    loft(f"clip_{i+1}", [[p0, p1, p2, p3] for p0, p1, p2, p3 in zip(ring(r, 1.318), ring(r + .0035, 1.318), ring(r + .0035, 1.342), ring(r, 1.342))], root, rubber, smooth=50)
    box(f"clip_foot_{i+1}", (.010, .010, .020), (x, -.0532, 1.330), root, rubber, bevel=.001)
    lathe(f"cup_{i+1}", [(.0162, .0724), (.0215, .0724), (.0215, .080), (.0175, .082), (.0162, .080), (.0162, .0724)], root, brass, 28, loc=(x, Y, 0))
    cue(f"cue_{i+1}", (x, Y, .0730), (x, Y, 2), root, cm)
for i, x in enumerate((-.365, .365)): box(f"chalk_{i+1}", (.022, .022, .022), (x, -.060, .0833), root, chalk, bevel=.0015)
finish(a, {
    "02_closeup_clips": dict(direction=(-.6, -1, .3), box=((-.36, -.1, 1.22), (.0, 0, 1.46)), lens=65),
    "03_shelf": dict(direction=(-.6, -1, .6), box=((-.4, -.14, 0), (.05, 0, .26)), lens=65),
}, hero=(-.6, -1, .15))
