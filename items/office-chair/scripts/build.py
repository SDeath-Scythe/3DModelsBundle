"""Swivel office chair for a meeting room: padded seat and back, arms, gas post and a five star base on castors."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

SEAT, H = .47, .96

a = args()
root = start("office-chair")
fab = mat("fabric_blue", "#2d4a78", .9, normal="linen_n.jpg", nstr=.4, sheen=.2)
black = mat("plastic_black", "#1f1f21", .5)
chrome = mat("metal_chrome", "#dfe1e3", .07, metal=1)
sw_ = empty("swivel", root, (0, 0, .400))                # everything above the post turns round
Z = .400
def rr(w, d, r, z, cy=0): return [Vector((x, y + cy, z - Z)) for x, y in rounded_rect(w, d, r, 10)]
loft("seat_pan", [rr(.36, .36, .06, SEAT - .070), rr(.44, .43, .08, SEAT - .062), rr(.452, .442, .08, SEAT - .0505)], root, black, smooth=50, parent=sw_)
loft("seat_cushion", [rr(.440, .430, .08, SEAT - .0500), rr(.476, .466, .09, SEAT - .040), rr(.484, .474, .09, SEAT - .018), rr(.468, .458, .09, SEAT - .002), rr(.40, .39, .08, SEAT + .008), rr(.24, .23, .06, SEAT + .004)], root, fab, uv=.12, smooth=70, parent=sw_)
# back: padded shell with a gentle curve
def back(name, off0, off1, w, h, m, crown):
    nx, nz = 22, 26; bm = bmesh.new(); F = {}
    zc = .74 - Z
    def pt(i, k, s):
        u, v = 2 * i / nx - 1, 2 * k / nz - 1
        e = 4.0; q = (abs(u) ** e + abs(v) ** e) ** (1 / e); m_ = max(abs(u), abs(v)); f = m_ / q if q > 0 else 1
        x, z = u * f * w / 2, v * f * h / 2
        y = .205 + .065 * ((z + h / 2) / h) - .55 * x * x - .035 * math.sin(math.pi * (z + h / 2) / h * .9)
        edge = 1 - max(abs(u), abs(v)) ** 6
        return Vector((x, y + (off0 - crown * edge if s else off1), zc + z))
    for s in (0, 1):
        for i in range(nx + 1):
            for k in range(nz + 1): F[s, i, k] = bm.verts.new(pt(i, k, s))
    for i in range(nx):
        for k in range(nz):
            bm.faces.new((F[1, i, k], F[1, i + 1, k], F[1, i + 1, k + 1], F[1, i, k + 1])); bm.faces.new((F[0, i, k], F[0, i, k + 1], F[0, i + 1, k + 1], F[0, i + 1, k]))
    rim = [(i, 0) for i in range(nx)] + [(nx, k) for k in range(nz)] + [(i, nz) for i in range(nx, 0, -1)] + [(0, k) for k in range(nz, 0, -1)]
    for p_, q_ in zip(rim, rim[1:] + rim[:1]): bm.faces.new((F[1, p_[0], p_[1]], F[0, p_[0], p_[1]], F[0, q_[0], q_[1]], F[1, q_[0], q_[1]]))
    from_bm(name, bm, root, m, uv=.12, smooth=60, parent=sw_)
back("back_cushion", -.0100, .0095, .430, .420, fab, .018)
back("back_shell", .0100, .0180, .440, .430, black, 0)
tube("back_bracket", smooth_path([(0, .120, SEAT - .075 - Z), (0, .235, SEAT - .078 - Z), (0, .268, SEAT - .020 - Z), (0, .262, .56 - Z), (0, .226, .68 - Z)], 8), .0160, root, black, 16, parent=sw_)
for sx, s in ((-1, "left"), (1, "right")):
    tube(f"arm_{s}_frame", smooth_path([(sx * .175, .02, SEAT - .066 - Z), (sx * .262, .02, SEAT - .058 - Z), (sx * .274, .02, SEAT + .06 - Z), (sx * .268, .02, .660 - Z)], 8), .0110, root, black, 14, parent=sw_)
    loft(f"arm_{s}_pad", [[Vector((sx * .266 + x, .0 + y, z - Z)) for x, y in rounded_rect(w, d, .02, 6)] for w, d, z in ((.046, .236, .6545), (.054, .250, .660), (.054, .250, .674), (.044, .238, .682))], root, black, smooth=60, parent=sw_)
lathe("tilt_box", [(0, -.030), (.045, -.030), (.075, -.018), (.080, -.0008), (0, -.0008)], root, black, 32, loc=(0, 0, 0), parent=sw_)
tube("height_lever", [Vector((.055, 0, -.018)), Vector((.15, -.01, -.020)), Vector((.205, -.015, -.026))], .0045, root, black, 10, parent=sw_)
lathe("gas_post", [(0, .200), (.0140, .200), (.0140, .3695), (0, .3695)], root, chrome, 28)
lathe("post_sleeve", [(.0145, .118), (.0270, .118), (.0250, .235), (.0145, .235)], root, black, 32)
lathe("base_hub", [(0, .068), (.040, .068), (.045, .080), (.040, .1175), (0, .1175)], root, black, 36)
for i in range(5):
    t = 2 * math.pi * i / 5 + math.pi / 2; c, s = math.cos(t), math.sin(t)
    def P(r, z, w, h): return [Vector((c * r - s * u, s * r + c * u, z + v)) for u, v in ((-w, -h), (w, -h), (w * .8, h), (-w * .8, h))]
    loft(f"base_arm_{i+1}", [P(.036, .092, .020, .014), P(.17, .084, .0165, .011), P(.292, .072, .014, .008)], root, black, soft_end=.004, smooth=40)
    cx, cy = c * .275, s * .275; k = empty(f"castor_{i+1}", root, (cx, cy, 0))
    cyl(f"castor_{i+1}_stem", .0055, .018, (0, 0, .0480), root, chrome, 12, parent=k)
    box(f"castor_{i+1}_fork", (.012, .040, .012), (0, .010, .0430), root, black, bevel=.002, parent=k)
    for q, u in (("a", -.0135), ("b", .0135)):
        bm = bmesh.new(); bm_cyl(bm, .0250, -.0070, .0070, 28, axis="x", bev=.002); from_bm(f"castor_{i+1}_wheel_{q}", bm, root, black, loc=(u, .014, .0251), parent=k)

finish(a, {
    "02_closeup_seat": dict(direction=(-.6, -1, .6), box=((-.28, -.25, .38), (.28, .2, .7)), lens=60),
    "03_base": dict(direction=(-.5, -1, .5), box=((-.3, -.3, 0), (.3, .3, .2)), lens=60),
}, hero=(-.55, -1, .38))
