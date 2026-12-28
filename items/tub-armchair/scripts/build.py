"""Tub armchair in green velvet: a curved shell that is lower at the arms, a loose seat cushion and small wood feet."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, D = .74, .72                         # outside width and depth
SEAT_H, BACK_H, ARM_H = .44, .78, .62
T = .105                                # shell thickness
Z0 = .115                               # underside of the shell

a = args()
root = start("tub-armchair")
velvet = mat("fabric_velvet", "#4d5a2c", .86, tex="velvet.jpg", normal="velvet_n.jpg", nstr=.35, sheen=.35)
seam = mat("fabric_piping", "#3f4a24", .8, sheen=.2)
wood = mat("wood_dark", "#5a3b25", .4, tex=None)
black = mat("plastic_black", "#1d1b1a", .5)

# plan line of the shell's middle: straight arms, round back (front of the chair is -Y)
r = W / 2 - T / 2
yb = D / 2 - T / 2 - r                  # centre of the round back
yf = -D / 2 + .038
N = 26
def plan(t):                            # t 0..1 from the left arm front, round the back, to the right arm front
    La, Lc = yb - yf, math.pi * r
    s_ = t * (2 * La + Lc)
    if s_ < La: return Vector((-r, yf + s_, 0)), Vector((-1, 0, 0)), 0
    if s_ < La + Lc:
        an = math.pi - (s_ - La) / r
        return Vector((r * math.cos(an), yb + r * math.sin(an), 0)), Vector((math.cos(an), math.sin(an), 0)), math.sin(an)
    return Vector((r, yb - (s_ - La - Lc), 0)), Vector((1, 0, 0)), 0
sm = lambda t: t * t * (3 - 2 * t)
rings, M = [], 60
for i in range(M + 1):
    p, n_, k = plan(i / M)
    k = sm(max(0, k))
    top = ARM_H + (BACK_H - ARM_H) * k
    lean = .045 * k                     # the back leans out a little
    ring = []
    for u, z in rounded_rect(T, top - Z0, .042, 6, (0, (top + Z0) / 2)):
        f = (z - Z0) / (top - Z0)
        ring.append(p + n_ * (u * (1 + .10 * math.sin(math.pi * f)) + lean * f * f) + Vector((0, 0, z)))
    rings.append(ring)
loft("shell", rings, root, velvet, dome=.010, soft_end=.026, uv=.45, smooth=60)
# piping that follows the outer top edge
line = []
for i in range(1, M):
    p, n_, k = plan(i / M); k = sm(max(0, k)); top = ARM_H + (BACK_H - ARM_H) * k
    line.append(p + n_ * (T / 2 - .012 + .045 * k) + Vector((0, 0, top - .0105)))
# both ends dip into the rounded arm front
line = [line[0] + Vector((.012, -.034, -.016)), line[0] + Vector((.002, -.018, -.0015))] + line + [line[-1] + Vector((-.002, -.018, -.0015)), line[-1] + Vector((-.012, -.034, -.016))]
tube("shell_piping", line, .0035, root, seam, 8, uv=.2)

# seat: D shaped plan that fills the tub
ri = r - T / 2 - .006
def dplan(g, n=22):
    q = [(-(ri - g), yf - .012 + g), (ri - g, yf - .012 + g)]
    c = .05
    out = []
    for cx, cy, a0 in ((-(ri - g) + c, yf - .012 + g + c, math.pi), ((ri - g) - c, yf - .012 + g + c, 1.5 * math.pi)):
        out += [(cx + c * math.cos(a0 + math.pi / 2 * i / 6), cy + c * math.sin(a0 + math.pi / 2 * i / 6)) for i in range(7)]
    out += [((ri - g) * math.cos(math.pi * i / n), yb + (ri - g) * math.sin(math.pi * i / n)) for i in range(n + 1)]
    return out
def pad(name, z0, z1, crown, g, m, e=.03):
    prof = [(e * 1.2, z0), (e * .35, z0 + e * .25), (0, z0 + e), (0, z1 - e), (e * .35, z1 - e * .28), (e * 1.2, z1)]
    R_ = [[Vector((x, y, z)) for x, y in dplan(g + i)] for i, z in prof]
    c = Vector((0, .02, 0))
    for t in (.78, .52, .26):
        R_.append([Vector((c.x + (p.x - c.x) * t, c.y + (p.y - c.y) * t, z1 + crown * (1 - t * t))) for p in R_[5]])
    R_.insert(0, [Vector((c.x + (p.x - c.x) * .3, c.y + (p.y - c.y) * .3, z0)) for p in R_[0]])
    return loft(name, R_, root, m, uv=.45, smooth=70, dome=0)
pad("seat_base", Z0 + .012, .292, 0, .004, velvet, e=.014)
pad("seat_cushion", .295, SEAT_H, .020, .003, velvet, e=.034)
tube("seat_piping", [Vector((x, y, SEAT_H - .010)) for x, y in dplan(.012)], .0035, root, seam, 8, closed=True, uv=.2)
box("frame_board", (W * .62, D * .62, .012), (0, 0, Z0 + .0055), root, black, bevel=.001)
for sx, s in ((-1, "left"), (1, "right")):
    for y, q in ((-D / 2 + .115, "front"), (D / 2 - .175, "back")):
        x = sx * (r if q == "front" else r * .80)
        lathe(f"foot_{s}_{q}", [(0, 0), (.0135, 0), (.0150, .003), (.0225, Z0 + .004), (0, Z0 + .004)], root, wood, 24, loc=(x, y, 0))

finish(a, {
    "02_closeup_arm": dict(direction=(-.7, -1, .55), box=((-.38, -.36, .30), (-.05, 0, .66)), lens=65),
    "03_seat": dict(direction=(.25, -1, 1.1), box=((-.3, -.34, .4), (.3, .3, .5)), lens=60),
}, hero=(-.6, -1, .5))
