"""A hand press for oranges: a heavy foot, a toothed bar that a long lever pushes down, a steel bell above a ribbed cone, and a bowl with a glass under it."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from eatery import *

a = args()
root = start("citrus-press")
f, s, k = mat("frame_cream", "#e7dcc6", .35), mat("steel_brushed", "#b9babb", .28, metal=1), black(); rb = mat("rubber_black", "#242424", .85); V = Vector; yb = .085
top("foot", [(x, y + .010) for x, y in rounded_rect(.190, .290, .050, 8)], .006, .030, root, f, bevel=.006, seg=3); bm = bmesh.new(); [bm_cyl(bm, .013, .011, .0060, 16, (x, y, 0)) for x in (-.065, .065) for y in (-.100, .120)]; from_bm("feet", bm, root, rb, smooth=30)
def oval(w, d, z, c): return [(w / 2 * math.cos(t), c + d / 2 * math.sin(t), z) for t in [2 * math.pi * i / 28 for i in range(28)]]
loft("column", [oval(.110, .080, .0302, yb), oval(.080, .064, .048, yb), oval(.062, .052, .090, yb), oval(.056, .050, .300, yb), oval(.060, .060, .350, yb), oval(.064, .070, .372, yb)], root, f, smooth=50)
yh, hh = -.030, (.372, .452); q = .0112; b = box("head", (.064, .183, hh[1] - hh[0]), (0, .0295, sum(hh) / 2), root, f, bevel=.005)
import facade
facade.cut(b, [[(-q, yh - q), (q, yh - q), (q, yh + q), (-q, yh + q)]], hh[0] - .02, hh[1] + .02, plane="xy")                  # the hole for the toothed bar
prism("arm_bowl", [(-.018, .170), (.018, .170), (.018, .194), (-.018, .194)], yh + .0485, yb - .020, root, f, plane="xz", bevel=.002)
lathe("bowl_ring", [(.0490, .172), (.0620, .172), (.0640, .176), (.0640, .192), (.0620, .196), (.0490, .196), (.0490, .172)], root, f, 48, (0, yh, 0))
lathe("bowl", [(0, .1580), (.0085, .1580), (.0110, .1680), (.0440, .1830), (.0480, .1965), (.0660, .1990), (.0680, .2030), (.0660, .2040), (.0455, .2000), (.0420, .1850), (.0085, .1702), (0, .1702)], root, s, 48, (0, yh, 0))
bm = bmesh.new(); nr = 12; R = []                                                                      # the cone with its ribs
for z, r in ((.1720, .030), (.1830, .0335), (.2000, .0315), (.2160, .0245), (.2270, .0140), (.2325, .0040)): R.append([bm.verts.new((r * (1 - .13 * (i % 4 == 2) - .07 * (i % 2)) * math.cos(2 * math.pi * i / (nr * 4)), yh + r * (1 - .13 * (i % 4 == 2) - .07 * (i % 2)) * math.sin(2 * math.pi * i / (nr * 4)), z)) for i in range(nr * 4)])
for u, v in zip(R, R[1:]): [bm.faces.new((u[j], u[(j + 1) % 48], v[(j + 1) % 48], v[j])) for j in range(48)]
bm.faces.new(R[0]); bm.faces.new(R[-1]); from_bm("cone", bm, root, s, smooth=50)
A = empty("ram", root, (0, yh, 0)); T = [(-.0100, .3400), (.0060, .3400)]; z = .3400
while z < .5480: T += [(.0060, z + .0020), (.0100, z + .0050), (.0100, z + .0080), (.0060, z + .0110)]; z += .0130
T += [(.0060, .5560), (-.0100, .5560)]; prism("toothed_bar", T, -.0100, .0100, root, s, plane="yz", bevel=0, parent=A)
lathe("bar_cap", [(0, .5562), (.0150, .5562), (.0170, .5580), (.0170, .5660), (.0120, .5710), (0, .5720)], root, k, 24, parent=A)
lathe("bell", [(0, .3398), (.0160, .3398), (.0190, .3370), (.0340, .3290), (.0450, .3120), (.0500, .2850), (.0530, .2780), (.0505, .2780), (.0470, .2850), (.0420, .3100), (.0320, .3250), (0, .3300)], root, s, 48, parent=A)
zp = .4120; yp = .0060; L = empty("lever", root, (0, yp, zp)); rod("axle", .0085, .0240, (.0462, 0, 0), root, s, 24, bev=.001, axis="x", parent=L); rod("axle_cap", .0190, .0140, (.0400, 0, 0), root, f, 32, bev=.002, axis="x", parent=L); rod("axle_end", .0130, .0060, (-.0352, yp, zp), root, s, 24, bev=.001, axis="x")
d = V((0, -.42, .91)).normalized(); E = [V((.0580, 0, 0)), V((.0580, 0, 0)) + d * .15, V((.0580, 0, 0)) + d * .270]; rod("lever_hub", .0150, .0130, (.0580, 0, 0), root, k, 32, bev=.002, axis="x", parent=L)
tube("lever_bar", [E[0] + d * .012, E[1], E[2]], [.0080, .0070, .0065], root, k, 16, parent=L); g_ = lathe("lever_grip", [(0, 0), (.0100, 0), (.0130, .006), (.0150, .040), (.0140, .080), (.0115, .098), (.0060, .104), (0, .105)], root, walnut(), 24, parent=L); aim(g_, E[2] - d * .016, d)
gl = sheer(.10); lathe("glass", [(0, 0), (.029, 0), (.0305, .003), (.0340, .112), (.0325, .112), (.0288, .008), (0, .008)], root, gl, 36, (0, yh, .0302)); lathe("juice", [(0, .0083), (.0285, .0083), (.0304, .0620), (0, .0620)], root, mat("juice_orange", "#f27a00", .3), 36, (0, yh, .0302))
finish(a, {"02_closeup_bell": dict(direction=(-.7, -1, .25), box=((-.07, -.1, .16), (.07, .06, .36)), lens=65),
           "03_lever_down": dict(direction=(.8, -1, .3), box=((-.07, -.28, .14), (.09, .1, .50)), lens=60, pose=(0,))}, hero=(-.75, -1, .28))
