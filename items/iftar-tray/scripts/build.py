"""Round brass tray for iftar: a bowl of dates, a coffee pot with a long spout, four small cups and a little lantern."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from ramadan import *

a = args()
root = start("iftar-tray")
import random
br, dk = gold(), mat("brass_dark", "#7d5a28", .38, metal=1); wh = mat("ceramic_white", "#f0ece2", .18, coat=.5); cof = mat("coffee", "#8a5a22", .12, coat=.6); nv = navy(); rnd = random.Random(7); R = .230; T = .0062
lathe("tray", [(0, 0), (.200, 0), (.214, .004), (.224, .016), (R, .024), (R + .003, .0255), (R + .002, .028), (R - .003, .0275), (.220, .019), (.211, .0095), (.198, T - .0002), (0, T - .0002)], root, br, 96, smooth=40, uv=.3)
bm = bmesh.new()                                                # rings and a star chased into the tray
for r in (.190, .120): bm_tube(bm, [Vector((r * math.cos(2 * math.pi * i / 80), r * math.sin(2 * math.pi * i / 80), T)) for i in range(80)], .0011, 6, closed=True)
for i in range(24): t = 2 * math.pi * i / 24; bm_lathe(bm, [(.0052, 0), (.0040, .0014), (0, .0019)], 10, (.155 * math.cos(t), .155 * math.sin(t), T - .0003))
from_bm("tray_pattern", bm, root, dk, smooth=60)
BX, BY = -.075, -.060                                           # bowl of dates
lathe("bowl", [(0, 0), (.032, 0), (.034, .005), (.028, .010), (.050, .020), (.070, .036), (.077, .050), (.0785, .052), (.0765, .053), (.074, .050), (.066, .038), (.046, .025), (0, .020)], root, nv, 64, loc=(BX, BY, T), smooth=45)
lathe("bowl_rim", [(.0760, .0520), (.0788, .0512), (.0800, .0530), (.0785, .0548), (.0760, .0545), (.0760, .0520)], root, br, 64, loc=(BX, BY, T), smooth=60)
da = [mat("date_dark", "#3a1a0d", .32, coat=.35), mat("date_brown", "#5e2e14", .32, coat=.35)]
def date(name, p, turn, lean, m):
    bm = bmesh.new(); n, k = 16, 14; Rn = []; sd = rnd.random() * 50; L, r0 = .0205, .0098
    for i in range(k + 1):
        t = math.pi * i / k; row = []
        for j in range(n):
            u = 2 * math.pi * j / n; r = r0 * math.sin(t) ** .75; wr = 1 + .13 * noise.noise(Vector((3.2 * math.cos(u), 3.2 * math.sin(u), math.cos(t) * 1.1 + sd))) + .05 * math.sin(u * 5 + sd); row.append((-L * math.cos(t), r * wr * math.cos(u), r * wr * math.sin(u)))
        Rn.append(row)
    ring = [[bm.verts.new(q) for q in row] for row in Rn[1:-1]]; e0, e1 = bm.verts.new((-L, 0, 0)), bm.verts.new((L, 0, 0))
    for p_, q_ in zip(ring, ring[1:]):
        for j in range(n): bm.faces.new((p_[j], p_[(j + 1) % n], q_[(j + 1) % n], q_[j]))
    for j in range(n): bm.faces.new((e0, ring[0][(j + 1) % n], ring[0][j])); bm.faces.new((e1, ring[-1][j], ring[-1][(j + 1) % n]))
    from_bm(name, bm, root, m, loc=p, rot=(0, lean, turn), smooth=70, uv=.05)
k = 0
for n, r, z in ((5, .0, .034), (9, .050, .0475), (6, .027, .0585), (3, .011, .0725)):
    for i in range(n):
        if r == 0: x, y, t = ((0, 0), (.030, 0), (-.030, 0), (0, .030), (0, -.030))[i] + (rnd.random() * 3,)
        else: u = 2 * math.pi * i / n + .3 * n; x, y, t = r * math.cos(u), r * math.sin(u), u + math.pi / 2 + rnd.uniform(-.25, .25)
        k += 1; date(f"date_{k}", (BX + x, BY + y, T + z), t, rnd.uniform(-.16, .16), da[k % 2])
PX, PY = .075, .070                                             # coffee pot
P = smooth_path([(r, 0, z) for r, z in ((.036, 0), (.050, .012), (.054, .034), (.044, .064), (.026, .094), (.023, .112), (.031, .136), (.034, .142))], 6)
lathe("pot", [(0, .0)] + [(p.x, p.z) for p in P] + [(0, .142)], root, br, 56, loc=(PX, PY, T), smooth=60, uv=.3)
lathe("pot_bands", [(.0225, .098), (.0262, .098), (.0278, .102), (.0262, .106), (.0225, .106), (.0225, .098)], root, dk, 48, loc=(PX, PY, T), smooth=50)
lathe("pot_lid", [(0, .1415), (.036, .1415), (.036, .145), (.030, .156), (.016, .172), (.007, .184), (.0045, .192), (.0085, .199), (.0070, .207), (.0025, .213), (0, .222)], root, br, 48, loc=(PX, PY, T), smooth=50)
an = math.radians(215); ux = Vector((math.cos(an), math.sin(an), 0)); O = Vector((PX, PY, T))
rings = []                                                      # the spout: a curved beak, open at the top
C = smooth_path([(.022, 0, .098), (.040, 0, .118), (.058, 0, .140), (.082, 0, .150), (.098, 0, .144)], 5); uy = Vector((-ux.y, ux.x, 0))
for i, c in enumerate(C):
    q = i / (len(C) - 1); w = .0135 * (1 - q) + .0035; h = .021 * (1 - q) + .0035; rings.append([O + ux * c.x + Vector((0, 0, c.z)) + uy * w * math.cos(t) + (ux * -.5 + Vector((0, 0, .85))) * h * math.sin(t) for t in (2 * math.pi * j / 16 for j in range(16))])
loft("pot_spout", rings, root, br, smooth=60, uv=.3)
tube("pot_handle", [O - ux * p.x + Vector((0, 0, p.z)) for p in smooth_path([(.030, 0, .134), (.056, 0, .142), (.076, 0, .122), (.076, 0, .084), (.066, 0, .052), (.050, 0, .040)], 6)], .0050, root, br, 12)
for i, (x, y) in enumerate(((.085, -.045), (.140, -.075), (.080, -.115), (.150, -.012))):              # cups without handles
    lathe(f"cup_{i+1}", [(0, 0), (.013, 0), (.0135, .003), (.0165, .010), (.0240, .030), (.0272, .043), (.0265, .0438), (.0255, .043), (.0222, .030), (.0148, .012), (0, .008)], root, wh, 40, loc=(x, y, T), smooth=50)
    lathe(f"cup_line_{i+1}", [(.0252, .0345), (.0262, .0345), (.0272, .0385), (.0262, .0385), (.0252, .0345)], root, br, 40, loc=(x, y, T), smooth=50)
    if i < 3: lathe(f"coffee_{i+1}", [(0, .0225), (.0197, .0225), (.0202, .0240), (0, .0240)], root, cof, 32, loc=(x, y, T), smooth=40)
bm = bmesh.new(); bm_mini_lantern(bm, (0, 0, 0), .150); from_bm("lantern", bm, root, [br, pane("amber")], loc=(-.085, .095, T + .1432), smooth=30); cyl("lantern_foot", .026, .008, (-.085, .095, T - .0004), root, br, 32, bev=.002)
finish(a, {"02_dates": dict(direction=(-.4, -1, .8), box=((-.155, -.14, .01), (.005, .02, .09)), lens=70), "03_pot_and_cups": dict(direction=(.35, -1, .45), box=((.0, -.14, .01), (.18, .13, .21)), lens=65)}, hero=(-.35, -1, .62))
