"""Black leather seats with button tufted back cushions and slim chrome legs: the sofa has two seats, the armchair one."""
from hotelkit import *


def leather_seat(root, seats):
    D, AH, SEAT, AW, SW = .82, .62, .43, .15, .66 if seats > 1 else .60
    IW = seats * SW; W = IW + 2 * AW
    lea = mat("leather_black", "#19191b", .38, normal="paint_n.jpg", nstr=.3, coat=.12)
    chrome = mat("metal_chrome", "#dfe1e3", .10, metal=1)
    def rr(w, d, r, z, cx=0, cy=0): return [Vector((x + cx, y + cy, z)) for x, y in rounded_rect(w, d, min(r, w * .48, d * .48), 8)]
    def pad(name, w, d, z0, z1, cx, cy, r=.03, crown=.012, e=.03):
        return loft(name, [rr(w - .03, d - .03, r * .8, z0, cx, cy), rr(w - .006, d - .006, r, z0 + .008, cx, cy), rr(w, d, r, z0 + .022, cx, cy), rr(w, d, r, z1 - e, cx, cy), rr(w - .010, d - .010, r, z1 - e * .35, cx, cy),
                           rr(w - .040, d - .040, r * .8, z1 - .001, cx, cy), rr(w - .12, d - .12, r * .8, z1 + crown * .55, cx, cy), rr(max(.02, w - .28), max(.02, d - .28), r * .4, z1 + crown, cx, cy)], root, lea, uv=.18, smooth=70)
    F = .135
    pad("base", IW + .010, D - .060, F, .285, 0, -.005, r=.015, crown=0, e=.012)
    pad("back_frame", IW + .010, .110, F + .01, .660, 0, D / 2 - .060, r=.03, crown=.004)
    for sx, s in ((-1, "left"), (1, "right")):
        pad(f"arm_{s}", AW - .004, D, F, AH - .065, sx * (IW / 2 + AW / 2), 0, r=.022, crown=0, e=.010)
        pad(f"arm_pad_{s}", AW + .010, D + .008, AH - .0660, AH, sx * (IW / 2 + AW / 2 + .004), 0, r=.03, crown=.004, e=.022)
    for i in range(seats):
        cx = -IW / 2 + SW * (i + .5)
        pad(f"seat_{i+1}", SW - .004, .600, .2855, SEAT, cx, -D / 2 + .008 + .300, r=.035, crown=.014, e=.040)
        # back cushion leaning on the frame, two rows of buttons
        w, h, t = SW - .010, .400, .120; nx, nz = 60, 40
        bs = [(-w / 2 + w * (j + 1) / 4, -h / 2 + h * q) for j in range(3) for q in (.36, .70)]
        def y_(u, v, s):
            x, z = u * w / 2, v * h / 2
            e = max(0, 1 - (abs(u) ** 7 + abs(v) ** 7)) ** .5
            dn = min(math.hypot(x - px, z - pz) for px, pz in bs)
            dt = .026 * math.exp(-(dn / .026) ** 2) + .014 * math.exp(-(dn / .075) ** 2)
            return (-1 if s else 1) * (t / 2) * e + (dt * e if s else 0)
        sq = lambda k: math.copysign(1 - (1 - abs(k)) ** 1.7, k)
        U, V_ = [sq(2 * i_ / nx - 1) for i_ in range(nx + 1)], [sq(2 * k_ / nz - 1) for k_ in range(nz + 1)]
        bm = bmesh.new(); G = {}
        for s in (0, 1):
            for a_, u in enumerate(U):
                for b_, v in enumerate(V_):
                    edge = a_ in (0, nx) or b_ in (0, nz)
                    if s and edge: G[1, a_, b_] = G[0, a_, b_]; continue
                    k = max(abs(u), abs(v)) / max(1e-9, (abs(u) ** 7 + abs(v) ** 7) ** (1 / 7))
                    G[s, a_, b_] = bm.verts.new((u * w / 2 * k, y_(u * k, v * k, s), v * h / 2 * k))
        for a_ in range(nx):
            for b_ in range(nz):
                bm.faces.new((G[1, a_, b_], G[1, a_ + 1, b_], G[1, a_ + 1, b_ + 1], G[1, a_, b_ + 1])); bm.faces.new((G[0, a_, b_], G[0, a_, b_ + 1], G[0, a_ + 1, b_ + 1], G[0, a_ + 1, b_]))
        T = Matrix.Translation((cx, D / 2 - .1750, SEAT + .187)) @ Matrix.Rotation(math.radians(-10), 4, "X")
        from_bm(f"back_cushion_{i+1}", bm, root, lea, loc=T.translation, rot=T.to_euler(), uv=.18, smooth=70)
        for q, (px, pz) in enumerate(bs):
            p = T @ Vector((px, y_(px / w * 2, pz / h * 2, 1) - .001, pz))
            lathe(f"button_{i+1}_{q+1}", [(0, -.004), (.010, -.004), (.0105, 0), (.007, .004), (0, .0052)], root, lea, 16, loc=p, rot=(math.radians(90 - 10), 0, 0), smooth=60)
    for i, (sx, sy) in enumerate(((-1, -1), (1, -1), (1, 1), (-1, 1))):
        x, y = sx * (W / 2 - .055), sy * (D / 2 - .055)
        # slim blade leg: wide under the frame, thin at the floor
        loft(f"leg_{i+1}", [[Vector((x + sx * .020 + q, y + sy * .020 + p, z)) for q, p in rounded_rect(w_, d_, .002, 2)] for z, w_, d_ in ((.0005, .012, .012), (.100, .014, .014))], root, chrome, smooth=40)
        box(f"leg_plate_{i+1}", (.100, .014, .034), (x - sx * .020, y + sy * .020, .1175), root, chrome, bevel=.002)
        box(f"leg_plate_b_{i+1}", (.0135, .080, .0335), (x + sx * .020, y - sy * .027, .1175), root, chrome, bevel=.002)
    return W
