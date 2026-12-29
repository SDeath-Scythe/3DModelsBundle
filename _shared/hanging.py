"""Woven panel in a moulded wood frame, hung on its corner. Back on y = 0, lowest corner at z = 0."""
from hotelkit import *
S, BAR, D = .560, .042, .026                               # outside length of a side, width and depth of the frame


def hanging(key, picture, frame):
    a = args()
    root = start(key)
    wood = mat("wood_frame", frame, .38, coat=.25)
    lip = mat("metal_gold", "#b08a4e", .35, metal=1)
    weave = mat("weave_panel", "#ffffff", .92, tex=picture, normal="weave_n.jpg", nstr=.7)
    back = mat("board_brown", "#7d6248", .85)
    steel = mat("metal_silver", "#cfcfce", .3, metal=1)
    q = math.sqrt(2); R = S / q                            # centre to corner
    ring = lambda d, y: [Vector((x, y, R + z)) for x, z in ((0, -(R - d * q)), (R - d * q, 0), (0, R - d * q), (-(R - d * q), 0))]
    # frame profile, once round the bar: outside edge, rounded top, a step down to the picture
    prof = [(0, 0), (0, -D * .55), (.003, -D * .80), (.009, -D * .96), (.015, -D), (.021, -D * .97), (.025, -D * .84), (.0258, -D * .70), (.030, -D * .66), (.037, -D * .60), (BAR, -D * .46), (BAR, -.004), (BAR - .010, -.004), (BAR - .010, 0)]
    # four bars, cut at 45 degrees, with a hair of a gap where they meet
    mid = (BAR / 2, -D / 2)
    for i in range(4):
        P0, P1 = [ring(d, y)[i] for d, y in prof], [ring(d, y)[(i + 1) % 4] for d, y in prof]
        S0, S1 = [ring(d + (mid[0] - d) * .025, y + (mid[1] - y) * .025)[i] for d, y in prof], [ring(d + (mid[0] - d) * .025, y + (mid[1] - y) * .025)[(i + 1) % 4] for d, y in prof]
        u = (P1[0] - P0[0]).normalized()
        loft(f"frame_bar_{i + 1}", [[p + u * .0002 for p in S0], [p + u * .0009 for p in P0], [p - u * .0009 for p in P1], [p - u * .0002 for p in S1]], root, wood, smooth=40)
    loft("gold_lip", [ring(BAR - .0040, -D * .56), ring(BAR - .0020, -D * .62), ring(BAR + .0035, -D * .50), ring(BAR + .0035, -D * .34), ring(BAR - .0040, -D * .34)], root, lip, closed=True, smooth=40)
    # the woven panel: a soft sheet, very slightly wavy
    P = S - 2 * BAR + .002; n = 36; e = Vector((1 / q, 0, 1 / q)); f = Vector((-1 / q, 0, 1 / q)); o = Vector((0, 0, R))
    bm = bmesh.new(); lay = bm.loops.layers.uv.new("UVMap"); V = {}
    for i in range(n + 1):
        for j in range(n + 1):
            u, v = i / n, j / n; k = min(u, 1 - u, v, 1 - v)
            y = -.0072 - .0012 * min(1, k * 8) * (1 + noise.noise(Vector((u * 3.1, v * 3.1, 2))))
            V[i, j] = bm.verts.new(o + e * (u - .5) * P + f * (v - .5) * P + Vector((0, y, 0)))
    for i in range(n):
        for j in range(n):
            c = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]; t = bm.faces.new([V[p] for p in c])
            for l, p in zip(t.loops, c): l[lay].uv = (p[0] / n, p[1] / n)
    ob = from_bm("woven_panel", bm, root, weave, keep_uv=True, smooth=80)
    if sum((p.normal.y for p in ob.data.polygons)) > 0: ob.data.flip_normals()
    b = BAR - .0085
    bm = bmesh.new(); r0, r1 = ([bm.verts.new(p) for p in ring(b, y)] for y in (-.0062, -.0018))
    bm.faces.new(r0); bm.faces.new(r1[::-1])
    for i in range(4): bm.faces.new((r0[i], r1[i], r1[(i + 1) % 4], r0[(i + 1) % 4]))
    from_bm("back_board", bm, root, back, smooth=0)
    zt = .715                                               # on the back board, under the top corner
    box("hanger_plate", (.034, .0014, .012), (0, -.0012, zt - .006), root, steel, bevel=.0003)
    tube("hanger_ring", [(.0100 * math.sin(t), -.0010, zt + .0050 + .0100 * math.cos(t)) for t in [2 * math.pi * i / 24 for i in range(24)]], .0008, root, steel, 8, closed=True)
    finish(a, {
        "02_closeup_weave": dict(direction=(-.4, -1, .15), box=((-.14, -.03, R - .14), (.14, 0, R + .14)), lens=70),
        "03_corner": dict(direction=(.6, -1, .3), box=((-.12, -.03, 2 * R - .24), (.12, 0, 2 * R)), lens=70),
    }, hero=(-.45, -1, .10))
