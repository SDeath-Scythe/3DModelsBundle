"""Green lit exit sign for right above an exit door: a running figure, a door and an arrow that points down. The back is on y = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("exit-sign-door")
white = mat("plastic_white", "#efeeea", .45)
green = mat("light_green", "#0f9a55", .35, emit="#0fa85c", estr=.9)
pic = mat("light_white", "#f7fff9", .4, emit="#f2fff6", estr=1.4)
W, H, D = .380, .200, .038
loft("case", [[Vector((x, y, z + H / 2)) for x, z in rounded_rect(W - i, H - i, .010, 5)] for y, i in ((-.0004, .004), (-.004, 0), (-D + .004, 0), (-D, .005))], root, white, smooth=40)
box("panel", (W - .022, .003, H - .022), (0, -D - .0008, H / 2), root, green, bevel=.0008)
F = -D - .0030
LV = [0]
def flat(name, pts):
    LV[0] += 1; prism(name, pts, F - .00015 * LV[0], -D - .0020, root, pic)      # each shape a hair further out, so none share a face
def disc(name, x, z, r): flat(name, [(x + r * math.cos(2 * math.pi * i / 28), z + r * math.sin(2 * math.pi * i / 28)) for i in range(28)])
def limb(name, pts, w0, w1):
    """A bent limb with round ends and an even change of width."""
    P = smooth_path([Vector((x, 0, z)) for x, z in pts], 5); n = len(P) - 1; l, r = [], []
    for i, p in enumerate(P):
        t = (P[min(n, i + 1)] - P[max(0, i - 1)]).normalized(); q = Vector((-t.z, 0, t.x)); w = (w0 + (w1 - w0) * i / n) / 2
        l.append(p + q * w); r.append(p - q * w)
        if i == n: cap = [p + q * w * math.cos(k) + t * w * math.sin(k) for k in [math.pi * j / 6 for j in range(1, 6)]]
        if i == 0: cap0 = [p - q * w * math.cos(k) - t * w * math.sin(k) for k in [math.pi * j / 6 for j in range(1, 6)]]
    flat(name, [(p.x, p.z) for p in l + cap + r[::-1] + cap0])
# the figure runs to the left through a door
cx = .030
disc("figure_head", cx - .014, .1560, .0118)
limb("figure_body", [(cx - .002, .1330), (cx + .008, .1150), (cx + .014, .0960)], .0230, .0170)
limb("figure_arm_front", [(cx - .013, .1330), (cx - .034, .1250), (cx - .040, .1080)], .0085, .0075)
limb("figure_arm_back", [(cx + .012, .1330), (cx + .034, .1260), (cx + .046, .1360)], .0085, .0075)
limb("figure_leg_front", [(cx + .004, .0900), (cx - .017, .0820), (cx - .022, .0560)], .0125, .0095)
limb("figure_leg_back", [(cx + .019, .0880), (cx + .026, .0650), (cx + .050, .0560)], .0125, .0095)
T = .007
flat("door_frame", [(-.066, .030), (-.066 + T, .030), (-.066 + T, .170 - T), (-.012, .170 - T), (-.012, .170), (-.066, .170)])
flat("arrow", [(-.124, .058), (-.158, .092), (-.1365, .092), (-.1365, .142), (-.1115, .142), (-.1115, .092), (-.090, .092)])
flat("floor_line", [(-.052, .030), (.110, .030), (.110, .036), (-.052, .036)])
finish(a, {
    "02_closeup_figure": dict(direction=(-.3, -1, .15), box=((-.07, -.05, .02), (.11, 0, .18)), lens=75),
    "03_side": dict(direction=(-1, -.5, .2), box=((-.19, -.05, 0), (.0, 0, .2)), lens=75),
}, hero=(-.5, -1, .15))
