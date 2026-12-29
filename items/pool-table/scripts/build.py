"""Pool table: green cloth, black rails with white sights, six pockets, chrome corners, two flared legs. Balls in a triangle and two cues lie on it. The long side faces the front."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

from pool import *
a = args()
root = start("pool-table")
cloth = mat("cloth_green", "#3f7d2a", .92, normal="linen_n.jpg", nstr=.25, sheen=.15)
black = mat("wood_black", "#1b1b1d", .34, normal="wood_walnut_n.jpg", nstr=.12, coat=.25)
rubber = mat("rubber_black", "#121213", .7)
chrome = mat("metal_silver", "#c9ccd0", .28, metal=1)
white = mat("sight_white", "#f2efe6", .3)
HX, HY = 1.050, .550                                       # inner edge of the black rails
OX, OY = 1.165, .665                                       # outer edge
BED, TOP, UND = .765, .802, .745                           # cloth, top of the rails, underside of the rails
RC, RS, CS = .064, .060, .016                              # corner pocket, side pocket, how far the side pocket sits out
def arc(cx, cy, r, a0, a1, n=14): return [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / n)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
XS = math.sqrt(RS ** 2 - CS ** 2); AS = math.degrees(math.asin(CS / RS))
# black rail frame in two halves, with the pockets cut out of its inner edge
for sg, s in ((-1, "left"), (1, "right")):
    inner = arc(0, HY + CS, RS, 90, -AS, 10) + arc(HX, HY, RC, 180, -90) + arc(HX, -HY, RC, 90, -180) + arc(0, -HY - CS, RS, AS, -90, 10)
    r = .055
    outer = [(0, -OY)] + arc(OX - r, -OY + r, r, -90, 0, 8) + arc(OX - r, OY - r, r, 0, 90, 8) + [(0, OY)]
    prism(f"rail_{s}", [(sg * x, y) for x, y in inner + outer], UND, TOP, root, black, plane="xy", bevel=.0035, seg=3, uv=.5)
# cloth bed with the same pockets
q = arc(HX, HY, RC, 270, 180, 10) + arc(0, HY + CS, RS, -AS, -180 + AS, 12)
bed = q + arc(-HX, HY, RC, 0, -90, 10) + arc(-HX, -HY, RC, 90, 0, 10) + arc(0, -HY - CS, RS, 180 - AS, AS, 12) + arc(HX, -HY, RC, 180, 90, 10)
prism("cloth_bed", bed, UND + .0004, BED, root, cloth, plane="xy", uv=.12)
# cushions: back on the rail, nose over the cloth
prof = [(-.0010, BED + .0004), (-.0010, TOP - .0040), (.030, TOP - .0015), (.046, TOP - .0060), (.050, TOP - .0095), (.046, TOP - .0140), (.024, BED + .0004)]
def cushion_(name, p, t, n, L0, L1, k0, k1):
    p, t, n = Vector(p), Vector(t), Vector(n)
    loft(name, [[p + t * (L0 + k0 * d) + n * d + Vector((0, 0, z)) for d, z in prof], [p + t * (L1 - k1 * d) + n * d + Vector((0, 0, z)) for d, z in prof]], root, cloth, uv=.12, smooth=50)
G = .003
for sy, s in ((-1, "front"), (1, "back")):
    cushion_(f"cushion_{s}_left", (0, sy * HY, 0), (1, 0, 0), (0, -sy, 0), -(HX - RC - G), -(XS + G), .85, .30)
    cushion_(f"cushion_{s}_right", (0, sy * HY, 0), (1, 0, 0), (0, -sy, 0), XS + G, HX - RC - G, .30, .85)
for sx, s in ((-1, "left"), (1, "right")): cushion_(f"cushion_{s}", (sx * HX, 0, 0), (0, 1, 0), (-sx, 0, 0), -(HY - RC - G), HY - RC - G, .85, .85)
# pockets
def cup(name, x, y, r): lathe(name, [(0, .687), (r - .006, .687), (r + .005, .700), (r + .006, UND - .0004), (r + .0005, UND - .0004), (r - .001, .704), (r - .010, .693), (0, .693)], root, rubber, 32, loc=(x, y, 0))
for sx, a_ in ((-1, "left"), (0, "middle"), (1, "right")):
    for sy, b_ in ((-1, "front"), (1, "back")): cup(f"pocket_{b_}_{a_}", sx * HX, sy * (HY + (0 if sx else CS)), RC if sx else RS)
# sights
i = 0
for x in (-.80, -.55, -.30, .30, .55, .80):
    for sy in (-1, 1): i += 1; cyl(f"sight_{i}", .0055, .0012, (x, sy * (HY + .060), TOP - .0002), root, white, 16)
for y in (-.28, 0, .28):
    for sx in (-1, 1): i += 1; cyl(f"sight_{i}", .0055, .0012, (sx * (HX + .060), y, TOP - .0002), root, white, 16)
# body under the rails: four boards round it and a floor under the pockets
P = [(.012, UND - .0003), (.075, .585), (.100, .585), (.037, UND - .0003)]
rg = []
for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)): rg.append([Vector((sx * (OX - d), sy * (OY - d), z)) for d, z in P])
loft("apron", rg, root, black, closed=True, smooth=30, uv=.5)
box("body_floor", (2 * (OX - .076), 2 * (OY - .076), .020), (0, 0, .612), root, black, bevel=0, uv=.5)
# chrome corners
for sx, a_ in ((-1, "left"), (1, "right")):
    for sy, b_ in ((-1, "front"), (1, "back")):
        o, r, L = .0035, .055, .105
        out = [(OX - L, OY + o)] + arc(OX - r, OY - r, r + o, 90, 0, 8) + [(OX + o, OY - L)]
        inn = [(OX - .004, OY - L)] + arc(OX - r, OY - r, r - .004, 0, 90, 8) + [(OX - L, OY - .004)]
        prism(f"corner_{b_}_{a_}", [(sx * x, sy * y) for x, y in out + inn], .742, TOP - .004, root, chrome, plane="xy", bevel=.0012, seg=2)
# legs: a flared frame at each end and a board between them
def flare(sg): return [(sg * y, z) for y, z in ((.415, .604), (.400, .50), (.405, .34), (.440, .20), (.500, .052))]
for sx, s in ((-1, "left"), (1, "right")):
    for sy, b_ in ((-1, "front"), (1, "back")):
        L = [(sy * y, z) for y, z in ((.425, .604), (.412, .50), (.415, .36), (.445, .21), (.500, .052), (.385, .052), (.335, .21), (.305, .36), (.300, .50), (.300, .604))]
        prism(f"leg_{b_}_{s}", L, sx * .76 - .060, sx * .76 + .060, root, black, plane="yz", bevel=.005, seg=3, uv=.5)
        lathe(f"leveller_{b_}_{s}", [(0, .0003), (.046, .0003), (.050, .004), (.050, .012), (.040, .020), (.016, .026), (.016, .0522), (0, .0522)], root, chrome, 36, loc=(sx * .76, sy * .442, 0))
    prism(f"leg_panel_{s}", [(-.330, .180), (.330, .180), (.302, .604), (-.302, .604)], sx * .76 - .018, sx * .76 + .018, root, black, plane="yz", bevel=0, uv=.5)
prism("stretcher", [(-.7425, .235), (.7425, .235), (.7425, .520), (-.7425, .520)], -.016, .016, root, black, plane="xz", bevel=0, uv=.5)
# balls, triangle and cues
import random
M = ball_mats(); rnd = random.Random(3); d = 2 * BALL + .0002; x0 = .50; order = [1, 11, 5, 2, 8, 10, 9, 7, 14, 4, 6, 15, 13, 3, 12]; i = 0
for r_ in range(5):
    for c in range(r_ + 1):
        ball(f"ball_{order[i]}", order[i], (x0 + r_ * d * math.sqrt(3) / 2, (c - r_ / 2) * d, BED + BALL + .0003), root, M, [rnd.uniform(-.9, .9), rnd.uniform(-.9, .9), rnd.uniform(0, 6)]); i += 1
ball("ball_cue", 0, (-.18, .05, BED + BALL + .0003), root, M)
T = [(x0, 0), (x0 + 4 * d * math.sqrt(3) / 2, 2 * d), (x0 + 4 * d * math.sqrt(3) / 2, -2 * d)]
def off(r): return arc(*T[0], r, 240, 120, 8) + arc(*T[1], r, 120, 0, 8) + arc(*T[2], r, 0, -120, 8)
A, B = off(BALL + .0012), off(BALL + .0110)
loft("triangle", [[Vector((*A[k], BED + .0006)), Vector((*B[k], BED + .0006)), Vector((*B[k], BED + .034)), Vector((*A[k], BED + .034))] for k in range(len(A))], root, rubber, closed=True, smooth=40)
cm = cue_mats()
for sy, s in ((-1, "front"), (1, "back")): cue(f"cue_{s}", (-1.28, sy * .40, .8243), (.12, sy * .07, .7713), root, cm)
finish(a, {
    "02_closeup_balls": dict(direction=(-.7, -1, .7), box=((.35, -.25, .75), (.85, .25, .83)), lens=60),
    "03_corner": dict(direction=(-1, -.8, .6), box=((-1.17, -.67, .52), (-.75, -.25, .82)), lens=60),
}, hero=(-.7, -1, .55))
