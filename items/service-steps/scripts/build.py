"""Concrete steps to a side door .80 m above the ground: a landing with a mat, five risers that go down beside the wall, and a steel railing. The back is on y = 0 and the door stands in the middle of the landing."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from facade import *
a = args()
root = start("service-steps")
N, R, G, DP, X0, X1 = 5, .16, .29, 1.20, -.75, .75
con = mat("concrete", "#b4b0a7", .85, normal="paint_n.jpg", nstr=.18); grip = mat("strip_grip", "#5f6468", .8); rail = mat("paint_steel_dark", "#4d545a", .42, coat=.15); rub = mat("rubber_mat", "#2f3234", .95)
top = N * R; XE = X1 + (N - 1) * G
P = [(X0, 0), (XE, 0)]
for i in range(N - 1): P += [(XE - i * G, (i + 1) * R), (XE - (i + 1) * G, (i + 1) * R)]
P += [(X1, top), (X0, top)]
prism("body", P, -DP, 0, root, con, bevel=.006)
for i in range(N): x = XE - i * G; box(f"grip_{i+1}", (.045, DP - .18, .004), (x - .045, -DP / 2 + .06, (i + 1) * R + .0014), root, grip, bevel=0)
bm = bmesh.new()                                     # the mat: a frame of ribs
for k in range(14): bm_box(bm, (.86, .024, .012), (0, -.17 - .040 * k, top + .0062), bevel=.002)
for k in (-1, 1): bm_box(bm, (.030, .560, .009), (k * .36, -.43, top + .0050), bevel=0)
from_bm("mat", bm, root, rub)
# railing: along the front, down the steps and round the closed end
Y, HR = -DP + .06, .95; k = R / G
line = [(X0 + .06, -.10), (X0 + .06, Y), (X1 - .02, Y), (XE - .08, Y)]
hz = lambda x: top if x <= X1 - .02 else top - (x - (X1 - .02)) * k
for lev, r, n in ((HR, .0210, "rail_top"), (HR * .55, .0130, "rail_mid")):
    pts = [Vector((x, y, hz(x) + lev)) for x, y in line]; bm = bmesh.new(); out = [pts[0]]
    for p, q, s in zip(pts, pts[1:], pts[2:]):       # round the corners
        u, v = (p - q).normalized(), (s - q).normalized(); e = .07
        out += [q + u * e * (1 - t) ** 2 + v * e * t ** 2 for t in (0, .25, .5, .75, 1)]
    out.append(pts[-1]); bm_tube(bm, out, r, 16); from_bm(n, bm, root, rail)
posts = [(X0 + .06, -.10), (X0 + .06, Y + .08), (0, Y), (X1 - .10, Y), (X1 + 2 * G - .06, Y), (XE - .10, Y)]
for i, (x, y) in enumerate(posts):
    zf = top if x < X1 else top - R * math.ceil((x - X1) / G - 1e-6); zt = hz(x) + HR
    rod(f"post_{i+1}", .0190, zt - zf - .004, (x, y, (zt + zf) / 2), root, rail, 20); rod(f"post_foot_{i+1}", .045, .010, (x, y, zf + .0052), root, rail, 28, bev=.002)
finish(a, {
    "02_closeup_landing": dict(direction=(.5, -1, .8), box=((-.75, -1.2, .75), (.75, 0, 1.2)), lens=55),
    "03_steps": dict(direction=(1, -.5, .45), lens=55),
}, hero=(.60, -1, .45))
