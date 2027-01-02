"""A white metal outdoor chair with a back of upright grey ropes and a seat of white slats."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("rope-chair")
p, r_ = paint(), mat("rope_grey", "#77767a", .9, normal="linen_n.jpg", nstr=.8); W, Z = .46, .440; r = .0125
T = lambda n, pts, rad=r, m=p, k=6: tube(n, smooth_path(pts, k) if len(pts) > 2 else pts, rad, root, m, 14)
for s, n in ((-1, "left"), (1, "right")):
    x = s * W / 2; T(f"frame_{n}", [(x, -.245, .0042), (x, -.225, .22), (x, -.212, .400), (x, -.170, Z - .006), (x, -.02, Z - .004), (x, .150, Z - .004), (x, .205, Z + .04), (x, .262, .62), (x, .312, .785), (x, .322, .822)])
    T(f"leg_back_{n}", [(x, .262, .0042), (x, .160, Z - .0060)]); rod(f"cap_front_{n}", .0140, .006, (x, -.245, .0030), root, black(), 16); rod(f"cap_back_{n}", .0140, .006, (x, .262, .0030), root, black(), 16)
cy = lambda u, d: d * (1 - (2 * u - 1) ** 2)
T("top_bar", [(-W / 2 + W * i / 12, .322 + cy(i / 12, .030), .822) for i in range(13)], k=2); T("low_bar", [(-W / 2 + W * i / 12, .214 + cy(i / 12, .030), .500) for i in range(13)], k=2)
T("bar_front", [(-W / 2, -.2135, .395), (W / 2, -.2135, .395)], .010); T("bar_legs", [(-W / 2, .213, .210), (W / 2, .213, .210)], .009)
bm = bmesh.new(); N = 33
for i in range(N):
    u = (i + 1) / (N + 1); x = -W / 2 + W * u; d = cy(u, .030); a0, b0 = Vector((x, .322 + d, .822)), Vector((x, .214 + d, .500)); k = (a0 - b0).normalized(); f = Vector((0, -k.z, k.y)); q = r + .0044; L = []
    for j in range(7): t = math.pi * j / 6; L.append(a0 + f * q * math.cos(t) + k * q * math.sin(t))
    for j in range(7): t = math.pi * j / 6; L.append(b0 - f * q * math.cos(t) - k * q * math.sin(t))
    bm_tube(bm, L, .0042, 6, closed=True)
from_bm("ropes", bm, root, r_, smooth=60, uv=.1)
for i in range(7): box(f"slat_{i+1}", (W - .0008 + .0, .044, .010), (0, -.168 + i * .0525, Z + .0140), root, p, bevel=.003)
bm = bmesh.new()
for s in (-1, 1):
    for i in range(30): bm_join(bm, (lambda b: (bmesh.ops.create_circle(b, segments=1 + 11, radius=.01), b)[1])(bmesh.new())) if 0 else bm_tube(bm, [Vector((s * (W / 2 + .0005) + .0170 * math.cos(2 * math.pi * j / 12), -.165 + i * .0102, Z - .0045 + .0170 * math.sin(2 * math.pi * j / 12))) for j in range(12)], .0046, 6, closed=True)
from_bm("rope_on_rails", bm, root, r_, smooth=60, uv=.1)
finish(a, {"02_closeup_ropes": dict(direction=(.5, 1, .35), box=((-.25, .2, .55), (.1, .36, .84)), lens=65),
           "03_closeup_seat": dict(direction=(-.6, -1, .7), box=((-.25, -.2, .4), (.2, .2, .48)), lens=60)}, hero=(-.75, -1, .5))
