"""Washing machine and tumble dryer: the same cabinet, with a round door that opens onto a steel drum."""
from hotelkit import *
from lettering import letters


def machine(root, dryer=False):
    white = mat("paint_white", "#f2f2f0", .30, coat=.4); steel = mat("metal_silver", "#cfcfce", .24, metal=1); drum = mat("drum_steel", "#b9bbbd", .32, metal=1)
    black = mat("panel_black", "#17181a", .20, coat=.5); rubber = mat("rubber_grey", "#6f7274", .75); glass = mat("glass_dark" if dryer else "glass_door", "#16191c" if dryer else "#5d6b73", .05, alpha=.72 if dryer else .20)
    hole = mat("drum_holes", "#2b2c2e", .7); lit = mat("print_white", "#e9eef0", .5, emit="#cfe6ee", estr=.6); grey = mat("plastic_grey", "#c6c8c8", .5)
    W, D, H = .596, .580, .850; F, B = -D / 2, D / 2; CZ, HR = .430, .172 if not dryer else .200
    PZ = .725                                                   # foot of the control panel
    # cabinet without a front, then the front with a round hole
    t, r_ = .010, .012; yf, xo = F + .0185, W / 2; z0, z1 = .022, H - .024
    arc = lambda cx, cy, r, a0, a1: [(cx + r * math.cos(math.radians(a0 + (a1 - a0) * i / 4)), cy + r * math.sin(math.radians(a0 + (a1 - a0) * i / 4))) for i in range(5)]
    U = [(xo, yf)] + arc(xo - r_, B - r_, r_, 0, 90) + arc(-xo + r_, B - r_, r_, 90, 180) + [(-xo, yf), (-xo + t, yf)] + arc(-xo + t + .004, B - t - .004, .004, 180, 90) + arc(xo - t - .004, B - t - .004, .004, 90, 0) + [(xo - t, yf)]
    bm = bmesh.new(); bm_prism(bm, U, z0, z1, 0, "xy")         # sides and back; the front is a part of its own
    from_bm("cabinet", bm, root, white, smooth=40)
    box("bottom", (W - .022, D - .044, .010), (0, .010, .028), root, grey, bevel=0)
    rr = lambda s, z: [Vector((x, y, z)) for x, y in rounded_rect(W - s, D - s, .014, 5)]
    loft("top", [rr(.004, H - .0238), rr(0, H - .020), rr(0, H - .004), rr(.005, H)], root, white, smooth=40)
    N = 72; w2, zz0, zz1 = W / 2 - .001, .110, PZ - .002; bm = bmesh.new(); L = []
    def edge(a_):
        dx, dz = math.cos(a_), math.sin(a_); k = min((w2 / abs(dx)) if abs(dx) > 1e-6 else 9, ((zz1 - CZ) if dz > 0 else (CZ - zz0)) / max(abs(dz), 1e-6)); return (dx * k, CZ + dz * k)
    cor = [math.atan2(z - CZ, x) for x, z in ((w2, zz1), (-w2, zz1), (-w2, zz0), (w2, zz0))]
    A = [2 * math.pi * i / N for i in range(N)]
    for c in cor: c %= 2 * math.pi; A[min(range(N), key=lambda i: abs(A[i] - c))] = c
    for r in ("rect", "circ"):
        for y in (F, F + .018): L.append([bm.verts.new((edge(q)[0], y, edge(q)[1]) if r == "rect" else ((HR + .004) * math.cos(q), y, CZ + (HR + .004) * math.sin(q))) for q in A])
    for p, q in ((0, 2), (3, 1), (1, 0), (2, 3)):
        for i in range(N): bm.faces.new([L[p][i], L[p][(i + 1) % N], L[q][(i + 1) % N], L[q][i]])
    from_bm("front", bm, root, white, smooth=30)
    box("kick_panel", (W - .002, .018, .082), (0, F + .009, .066), root, white, bevel=.001)
    if dryer:
        for i in range(9): box(f"vent_{i+1}", (.200, .004, .0035), (-.130, F - .0002, .040 + i * .0062), root, hole, bevel=.0004)
        box("filter_door", (.150, .004, .058), (.190, F - .0012, .066), root, grey, bevel=.0015)
    else:
        lathe("filter_cap", [(r, -y) for r, y in ((0, 0), (.032, 0), (.032, .003), (.028, .005), (0, .005))], root, grey, 32, loc=(.225, F - .0002, .066), axis="y"); box("filter_grip", (.040, .006, .008), (.225, F - .0072, .066), root, grey, bevel=.002)
    # gasket and drum
    lathe("gasket", [(HR + .0035, .0004), (HR + .0035, .046), (HR - .020, .052), (HR - .024, .044), (HR - .010, .030), (HR - .006, .010), (HR - .002, .0004), (HR + .0035, .0004)], root, rubber, 72, loc=(0, F, CZ), axis="y", smooth=60)
    DR = .235
    lathe("drum", [(HR - .016, .056), (DR - .012, .062), (DR, .074), (DR, .440), (DR - .015, .452), (0, .440), (0, .444), (DR - .013, .456), (DR + .004, .443), (DR + .004, .072), (DR - .010, .058), (HR - .016, .052), (HR - .016, .056)], root, drum, 72, loc=(0, F, CZ), axis="y", smooth=50)
    bm = bmesh.new()
    for j in range(8):
        for i in range(48):
            q = 2 * math.pi * (i + .5 * (j % 2)) / 48; y = .10 + .044 * j
            if min(abs((q - math.radians(b) + math.pi) % (2 * math.pi) - math.pi) for b in (90, 210, 330)) < .16: continue
            c = Vector(((DR - .0006) * math.cos(q), y, (DR - .0006) * math.sin(q))); u = Vector((-math.sin(q), 0, math.cos(q)))
            bm.faces.new([bm.verts.new(c + u * .0032 * math.cos(k * math.pi / 3) + Vector((0, .0032 * math.sin(k * math.pi / 3), 0))) for k in range(6)])
    for f in bm.faces: f.normal_update(); (f.normal.dot(Vector((f.calc_center_median().x, 0, f.calc_center_median().z))) > 0) and f.normal_flip()
    box_uv(bm, 1.0, "z"); me = bpy.data.meshes.new("drum_holes"); bm.to_mesh(me); bm.free(); me.materials.append(hole); link(bpy.data.objects.new("drum_holes", me), root, (0, F, CZ))
    for k, b in enumerate((90, 210, 330)):
        q = math.radians(b); u = Vector((math.cos(q), 0, math.sin(q))); v = Vector((-u.z, 0, u.x))
        ring = lambda y, s: [Vector((0, y, 0)) + u * (DR - .001 - h * s) + v * w for w, h in ((-.034, 0), (-.020, .030), (-.008, .042), (.008, .042), (.020, .030), (.034, 0))]
        loft(f"paddle_{k+1}", [ring(.090, .5), ring(.110, 1), ring(.400, 1), ring(.430, .6)], root, drum, smooth=50, loc=(0, F, CZ))
    # door, hinged on the left
    OR = HR + .052; P = empty("door", root, (-OR - .006, F - .004, CZ)); cx = OR + .006
    lathe("door_ring", [(r, -y) for r, y in ((OR - .012, .0005), (OR, .006), (OR, .020), (OR - .006, .030), (OR - .030, .037), (HR - .022, .030), (HR - .026, .022), (HR - .026, .0005), (OR - .012, .0005))], root, white if not dryer else steel, 72, loc=(cx, 0, 0), axis="y", smooth=35, parent=P)
    lathe("door_trim", [(r, -y) for r, y in ((HR - .0265, .024), (HR - .0215, .0315), (HR - .0275, .0345), (HR - .0345, .030), (HR - .0345, .024), (HR - .0265, .024))], root, steel, 72, loc=(cx, 0, 0), axis="y", smooth=40, parent=P)
    deep = .050 if not dryer else .012; rg = HR - .0350
    prof = [(rg * math.sin(q), deep * math.cos(q) - .004) for q in (math.pi / 2 * i / 10 for i in range(11))]
    lathe("door_glass", prof + [(rg, -.026), (rg - .010, -.029), (0, -.031)], root, glass, 64, loc=(cx, 0, 0), axis="y", smooth=60, parent=P)
    box("door_grip", (.014, .012, .090), (cx + OR - .018, -.0385, 0), root, steel, bevel=.004, seg=3, parent=P)
    box("door_hinge", (.018, .010, .090), (.004, -.0005 + .0002, 0), root, steel, bevel=.002, parent=P)
    # back: a cover plate, hoses or an air pipe, and the power cord
    bm = bmesh.new(); bm_box(bm, (.340, .003, .560), (0, B + .0008, .400), bevel=.001)
    for sx in (-1, 1):
        for sz in (-1, 0, 1): bm_cyl(bm, .005, B + .0020, B + .0040, 12, c=(sx * .155, 0, .400 + .260 * sz), axis="y")
    from_bm("back_plate", bm, root, grey, smooth=35)
    if not dryer:
        cyl("water_inlet", .015, .034, (-.190, B - .008, .790), root, grey, 24, bev=.002, axis="y")
        tube("water_hose", smooth_path([(-.190, B + .020, .790), (-.190, B + .036, .770), (-.200, B + .036, .600), (-.235, B + .034, .360), (-.215, B + .032, .200)], 8), .0095, root, rubber, 14)
        cyl("water_nut", .0140, .024, (-.215, B + .032, .184), root, grey, 6, bev=.001)
        tube("drain_hose", smooth_path([(.190, B - .004, .110), (.190, B + .030, .125), (.200, B + .034, .300), (.225, B + .034, .560), (.215, B + .034, .760), (.190, B + .034, .800), (.160, B + .034, .780)], 8), .0120, root, grey, 16)
    tube("power_cord", smooth_path([(.100, B - .004, .790), (.100, B + .020, .782), (.095, B + .024, .600), (.060, B + .024, .380), (.075, B + .024, .240)], 8), .0040, root, rubber, 10)
    box("power_plug", (.024, .020, .036), (.075, B + .024, .224), root, rubber, bevel=.004, seg=3)
    for i, x in enumerate((-.006, .006)): cyl(f"power_plug_pin_{i+1}", .0022, .019, (.075 + x, B + .024, .188), root, steel, 10)
    # control panel
    box("panel", (W - .002, .0215, H - .0245 - PZ), (0, F + .0088, (PZ + H - .0245) / 2), root, white, bevel=.0025); pf = F - .0020; pz = (PZ + H - .0245) / 2
    box("display", (.150, .0030, .056), (.180, pf - .0010, pz), root, black, bevel=.0010)
    letters("display_time", "0:45" if not dryer else "1:10", .026, root, lit, (.150, pf - .0028, pz + .001))
    letters("display_text", "COTTON 40" if not dryer else "DRY COTTON", .0085, root, lit, (.215, pf - .0028, pz + .010)); letters("display_state", "READY", .0085, root, lit, (.215, pf - .0028, pz - .009))
    lathe("dial_ring", [(r, -y) for r, y in ((0, 0), (.036, 0), (.036, .002), (.032, .004), (0, .004))], root, steel, 48, loc=(.040, pf + .0002, pz), axis="y"); K = empty("dial", root, (.040, pf - .0040, pz))
    lathe("dial_knob", [(r, -y) for r, y in ((0, 0), (.027, 0), (.026, .018), (.024, .021), (0, .0215))], root, grey, 48, loc=(0, 0, 0), axis="y", parent=K); box("dial_mark", (.003, .0014, .012), (0, -.0217, .015), root, black, bevel=.0003, parent=K)
    bm = bmesh.new()
    for i in range(12):
        q = math.radians(30 * i); bm_box(bm, (.0030, .0010, .0030), (.040 + .044 * math.cos(q), pf - .0003, pz + .044 * math.sin(q)))
    from_bm("dial_dots", bm, root, rubber)
    S = empty("drawer", root, (-.200, pf, pz))
    box("drawer_front", (.170, .010, .078), (0, -.0048, 0), root, white, bevel=.003, seg=3, parent=S); box("drawer_grip", (.110, .0040, .016), (0, -.0090, -.022), root, grey, bevel=.0015, parent=S)
    bm = bmesh.new(); bm_box(bm, (.150, .170, .004), (0, .087, -.030))
    for x in (-.074, -.020, .074): bm_box(bm, (.003, .170, .050), (x, .0872, -.004))
    bm_box(bm, (.150, .003, .050), (0, .1735, -.0042)); from_bm("drawer_tray", bm, root, grey, parent=S)
    for i, (x, y) in enumerate(((-.24, -.22), (.24, -.22), (-.24, .23), (.24, .23))): cyl(f"foot_{i+1}", .020, .0235, (x, y, 0), root, black, 20, bev=.002)
