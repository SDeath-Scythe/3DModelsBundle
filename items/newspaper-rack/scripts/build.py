"""Newspaper rack: a walnut stand with four rods, and a newspaper over each one."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("newspaper-rack")
wood = mat("wood_walnut", "#ffffff", .42, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.35)
brass = mat("metal_brass", "#c39a55", .26, metal=1)
paper = mat("print_newspaper", "#ffffff", .92, tex="print_newspaper.jpg")
W, X = .480, .240
RODS = [(-.165, .500), (-.055, .655), (.055, .810), (.165, .965)]
sl = math.atan2(RODS[-1][1] - RODS[0][1], RODS[-1][0] - RODS[0][0])
for s, n in ((-1, "left"), (1, "right")):
    x = s * (X + .012)
    for y, h, m in ((-.205, .440, "front"), (.205, 1.021, "back")): box(f"post_{n}_{m}", (.024, .036, h), (x, y, h / 2), root, wood, bevel=.003, grain="z")
    y0, y1 = -.208, .185; L = (y1 - y0) / math.cos(sl); ym = (y0 + y1) / 2; c = Vector((x, ym, (RODS[0][1] + RODS[-1][1]) / 2 + ym * math.tan(sl)))
    ob = box(f"slope_{n}", (.0236, L, .040), (0, 0, 0), root, wood, bevel=.003, grain="y"); ob.location = c; ob.rotation_euler.x = sl
    box(f"foot_rail_{n}", (.0236, .3735, .030), (x, 0, .080), root, wood, bevel=.003, grain="y")
for y, m in ((-.205, "front"), (.205, "back")): box(f"cross_{m}", (2 * X - .001, .024, .036), (0, y, .080), root, wood, bevel=.003, grain="x")
box("cross_middle", (2 * X - .001, .022, .030), (0, .205, .520), root, wood, bevel=.003, grain="x")
PW, TH = .330, .0011
for i, (y, z) in enumerate(RODS):
    cyl(f"rod_{i+1}", .0070, 2 * X + .060, (-X - .030, y, z), root, brass, 18, axis="x")
    for s, n in ((-1, "left"), (1, "right")): lathe(f"rod_{i+1}_cap_{n}", [(r, s * q) for r, q in ((0, X + .0300), (.0100, X + .0302), (.0115, X + .036), (.0080, X + .043), (0, X + .045))], root, brass, 20, loc=(0, y, z), axis="x")
    for k in range(3):                                            # three sheets, one over the other
        r = .0074 + (TH + .0006) * k; lf, lb = .415 - .010 * k - .006 * (i % 2), .400 + .006 * k; dx = (.006, -.004, 0)[k] + .008 * math.sin(i * 2.1)
        m = 8
        prof = [(-r - .010 * (1 - q) ** 2 * (1 if k == 2 else .8), -lf * (1 - q), lf * (1 - q)) for q in (j / 14 for j in range(15))] + [(-r * math.cos(math.pi * j / m), r * math.sin(math.pi * j / m), 0) for j in range(1, m)] + [(r + .008 * q ** 2 * (1 if k == 2 else .8), -lb * q, lb * q) for q in (j / 14 for j in range(15))]
        bm = bmesh.new(); lay = bm.loops.layers.uv.new("UVMap"); N = 10; out, inn = [], []
        for j, (yy, zz, dd) in enumerate(prof):
            a0, b0 = prof[max(0, j - 1)], prof[min(len(prof) - 1, j + 1)]; t = Vector((b0[0] - a0[0], b0[1] - a0[1])).normalized(); nr = Vector((-t.y, t.x)) * TH
            wave = lambda u: .0022 * (dd / .4) * math.sin(u * 7 + i * 2 + (2 if j > 18 else 0))
            out.append([bm.verts.new((dx + (u - .5) * PW, yy + nr.x + wave(u), zz + nr.y)) for u in (q / N for q in range(N + 1))])
            inn.append([bm.verts.new((dx + (u - .5) * PW, yy + wave(u), zz)) for u in (q / N for q in range(N + 1))])
        def face(vs, uv):
            f = bm.faces.new(vs)
            for l, q in zip(f.loops, uv): l[lay].uv = q
        J = len(prof) - 1
        for j in range(J):
            fr = j < 18
            v = lambda q: 1 - min(1, prof[q][2] / .425)
            mm = (j - 22) % 7; w0, w1 = .360 - .345 * mm / 7, .360 - .345 * (mm + 1) / 7
            for q in range(N):
                u0, u1 = q / N, (q + 1) / N
                uv = [(u0, v(j)), (u1, v(j)), (u1, v(j + 1)), (u0, v(j + 1))] if fr else [(1 - u0, w0), (1 - u1, w0), (1 - u1, w1), (1 - u0, w1)]
                face([out[j][q], out[j][q + 1], out[j + 1][q + 1], out[j + 1][q]], uv)
                face([inn[j][q], inn[j][q + 1], inn[j + 1][q + 1], inn[j + 1][q]], [(.02, .5)] * 4)
            for q in (0, N): face([out[j][q], out[j + 1][q], inn[j + 1][q], inn[j][q]], [(.02, .5)] * 4)
        for j in (0, J):
            for q in range(N): face([out[j][q], out[j][q + 1], inn[j][q + 1], inn[j][q]], [(.02, .5)] * 4)
        ob = from_bm(f"newspaper_{i+1}_sheet_{k+1}", bm, root, paper, smooth=50, keep_uv=True, loc=(0, y, z))
finish(a, {
    "02_closeup_paper": dict(direction=(-.3, -1, .35), box=((-.18, -.19, .28), (.18, -.15, .52)), lens=65),
    "03_closeup_rods": dict(direction=(-.9, -.8, .5), box=((-.29, -.10, .60), (-.12, .20, .99)), lens=65),
}, hero=(-.65, -1, .30))
