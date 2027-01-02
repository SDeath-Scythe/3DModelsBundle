"""A short clear drinking glass with twenty-four upright ribs, a thick foot and a smooth lip."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from dishes import *

a = args()
root = start("ribbed-glass")
N, S, H = 24, 12, .092; n = N * S; bm = bmesh.new(); R0 = lambda z: .0325 + .0050 * z / H
def ring(z, r, d): return [bm.verts.new(((r - d * (1 - abs(math.sin(math.pi * j / S)))) * math.cos(t), (r - d * (1 - abs(math.sin(math.pi * j / S)))) * math.sin(t), z)) for j, t in ((j, 2 * math.pi * j / n) for j in range(n))]
O = [ring(0, .0290, 0), ring(.0020, .0315, .0004), ring(.0070, R0(.007), .0022), ring(.0300, R0(.03), .0022), ring(.0640, R0(.064), .0022), ring(.0660, R0(.066), .0021), ring(.0700, R0(.070) - .0003, .0012), ring(.0740, R0(.074) - .0012, 0), ring(.0896, R0(.0896) - .0012, 0), ring(H - .0010, R0(H) - .0012, 0), ring(H, R0(H) - .0021, 0), ring(H - .0010, R0(H) - .0030, 0), ring(.0896, R0(.0896) - .0030, 0), ring(.0200, R0(.02) - .0042, 0), ring(.0150, R0(.015) - .0060, 0), ring(.0130, .0200, 0)]
for p, q in zip(O, O[1:]): [bm.faces.new((p[i], p[(i + 1) % n], q[(i + 1) % n], q[i])) for i in range(n)]
bm.faces.new(O[0][::-1]); bm.faces.new(O[-1]); from_bm("glass", bm, root, sheer(.06), smooth=50); dk = mat("glass_groove", "#7d8686", .05, alpha=.14); g_ = bpy.data.objects["glass"]; paint_rim(g_, dk, lambda x, y, z: .003 < z < .0661 and math.hypot(x, y) > R0(z) - .0030 and abs(math.sin(math.pi * (math.atan2(y, x) / (2 * math.pi) * N))) < .15); paint_rim(g_, mat("glass_edge", "#8ea09e", .05, alpha=.34), lambda x, y, z: z > .0897 or z < .0025)
z = .060; lathe("water", [(0, .0134), (.0195, .0134), (R0(.0155) - .0066, .0154), (R0(.021) - .0046, .0205), (R0(z) - .0038, z + .0006), (R0(z) - .0050, z), (0, z)], root, mat("water_clear", "#b9ccd2", .03, alpha=.10), 72)
finish(a, {"02_closeup_ribs": dict(direction=(-.3, -1, .25), box=((-.038, -.04, .03), (.02, 0, .092)), lens=75),
           "03_closeup_foot": dict(direction=(-.3, -1, .1), box=((-.036, -.04, 0), (.036, 0, .035)), lens=75)}, hero=(-.5, -1, .45))
