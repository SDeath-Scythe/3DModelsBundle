"""A wooden dining chair with a round bent top rail, a back in the shape of a Y and a seat woven from paper cord."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("wishbone-chair")
m, c = walnut(), mat("paper_cord", "#d8c49c", .85); Z = .430
P = arc_path(.530, .450, .735, y0=.235, zf=.690, square=2.05, n=7)
sweep("top_rail", P, lambda t: [((.0125 + .0045 * math.sin(math.pi * t)) * math.cos(2 * math.pi * j / 16), (.0125 + .0045 * math.sin(math.pi * t)) * math.sin(2 * math.pi * j / 16)) for j in range(16)], root, m, smooth=60, uv=.7)
F, B = .225, .180; yf, yb = -.215, .185
for s, n in ((-1, "left"), (1, "right")):
    leg(f"leg_front_{n}", (s * (F + .010), yf - .010, 0), (s * F, yf, Z + .020), .0130, .0190, root, m, n=20)
    Q = smooth_path([(s * (B + .022), yb + .055, 0), (s * (B + .004), yb + .010, .22), (s * B, yb, Z), (s * (B + .016), yb - .040, .56), (s * .212, yb - .125, .7130)], 7); bm = bmesh.new(); k = len(Q)
    bm_tube(bm, Q, [.0120 + .0070 * math.sin(math.pi * min(1, i / (k - 1) * 1.05)) for i in range(k)], 16); from_bm(f"leg_back_{n}", bm, root, m, smooth=60, uv=.7)
    rod_ = lambda nm, p, q, r: tube(nm, [Vector(p).lerp(Vector(q), t) for t in (0, .5, 1)], r, root, m, 12, uv=.7)
    rod_(f"seat_rail_{n}", (s * F, yf, Z), (s * B, yb, Z), .0120); rod_(f"stretcher_{n}", (s * (F + .005), yf - .005, .22), (s * (B + .004), yb + .010, .22), .0095)
rod_("seat_rail_front", (-F, yf, Z), (F, yf, Z), .0120); rod_("seat_rail_back", (-B, yb, Z), (B, yb, Z), .0120); rod_("stretcher_front", (-F - .005, yf - .005, .27), (F + .005, yf - .005, .27), .0095); rod_("stretcher_back", (-B - .004, yb + .010, .27), (B + .004, yb + .010, .27), .0095)
# the Y: a flat board that splits into two arms
yl = lambda z: yb + .003 + .042 * ((z - Z) / .30) ** 1.5 if z > Z else yb + .003
bm = bmesh.new()
for s in (-1, 1):
    C = smooth_path([(s * .0128, 0, Z + .006), (s * .0128, 0, Z + .10), (s * .034, 0, Z + .19), (s * .092, 0, .7220)], 7); R = []
    for i, p in enumerate(C):
        h = .0123 if i < 8 else .0123 - .002 * (i - 8) / 13
        R.append([bm.verts.new((p.x + dx, yl(p.z) + dy, p.z)) for dx, dy in ((-h, -.006), (h, -.006), (h, .006), (-h, .006))])
    for q, r in zip(R, R[1:]):
        for i in range(4): bm.faces.new((q[i], q[(i + 1) % 4], r[(i + 1) % 4], r[i]))
    bm.faces.new(R[0][::-1]); bm.faces.new(R[-1])
from_bm("y_back", bm, root, m, smooth=50, uv=.7, grain="z")
# cords: four fans that meet on the diagonals
bm = bmesh.new(); K = [Vector((-F, yf - .012, 0)), Vector((F, yf - .012, 0)), Vector((B, yb + .012, 0)), Vector((-B, yb + .012, 0))]; K[0].x -= .012; K[1].x += .012; K[2].x += .012; K[3].x -= .012
mid = Vector((0, -.012, 0)); ML, MR = mid + Vector((-.045, 0, 0)), mid + Vector((.045, 0, 0)); In = [ML, MR, MR, ML]; n_ = 46
for e_ in range(4):
    p, q, pi, qi = K[e_], K[(e_ + 1) % 4], In[e_], In[(e_ + 1) % 4]
    for i in range(n_):
        t = (i + .5) / n_; A_, B_ = p.lerp(pi, t), q.lerp(qi, t); z = Z + .0155 - .010 * min(1, t * 2.2); L_ = (B_ - A_).length
        if L_ < .012: continue
        bm_tube(bm, [A_ + Vector((0, 0, z)), (A_ + B_) / 2 + Vector((0, 0, z - .0016 * (L_ > .1))), B_ + Vector((0, 0, z))], .0027, 6)
    d = (q - p).normalized(); k_ = Vector((d.y, -d.x, 0))
    for i in range(5):                                                                       # the cords that turn round the rail
        t = math.radians(20 + 32 * i); o = k_ * (.0150 * math.sin(t) - .012) + Vector((0, 0, Z + .0150 * math.cos(t)))
        bm_tube(bm, [p + o + d * .020, q + o - d * .020], .0027, 6)
from_bm("seat_cords", bm, root, c, smooth=60, uv=.2)
prism("seat_inside", [(v.x * .93, v.y * .93 - .001) for v in K], Z - .012, Z + .0022, root, mat("cord_shadow", "#a89468", .95), plane="xy")
finish(a, {"02_closeup_seat": dict(direction=(-.4, -1, .9), box=((-.24, -.24, .4), (.2, .2, .46)), lens=60),
           "03_closeup_back": dict(direction=(.5, 1, .3), box=((-.28, .0, .42), (.28, .26, .76)), lens=60)}, hero=(-.75, -1, .5))
