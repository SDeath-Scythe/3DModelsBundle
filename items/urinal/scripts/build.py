"""White ceramic urinal that hangs on the wall, with a sensor plate that flushes by itself. The back is on y = 0 and the rim is 62 cm above the floor at z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("urinal")
china = mat("ceramic_white", "#f3f3f0", .10, coat=.5)
chrome = mat("metal_chrome", "#dfe1e3", .07, metal=1)
black = mat("glass_black", "#0c0d0f", .08, coat=.5)
def ring(w, d, z, back=0.0, e=2.6, eb=9): return dshape(w, d, z, back, e, eb)
rim = .620
# outside: a narrow foot, a full belly, up to the rim, then the tall back
out = [ring(.150, .150, .330, 0, 2.3), ring(.215, .215, .345, 0, 2.3), ring(.275, .270, .400, 0, 2.4), ring(.318, .318, .480, 0, 2.5), ring(.340, .345, .560, 0, 2.6), ring(.346, .350, rim - .012, 0, 2.6), ring(.344, .347, rim - .003, 0, 2.6), ring(.334, .336, rim, 0, 2.6)]
iw, idp, ib = .276, .250, -.062
inn = [ring(iw + .008, idp + .008, rim - .0005, ib + .004, 2.5, 5), ring(iw, idp, rim - .008, ib, 2.5, 5), ring(iw - .010, idp - .012, rim - .080, ib - .002, 2.4, 5), ring(iw - .050, idp - .055, rim - .160, ib - .006, 2.3, 4), ring(iw - .130, idp - .125, rim - .215, ib - .018, 2.2, 3), ring(.060, .060, rim - .232, ib - .060, 2, 2)]
loft("bowl", out + inn, root, china, uv=.5, smooth=60)
# the back plate rises above the bowl, with a soft hollow in it
P = lambda w, y, z0, z1, r: [Vector((x, y, z)) for x, z in rounded_rect(w, z1 - z0, r, 10, c=(0, (z0 + z1) / 2))]
loft("back", [P(.346, -.0020, .40, .945, .070), P(.346, -.046, .40, .945, .070), P(.340, -.056, .403, .942, .067), P(.322, -.0605, .412, .933, .058), P(.270, -.0605, .438, .907, .046), P(.250, -.0560, .448, .897, .042), P(.200, -.0440, .473, .872, .030), P(.120, -.0400, .513, .832, .020)], root, china, uv=.5, smooth=60)
lathe("drain", [(0, .0060), (.0120, .0060), (.0135, .0045), (.0210, .0040), (.0225, .0015), (.0225, 0), (0, 0)], root, chrome, 40, loc=(0, ib - .090, rim - .2316))
for k in range(6):
    t = k * math.pi / 3; cyl(f"drain_hole_{k+1}", .0022, .0012, (.0168 * math.cos(t), ib - .090 + .0168 * math.sin(t), rim - .2316 + .0043), root, black, 12)
cyl("spreader", .0170, -.0100, (0, -.0395, .800), root, chrome, 32, bev=.003, axis="y")
prism("sensor_plate", rounded_rect(.130, .130, .010, 6, c=(0, 1.100)), -.0090, -.0002, root, chrome, bevel=.002, seg=3)
prism("sensor_eye", rounded_rect(.060, .026, .008, 6, c=(0, 1.116)), -.0100, -.0088, root, black, bevel=.0004)
finish(a, {
    "02_closeup_bowl": dict(direction=(-.4, -1, .9), box=((-.17, -.35, .42), (.17, 0, .80)), lens=70),
    "03_side": dict(direction=(1, -.25, .1), box=((-.17, -.35, .33), (.17, 0, .95)), lens=70),
}, hero=(-.65, -1, .35))
