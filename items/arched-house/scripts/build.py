"""A white house with arched windows, 12 m wide, 10 m deep and 8.6 m high, with a stepped wall round the roof and a carved wooden door. The front is on y = 0. Background only: there is nothing inside."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from street import *

a = args()
root = start("arched-house")
W, D, F = 12.0, 10.0, 3.7
H = 2 * F
B = House(W, D, root); w1, trim, wood, tint = mat("render_white", "#efede7", .8, normal="paint_n.jpg", nstr=.25), plaster(), mat("wood_door", "#7a4c2e", .55), mat("glass_shop", "#4f6f7c", .06, metal=.6)
def ring(m, x0, x1, z0, z1, b, y0, y1):                    # a border round an arched opening
    p, q = arch(x0, x1, z0, z1, 12), arch(x0 - b, x1 + b, z0, z1 + b, 12)
    for i in range(1, len(p)): j = (i + 1) % len(p); B.poly(m, [p[i], q[i], q[j], p[j]] if j else [p[i], q[i], q[0], p[0]], y0, y1)
def arched(x0, x1, z0, z1):
    B.poly(tint, arch(x0 + .001, x1 - .001, z0, z1, 12), .14, .16); ring(trim, x0, x1, z0, z1, .14, -.05, .0); c = (x0 + x1) / 2
    B.box(wood, (.05, .05, z1 - z0 - .02), (c, .12, (z0 + z1) / 2)); B.box(wood, (x1 - x0 - .01, .05, .06), (c, .12, z1 - (x1 - x0) / 2)); B.box(wood, (x1 - x0 - .01, .05, .06), (c, .12, z0 + .03))
    for s in (-1, 1): B.box(wood, (.05, .05, z1 - z0 - (x1 - x0) / 2), (c + s * ((x1 - x0) / 2 - .026), .12, z0 + (z1 - z0 - (x1 - x0) / 2) / 2))
for s in ("front", "right", "back", "left"):
    B.side(s); L = B.len; n = 4 if s in ("front", "back") else 3; c = [L * ((i + .5) / n - .5) for i in range(n)]
    A = [(x - .60, x + .60, F + .70, F + 2.75) for x in c] + [(x - .50, x + .50, .90, 2.75) for x in c if not (s == "front" and abs(x) < 2)]
    door = [(-1.0, 1.0, 0, 3.05)] if s == "front" else []
    inset = T if s in ("left", "right") else 0
    M = B.M; o = B.wall(H + .55, w1); o.data.transform(M.inverted()); o = cut(o, [arch(*q) for q in A + door], -.2, T + .2); o.data.transform(M)
    for q in A: arched(*q); B.box(trim, (q[1] - q[0] + .5, .16, .08), ((q[0] + q[1]) / 2, -.08, q[2] - .04))
    B.box(trim, (L + (.12 if not inset else 0), .10, .16), (0, -.05, F + .05)); B.box(trim, (L + (.16 if not inset else 0), .14, .18), (0, -.07, H + .10))
    k = round((L - 2 * inset) / .60); st = (L - 2 * inset) / k                      # the stepped edge of the roof
    for i in range(k):
        x = -L / 2 + inset + st * (i + .5); B.box(w1, (st * .66, T, .30), (x, T / 2, H + .70)); B.box(w1, (st * .30, T, .22), (x, T / 2, H + .96))
B.side("front")
ring(trim, -1.0, 1.0, 0, 3.05, .24, -.09, 0); B.poly(wood, arch(-.999, .999, 0, 3.05, 12), .12, .18)
for s in (-1, 1):
    for i in range(4): B.box(wood, (.70, .04, .42), (s * .49, .11, .36 + .52 * i), .012)
    for i in range(3): B.box(bronze(), (.80, .015, .05), (s * .49, .112, .10 + .98 * i))
    B.box(bronze(), (.03, .05, .22), (s * .10, .09, 1.20))
B.box(wood, (.06, .07, 2.9), (0, .10, 1.45))
B.box(trim, (3.0, 1.1, .12), (0, -.55, .06), .01)
B.side("front"); B.box(trim, (W - .4, D - .4, .2), (0, D / 2, H - .1)); B.box(w1, (3.2, 3.2, 2.6), (-3.2, 6.8, H + 1.3)); B.box(trim, (3.4, 3.4, .14), (-3.2, 6.8, H + 2.67))
B.done()

finish(a, {
    "02_closeup_door": dict(direction=(-.5, -1, .1), box=((-2, -1, 0), (2, 0, 3.6)), lens=50),
    "03_roof_edge": dict(direction=(-.7, -1, .4), box=((-6, 0, 5.5), (-1.5, 1, 8.6)), lens=50),
}, hero=(-.6, -1, .2))
