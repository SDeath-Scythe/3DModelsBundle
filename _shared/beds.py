"""Hotel divan beds: velvet base, mattress, duvet, a runner tied in a fan bow, pillows and cushions.
One function builds every width, so the double and the single always match."""
from hotelkit import *
from mathutils.bvhtree import BVHTree

FOOT_H, BASE_H, MAT_H = .055, .315, .235
BASE_TOP = FOOT_H + BASE_H
MAT_TOP = BASE_TOP + MAT_H
DUVET_DROP = .295              # how far the duvet hangs down: over the mattress and the top of the base
DUVET_T = .016                 # duvet thickness at the hem


def nm(*parts): return "_".join(str(p) for p in parts if p != "")


def bed(key, BW, BL=2.00, bases=2, knot=(.40, -.62), bow=1.0, divan=True, cloth=None, cushion_name="cushion_green", fine=1.0):
    """BW x BL = whole bed (metres); bases = divan halves, also pillows; knot = where the bow sits; bow = its size.
    The head end is +Y and the foot faces the front. For a bed with its own frame: divan=False leaves out the velvet base,
    knot=None the runner and its bow, and cloth=dict(...) is another material for the cushions. fine < 1 makes the net of the duvet coarser.
    Returns the root and the surface of the duvet, so that more cloth can be laid on it."""
    root = start(key)
    velvet = mat(**cloth) if cloth else mat("fabric_velvet", "#4d5a2c", .86, tex="velvet.jpg", normal="velvet_n.jpg", nstr=.35, sheen=.35)
    piping = mat("fabric_piping", "#d8d2bf", .8)
    linen = mat("fabric_white_linen", "#eceae4", .8, normal="linen_n.jpg", nstr=.10, double=True)
    mattress = mat("mattress_ticking", "#e9e7e1", .8, normal="linen_n.jpg", nstr=.2)
    black = mat("plastic_black", "#1d1b1a", .45)

    # --- divan: two bases side by side for a double, one for a single
    for sx, s in (((-1, "left"), (1, "right")) if bases == 2 else ((0, ""),)) if divan else ():
        w = BW / bases - .014
        bm = bmesh.new()
        bm_box(bm, (w, BL - .02, BASE_H), bevel=.018, seg=4)
        link_ob = from_bm(nm("base", s), bm, root, velvet, loc=(sx * BW / 4, 0, FOOT_H + BASE_H / 2), uv=.45, smooth=60)
        p = [(x, y, 0) for x, y in rounded_rect(w + .002, BL - .018, .02, 4)]
        tube(nm("base", s, "piping"), p, .0055, root, piping, 8, closed=True, loc=(sx * BW / 4, 0, FOOT_H + .012), uv=.1)
        for i, (fx, fy) in enumerate([(-1, -1), (1, -1), (-1, 1), (1, 1)]):
            lathe(nm("foot", s, i + 1), [(0, 0), (.019, 0), (.024, .004), (.024, .02), (.018, .032), (.016, FOOT_H + .004), (0, FOOT_H + .004)],
                  root, black, 20, loc=(sx * BW / 4 + fx * (w / 2 - .07), fy * (BL / 2 - .10), 0))

    # --- mattress
    bm = bmesh.new()
    bm_box(bm, (BW - .02, BL - .02, MAT_H), bevel=.05, seg=5)
    from_bm("mattress", bm, root, mattress, loc=(0, 0, BASE_TOP + MAT_H / 2 + .001), uv=.12, smooth=60)
    for z in (BASE_TOP + .035, MAT_TOP - .032):
        p = [(x, y, 0) for x, y in rounded_rect(BW - .035, BL - .035, .045, 5)]
        tube(f"mattress_piping_{'top' if z > .5 else 'low'}", p, .005, root, mattress, 8, closed=True, loc=(0, 0, z), uv=.1)


    # --- duvet: shaped cloth. Every point knows how far it lies past the mattress edge, so the drop, the folds and the
    # two gathered foot corners follow one rule and the hem stays level
    def drape():
        R = .075                                                # how round the duvet turns over the edge
        IX, IY = BW / 2 + .008 - R, BL / 2 + .004 - R           # flat part of the top, half sizes
        TOPZ = MAT_TOP + .012
        HEMZ = TOPZ - DUVET_DROP + .016
        D = R * math.pi / 2 + (TOPZ - R - HEMZ)                 # cloth from the flat part to the hem
        YE = BL / 2 - .035                                      # head end, open
        nx, ny = round(150 * fine), round(140 * fine)
        sm_ = lambda t: (lambda c: c * c * (3 - 2 * c))(max(0, min(1, t)))
        CR = .30                                                # run along the hem that one corner counts for
        def fold(s, th):
            """How far the hem waves out at run s; th = 0 to 1 through a corner, None along a straight side."""
            f = (.5 + .5 * math.sin(s * 14 + 2.2 * math.sin(s * 3.1))) * .026
            if th is not None:                                  # two soft folds take up the spare cloth
                h = .5 - .5 * math.cos(4 * math.pi * th); f += .038 * (h ** 1.2 + .42 * math.sin(math.pi * th) ** 2 * (1 - h))      # the valley between them stays shallow
            return f
        bm = bmesh.new()
        lay = bm.loops.layers.uv.new("UVMap")
        W, L = 2 * (IX + D), IY + D + YE
        G = {}
        for i in range(nx + 1):
            for j in range(ny + 1):
                x, y = -W / 2 + W * i / nx, -IY - D + L * j / ny
                ex, ey = max(0, abs(x) - IX) / D, max(0, -y - IY) / D
                sx = math.copysign(1, x)
                if ex > 0 and ey > 0:                           # corner: the square of cloth is cut round
                    u, v = ex * math.sqrt(1 - ey * ey / 2), ey * math.sqrt(1 - ex * ex / 2)
                    d, th = math.hypot(u, v) * D, math.atan2(v, u) / (math.pi / 2)
                    n = Vector((sx * u, -v)).normalized(); o = Vector((sx * IX, -IY)); s = IY + CR * th
                elif ex > 0: d, th, n, o, s = ex * D, None, Vector((sx, 0)), Vector((sx * IX, y)), -y
                elif ey > 0: d, th, n, o, s = ey * D, None, Vector((0, -1)), Vector((x, -IY)), IY + CR + (IX - sx * x)
                else: d, th, n, o, s = 0, None, Vector((0, 0)), Vector((x, y)), 0
                if d < R * math.pi / 2: out, down = R * math.sin(d / R), R * (1 - math.cos(d / R))
                else: out, down = R, R + d - R * math.pi / 2
                low = sm_((down - .045) / .20)
                tuck = 1 - sm_((y - .40) / .45)                 # hangs straight beside the bedside tables
                run = s + (0 if sx < 0 else 2.7) if ey == 0 or th is not None else s + (0 if sx < 0 else 2.7) * sm_(abs(x) / IX * 1.0)
                if ey > 0 and th is None:                       # along the foot: the run is measured from the left corner
                    k = sm_((x + IX) / (2 * IX)); run = s if x < 0 else s + 2.7
                    f = fold(IY + CR + IX + x, None) * (1 - k) + fold(IY + CR + IX - x + 2.7, None) * k
                else: f = fold(run, th)
                out += f * low * tuck + .004 * noise.noise(Vector((o.x * 5 + n.x * 3, o.y * 5 + n.y * 3, down * 4))) * low
                q = o + n * out
                flat = 1 - sm_(down / .06)
                crown = max(0, 1 - (q.x / .95) ** 4) * max(0, 1 - (q.y / 1.03) ** 4)
                puff = noise.noise(Vector((q.x * 2.6, q.y * 2.2, 7))) * .012 + noise.noise(Vector((q.x * 6 + q.y * 2, q.y * 5, 3))) * .005
                wr = noise.noise(Vector((q.x * 3 + q.y * 9, q.y * 4 - q.x * 7, 4))) * .0035
                z = TOPZ - down + flat * (crown * .022 + (puff + wr) * min(1, crown * 2)) + .005 * math.sin(s * 5 + sx) * low
                G[i, j] = bm.verts.new((q.x, q.y, z))
        for i in range(nx):
            for j in range(ny):
                c = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
                f = bm.faces.new([G[k] for k in c])
                for l, (p, q) in zip(f.loops, c): l[lay].uv = (p / nx * W / .12, q / ny * L / .12)
        ob = from_bm("duvet", bm, root, linen, keep_uv=True, smooth=180)
        so = ob.modifiers.new("so", "SOLIDIFY")
        so.thickness, so.offset = DUVET_T, 1
        sm = ob.modifiers.new("sm", "SMOOTH")
        sm.factor, sm.iterations = .5, 3
        apply_mods(ob)
        ob.data.shade_smooth()
        return ob


    sheet = drape()
    bpy.context.view_layer.update()
    bv = BVHTree.FromObject(sheet, bpy.context.evaluated_depsgraph_get())


    def top(x, y, default=MAT_TOP + .012):
        h = bv.ray_cast(Vector((x, y, 2)), Vector((0, 0, -1)))
        return h[0].z if h[0] else default


    def runner_and_bow():
        # --- runner across the foot: hangs over the left side, folds gather into a knot near the right
        KX, KY = knot
        RW, HANG = .40 * bow ** .5, .15                     # runner width, how far it hangs over the side


        def runner(nx=110, ny=44, t=.009):
            XE, R = -BW / 2 + .06, .06
            L1, L2, L3 = KX - XE, R * math.pi / 2, HANG
            LT = L1 + L2 + L3
            GL = .62 * bow                                          # length of the gathered part
            bm = bmesh.new()
            lay = bm.loops.layers.uv.new("UVMap")
            top_, bot = {}, {}
            for i in range(nx + 1):
                s_ = LT * i / nx                                    # distance from the hanging end
                k = max(0, (s_ - (LT - GL)) / GL)                 # 0 to 1 over the gathered part
                ww = 1 - .74 * k ** 1.7
                if s_ < L3: o, d = Vector((XE, 0, MAT_TOP - R - (L3 - s_))), Vector((-1, 0, 0))
                elif s_ < L3 + L2:
                    an = (s_ - L3) / R
                    o, d = Vector((XE, 0, MAT_TOP - R)), Vector((-math.cos(an), 0, math.sin(an)))
                else: o, d = Vector((XE + s_ - L3 - L2, 0, MAT_TOP - R)), Vector((0, 0, 1))
                for j in range(ny + 1):
                    v = 2 * j / ny - 1
                    y = KY + v * RW / 2 * ww + .006 * noise.noise(Vector((s_ * 3, 5, 1))) * (1 - k)
                    q = Vector((o.x, y, o.z))
                    hit = bv.ray_cast(q + d * .6, -d)
                    h = (hit[0] - q).dot(d) if hit[0] else R
                    rim = min(1, (1 - abs(v)) * 9, i * .5 + .35)
                    f = k ** 1.3 * .011 * (1 - math.cos(math.pi * (v + 1) * 6)) * min(1, (1 - abs(v)) * 5 + .25)
                    wv = .005 * (1 + noise.noise(Vector((s_ * 5, v * 2.2, 8)))) * rim
                    bot[i, j] = bm.verts.new(q + d * (h + .0022 + f * .9))
                    top_[i, j] = bm.verts.new(q + d * (h + .0022 + f + wv * .5 + .003 + (t - .003) * rim ** .5))
            def quad(V, q, flip):
                q = q[::-1] if flip else q
                f = bm.faces.new([V[k] for k in q])
                for l_, k in zip(f.loops, q): l_[lay].uv = (k[0] / nx * LT / .45, k[1] / ny * RW / .45)
            for i in range(nx):
                for j in range(ny):
                    q = [(i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1)]
                    quad(top_, q, False); quad(bot, q, True)
            ring = [(i, 0) for i in range(nx)] + [(nx, j) for j in range(ny)] + [(i, ny) for i in range(nx, 0, -1)] + [(0, j) for j in range(ny, 0, -1)]
            for p, q in zip(ring, ring[1:] + ring[:1]):
                f = bm.faces.new([bot[p], bot[q], top_[q], top_[p]])
                for l_, k in zip(f.loops, (p, q, q, p)): l_[lay].uv = (k[0] / nx * LT / .45, k[1] / ny * RW / .45)
            return from_bm("runner", bm, root, velvet, keep_uv=True, smooth=70)


        runner()
        zk = top(KX, KY)
        bm = bmesh.new()
        lay = bm.loops.layers.uv.new("UVMap")
        PL, RINGS, SPAN = 17, 7, math.radians(330)
        n = PL * 8
        def fan(i, k, s):
            t = i / n
            an = math.pi - SPAN / 2 - math.pi + SPAN * t        # opening points back at the runner (-X)
            r = (.030 + (.215 - .030) * k / RINGS) * bow
            tri = math.cos(2 * math.pi * PL * t)
            amp = (.006 + .019 * (k / RINGS) ** .8) * bow
            droop = .040 * bow * (1 - (k / RINGS)) ** 1.5 + .026 * bow
            rr = r * (1 + .05 * math.cos(2 * math.pi * PL * t) * k / RINGS + .05 * noise.noise(Vector((t * 9, 1, 2))))
            return Vector((KX + .02 + rr * math.cos(an), KY + rr * math.sin(an), zk + droop + amp * tri + (s * .0022)))
        V = {(i, k, s): bm.verts.new(fan(i, k, s)) for i in range(n + 1) for k in range(RINGS + 1) for s in (0, 1)}
        def fq(q):
            f = bm.faces.new([V[x] for x in q])
            for l_, x in zip(f.loops, q):
                l_[lay].uv = (x[0] / n * 2.6, x[1] / RINGS * .45)
        for i in range(n):
            for k in range(RINGS):
                fq([(i, k, 1), (i, k + 1, 1), (i + 1, k + 1, 1), (i + 1, k, 1)])
                fq([(i, k, 0), (i + 1, k, 0), (i + 1, k + 1, 0), (i, k + 1, 0)])
            fq([(i, 0, 0), (i, 0, 1), (i + 1, 0, 1), (i + 1, 0, 0)])
            fq([(i, RINGS, 0), (i + 1, RINGS, 0), (i + 1, RINGS, 1), (i, RINGS, 1)])
        for k in range(RINGS):
            fq([(0, k, 0), (0, k + 1, 0), (0, k + 1, 1), (0, k, 1)])
            fq([(n, k, 0), (n, k, 1), (n, k + 1, 1), (n, k + 1, 0)])
        from_bm("runner_bow", bm, root, velvet, keep_uv=True, smooth=80)
        cushion("runner_knot", .12 * bow, .10 * bow, .055 * bow, root, velvet, loc=(KX + .005, KY, zk + .062 * bow), n=16, seed=4, pinch=0, wr=.004, uv=.45)

    if knot: runner_and_bow()

    # --- pillows: two white, two green set on the diamond. They are lowered until they really touch
    def world(ob): bpy.context.view_layer.update(); return [ob.matrix_world @ v.co for v in ob.data.vertices]
    def settle(ob, press):
        """Lower the item onto the duvet, then flatten what would sink in, the way stuffing gives."""
        P = world(ob); ob.location.z -= min(p.z - top(p.x, p.y) for p in P) + press
        P = world(ob); inv = ob.matrix_world.inverted()
        for v, p in zip(ob.data.vertices, P):
            h = p.z - top(p.x, p.y)
            if h < press * 1.5:
                p.z += (.001 + (h + press) / (2.5 * press) * (1.5 * press - .001)) - h
                v.co = inv @ p


    YH = BL / 2
    for sx, s in (((-1, "left"), (1, "right")) if bases == 2 else ((0, ""),)):
        w_ = cushion(nm("pillow_white", s), .72, .48, .20, root, linen, loc=(sx * .39, YH - .155, MAT_TOP + .300), rot=(math.radians(62), 0, sx * -.03), seed=3 + (sx or 1), uv=.12, wr=.014, pinch=.05)
        settle(w_, .030)
        # diamond: turn in its own plane, then lean back on the pillow
        M = Matrix.Rotation(sx * .10, 4, "Z") @ Matrix.Rotation(math.radians(58), 4, "X") @ Matrix.Rotation(math.radians(45 + 4 * sx), 4, "Z")
        c = cushion(nm(cushion_name, s), .43, .43, .16, root, velvet, seed=9 + sx, uv=.45, wr=.008, pinch=.06)
        c.rotation_euler = M.to_euler()
        c.location = (sx * .36, YH - .42, MAT_TOP + .33)
        settle(c, .012)
        pw = world(w_); tree = BVHTree.FromPolygons(pw, [list(p.vertices) for p in w_.data.polygons])
        gap = min((h[3] for h in (tree.ray_cast(p, Vector((0, 1, 0))) for p in world(c)) if h[0]), default=0)
        c.location.y += gap - .001
    return root, bv
