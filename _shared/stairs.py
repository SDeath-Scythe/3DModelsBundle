"""Stairs with a half turn, for any height between two floors: two flights, a landing between them and steel railings with a wood hand rail."""
from hotelkit import *


def stairs(key, rise, N, G=.280, LAND=1.200, top_rail=False):
    """rise = height from floor to floor, N = steps in each flight, G = depth of a step. The middle of the plan is on x = 0, y = 0 and the lower floor on z = 0.
    It climbs from the front left up to the front right. top_rail = a railing on the left at the top, for a floor where the stairs end."""
    root = start(key)
    plaster = mat("paint_white", "#ecebe6", .7, normal="paint_n.jpg", nstr=.12)
    stone = mat("marble_cream", "#ffffff", .25, tex="marble_cream.jpg", coat=.2)
    strip_ = mat("rubber_dark", "#3b3632", .85)
    steel = mat("metal_dark", "#3a3c40", .45, metal=.8)
    wood = mat("wood_walnut", "#c9a98e", .4, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.2, coat=.25)
    R = rise / (2 * N)
    XO, XI = 1.200, .050                                       # outer and inner edge of a flight
    L = (N - 1) * G + LAND; Y0, YL, Y1 = -L / 2, -L / 2 + (N - 1) * G, L / 2
    TT, OV, WAIST = .030, .022, .200                           # stone thickness, nose overhang, thickness of the slab
    s_ = R / G
    def flight(name, x0, x1, dy, zb):
        """dy = +1 climbs to the back, -1 to the front. zb = floor it starts from."""
        ys = (lambda i: Y0 + i * G) if dy > 0 else (lambda i: YL - i * G)
        p = []
        for i in range(N):                                     # riser i stands at ys(i), from step i up to step i + 1
            if i == N - 1: p += [(ys(i), zb + i * R - TT)]; break
            p += [(ys(i), zb + i * R - (TT if i else 0)), (ys(i), zb + (i + 1) * R - TT)]
        if dy > 0:
            lo = lambda y: zb + (y - Y0) * s_ - WAIST * math.hypot(1, s_) + R
            y_f = Y0 + (WAIST * math.hypot(1, s_) - R) / s_ if WAIST * math.hypot(1, s_) > R else Y0
            p = [(y, z) for y, z in p] + [(YL, zb + (N - 1) * R - TT - .001), (YL, lo(YL)), (max(y_f, Y0 + .02), 0)]
        else:
            lo = lambda y: zb + (YL - y) * s_ - WAIST * math.hypot(1, s_) + R
            p = p + [(Y0, lo(Y0)), (YL, lo(YL) )]
        prism(f"{name}_body", p, x0, x1, root, plaster, plane="yz", uv=.5)
        for i in range(N - 1):
            yf, yb = ys(i), ys(i + 1); z = zb + (i + 1) * R
            a_, b_ = sorted((yf - dy * OV, yb + dy * 0))
            box(f"{name}_tread_{i+1}", (x1 - x0 + .010, b_ - a_ - .0005, TT - .0006), ((x0 + x1) / 2, (a_ + b_) / 2, z - TT / 2), root, stone, bevel=.004, seg=2, uv=.9)
            for k in range(2): box(f"{name}_grip_{i+1}_{k+1}", (x1 - x0 - .12, .010, .0016), ((x0 + x1) / 2, yf + dy * (.012 + .018 * k), z - .0002), root, strip_, bevel=0)
    flight("lower", -XO, -XI, 1, 0)
    flight("upper", XI, XO, -1, N * R)
    ZL = N * R
    box("landing_slab", (2 * XO, LAND - .0004, .170), (0, YL + LAND / 2 + .0002, ZL - TT - .0852), root, plaster, bevel=0, uv=.5)
    box("landing_stone", (2 * XO + .010, LAND + OV, TT - .0006), (0, YL + (LAND - OV) / 2, ZL - TT / 2), root, stone, bevel=.004, uv=.9)
    for k in range(2): box(f"landing_grip_{k+1}", (XO - XI - .12, .010, .0016), (-(XO + XI) / 2, YL + .012 + .018 * k, ZL - .0002), root, strip_, bevel=0)
    # edge of the upper floor, where the stairs arrive
    ZT = 2 * N * R
    box("top_edge", (2 * XO, .100, .270 - .0004), (0, Y0 - .0502, ZT - TT - .1352), root, plaster, bevel=0, uv=.5)
    box("top_stone", (2 * XO + .010, .100 + OV, TT - .0006), (0, Y0 - .100 + (.100 + OV) / 2, ZT - TT / 2), root, stone, bevel=.004, uv=.9)
    for k in range(2): box(f"top_grip_{k+1}", (XO - XI - .12, .010, .0016), ((XO + XI) / 2, Y0 - .012 - .018 * k, ZT - .0002), root, strip_, bevel=0)
    # railings
    HR = .92
    def rail(name, pts, close0=True, close1=True):
        """pts = foot line of a railing. Hand rail above it, bars between; a bar every 14 cm along the plan."""
        P = [Vector(p) for p in pts]; up = Vector((0, 0, HR)); lo = Vector((0, 0, .10))
        rg = []
        for i, p in enumerate(P):
            rg.append(p + up)
        prof = rounded_rect(.052, .038, .014, 4)
        # one straight piece of rail per stretch, mitred at the corners
        rings = []
        for i, p in enumerate(P):
            d0 = (P[i] - P[i - 1]).normalized() if i else (P[1] - P[0]).normalized(); d1 = (P[i + 1] - P[i]).normalized() if i < len(P) - 1 else d0
            h0, h1 = Vector((d0.x, d0.y, 0)).normalized(), Vector((d1.x, d1.y, 0)).normalized(); t = (h0 + h1); t = t.normalized() if t.length > .1 else h0
            side = Vector((-t.y, t.x, 0)); k = 1 / max(.5, side.dot(Vector((-h0.y, h0.x, 0))))
            rings.append((p, side * k))
        loft(f"{name}_hand_rail", [[p + up + sd * u + Vector((0, 0, v)) for u, v in prof] for p, sd in rings], root, wood, smooth=40, uv=.8)
        loft(f"{name}_flat_bar", [[p + up + sd * u + Vector((0, 0, v)) for u, v in ((-.016, -.0268), (.016, -.0268), (.016, -.0188), (-.016, -.0188))] for p, sd in rings], root, steel, smooth=30)
        loft(f"{name}_low_bar", [[p + lo + sd * u + Vector((0, 0, v)) for u, v in ((-.010, -.005), (.010, -.005), (.010, .005), (-.010, .005))] for p, sd in rings], root, steel, smooth=30)
        bm = bmesh.new()
        for p, q in zip(P, P[1:]):
            h = Vector((q.x - p.x, q.y - p.y, 0)).length; n = max(1, round(h / .115))
            for i in range(n):
                if i == 0 and p is not P[0]: continue
                c = p.lerp(q, i / n) if i else p
                if i == 0: continue
                bm_box(bm, (.012, .012, HR - .10 - .0230), (c.x, c.y, c.z + .10 + (HR - .10 - .0230) / 2))
        from_bm(f"{name}_bars", bm, root, steel)
        return P
    def post(name, x, y, z0, z1): box(name, (.036, .036, z1 - z0), (x, y, (z0 + z1) / 2), root, steel, bevel=.003)
    xi = XI + .045
    def slope(y, dy, zb): return zb + R + ((y - Y0) if dy > 0 else (YL - y)) * s_     # line over the step noses
    E = .033                                                   # rails run on to the faces of their posts, which stand 5 cm past the last step
    A_, B_, C_ = Y0 + .05, YL + E, Y0 - E
    up = lambda y: slope(y, 1, 0) - .05
    dn = lambda y: slope(y, -1, ZL) - .05
    xo = XO - .045; yt, yl, yk = Y0 - .050, YL + .05, Y1 - .045
    for s, x in (("inner", -xi), ("outer", -xo)): rail(f"rail_lower_{s}", [(x, A_, up(A_)), (x, B_, up(B_))])
    for s, x in (("inner", xi), ("outer", xo)): rail(f"rail_upper_{s}", [(x, B_, dn(B_)), (x, C_, dn(C_))])
    rail("rail_turn", [(-xi, yl, ZL), (xi, yl, ZL)])
    rail("rail_landing_right", [(xo, yk, ZL), (xo, yl, ZL)])
    rail("rail_landing_left", [(-xo, yk, ZL), (-xo, yl, ZL)])
    rail("rail_landing_back", [(-xo, yk, ZL), (xo, yk, ZL)])
    if top_rail: rail("rail_top", [(-xo, yt, ZT), (-xi, yt, ZT)])
    hl, hu = up(yl) + HR + .06, dn(yl) + HR + .06
    POSTS = (("start_inner", -xi, A_, R - .0005, up(A_) + HR + .05), ("start_outer", -xo, A_, R - .0005, up(A_) + HR + .05),
                             ("turn_1", -xi, yl, ZL - .0005, hl), ("turn_2", xi, yl, ZL - .0005, hu), ("landing_1", -xo, yl, ZL - .0005, hl), ("landing_2", -xo, yk, ZL - .0005, hl),
                             ("landing_3", xo, yk, ZL - .0005, hl), ("landing_4", xo, yl, ZL - .0005, hu),
                             ("top_inner", xi, yt, ZT - .0005, ZT + HR + .06), ("top_outer", xo, yt, ZT - .0005, ZT + HR + .06), ("floor_1", -xo, yt, ZT - .0005, ZT + HR + .06), ("floor_2", -xi, yt, ZT - .0005, ZT + HR + .06))
    for nm, x, y, z0, z1 in POSTS:
        if nm.startswith("floor") and not top_rail: continue
        post(f"post_{nm}", x, y, z0, z1); box(f"post_cap_{nm}", (.044, .044, .012), (x, y, z1 + .0058), root, steel, bevel=.003)
    return Y0, YL, Y1, XO, ZL, ZT, G
