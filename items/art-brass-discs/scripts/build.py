"""Wall sculpture: eleven hammered discs in brass, bronze and cream on thin rods, one in front of the other."""
import sys, os, random
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from artframes import *

a = args(); root = start("art-brass-discs")
brass = mat("metal_brass", "#b8935a", .34, metal=1); bronze = mat("metal_bronze_dark", "#6e4f38", .42, metal=1); cream = mat("paint_cream", "#e6dcc8", .55); steel = mat("metal_black", "#2a2725", .5, metal=1)
# x, z of the middle, radius, how far the disc stands off the wall, material
D = [(-.47, .30, .150, .030, bronze), (-.26, .47, .165, .052, brass), (-.29, .20, .115, .070, cream), (-.06, .30, .190, .034, bronze), (.03, .54, .105, .060, cream), (.13, .16, .120, .064, brass),
     (.24, .40, .175, .050, cream), (.40, .22, .105, .034, bronze), (.47, .46, .135, .072, brass), (-.52, .52, .080, .062, cream), (.61, .28, .085, .056, brass)]
rs = random.Random(5)
for i, (x, z, r, off, m) in enumerate(D):
    bm = bmesh.new(); nr, nt = 16, 72; hits = [(rs.uniform(0, 2 * math.pi), r * math.sqrt(rs.random()), rs.uniform(.010, .020)) for _ in range(int(3200 * r))]; H_ = [(q * math.cos(t), q * math.sin(t), s) for t, q, s in hits]
    def front(px, pz):
        q = math.hypot(px, pz) / r; y = .014 * (1 - q * q)      # a shallow bowl, open towards the room
        for hx, hz, s in H_:
            d2 = (px - hx) ** 2 + (pz - hz) ** 2
            if d2 < s * s: y += .0007 * (1 - d2 / (s * s)) ** 2
        return y
    F, B = [], []
    for k in range(1, nr + 1):
        q = r * k / nr; pts = [(q * math.cos(2 * math.pi * t / nt), q * math.sin(2 * math.pi * t / nt)) for t in range(nt)]
        F.append([bm.verts.new((px, front(px, pz), pz)) for px, pz in pts]); B.append([bm.verts.new((px, .014 * (1 - (q / r) ** 2) + .0028, pz)) for px, pz in pts])
    c, d = bm.verts.new((0, front(0, 0), 0)), bm.verts.new((0, .0168, 0))
    for t in range(nt):
        u = (t + 1) % nt; bm.faces.new((c, F[0][t], F[0][u])); bm.faces.new((d, B[0][u], B[0][t]))
        for G in (F, B):
            for p, q in zip(G, G[1:]): bm.faces.new((p[t], q[t], q[u], p[u]) if G is F else (p[u], q[u], q[t], p[t]))
        bm.faces.new((F[-1][t], B[-1][t], B[-1][u], F[-1][u]))
    from_bm(f"disc_{i + 1}", bm, root, m, loc=(x, -off - .0150, z), smooth=60, uv=.3)
    rod(f"rod_{i + 1}", .0045, off - .0010, (x, -(off + .0010) / 2 - .0010, z), root, steel, 14, axis="y")
for n, p, q in (("low", (-.50, .24), (.63, .24)), ("high", (-.54, .47), (.50, .47))):
    tube(f"rail_{n}", [(p[0], -.0050, p[1]), (q[0], -.0050, q[1])], .0040, root, steel, 10)
for i, (x, z, *_) in enumerate(D):                     # from every disc to the nearer rail
    zr = .24 if abs(z - .24) < abs(z - .47) else .47
    if abs(z - zr) > .012: tube(f"arm_{i + 1}", [(x, -.0050, z), (x, -.0050, zr)], .0030, root, steel, 8)
for i, (x, z) in enumerate(((-.38, .47), (.36, .47), (-.18, .24), (.52, .24))): rod(f"wall_plate_{i + 1}", .014, .0030, (x, -.0016, z), root, steel, 20, axis="y")
both_sides("disc_1", "disc_2", "disc_3", "disc_4", "disc_5", "disc_6", "disc_7", "disc_8", "disc_9", "disc_10", "disc_11")
finish(a, {"02_closeup_hammered": dict(direction=(.4, -1, .25), box=((-.1, -.1, .1), (.28, 0, .42)), lens=70), "03_side": dict(direction=(1, -.35, .15), box=((-.6, -.09, 0), (.7, 0, .65)), lens=60)}, hero=(-.45, -1, .15), lift=1.2)
