"""Ramadan lantern that stands on a table: six leaning sides of coloured glass in brass, a glass roof and a crescent on top."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from ramadan import *

a = args()
root = start("ramadan-fanous")
br, lit = gold(), warm(); N = 6; GL = [pane(n) for n in ("red", "blue", "green", "amber")]
C6 = math.cos(math.pi / N)                                      # flat side / corner


def tier(name, r0, r1, z0, z1, scheme):
    """Six leaning glass sides between two rings: r = middle to a flat side at the foot and at the top. scheme = (shape, colour) in -1..1, 0..1"""
    H = {}
    def P(i, u, v, out=0):
        an = 2 * math.pi * i / N - math.pi / 2; r = r0 + (r1 - r0) * v + out; w = r * math.tan(math.pi / N); n, t = Vector((math.cos(an), math.sin(an), 0)), Vector((-math.sin(an), math.cos(an), 0))
        return n * r + t * u * w + Vector((0, 0, z0 + (z1 - z0) * v))
    bm, bs = bmesh.new(), bmesh.new()
    for i in range(N):
        seen = set()
        for shape, c in scheme:
            f0 = [bm.verts.new(P(i, u, v, 0)) for u, v in shape]; f1 = [bm.verts.new(P(i, u, v, -.003)) for u, v in shape]; n = len(shape)
            for f in [bm.faces.new(f0), bm.faces.new(f1[::-1])] + [bm.faces.new((f0[k], f1[k], f1[(k + 1) % n], f0[(k + 1) % n])) for k in range(n)]: f.material_index = c
            for p, q in zip(shape, shape[1:] + shape[:1]):
                e = tuple(sorted((p, q)))
                if e in seen or (abs(p[0]) == abs(q[0]) == 1 and p[0] == q[0]): continue
                seen.add(e); bm_tube(bs, [P(i, *p, .0008), P(i, *q, .0008)], .0020, 6)
        bm_tube(bs, [P(i, 1, 0, .0005), P(i, 1, 1, .0005)], .0042, 8)
    from_bm(name + "_glass", bm, root, GL, smooth=0, uv=.3); from_bm(name + "_frame", bs, root, br, smooth=50, uv=.3)


def ring(name, prof, m=br):
    bm = bmesh.new(); bm_lathe(bm, [(r / C6, z) for r, z in prof], N); return from_bm(name, bm, root, m, smooth=30, uv=.3)


ring("foot_ring", [(0, .022), (.098, .022), (.104, .026), (.104, .034), (.092, .044), (.082, .048), (0, .048)])
for i in range(N):
    t = 2 * math.pi * i / N; lathe(f"foot_{i+1}", [(0, 0), (.008, 0), (.012, .006), (.010, .013), (.006, .0225), (0, .0225)], root, br, 16, loc=(.104 * math.cos(t), .104 * math.sin(t), 0), smooth=50)
SM = [([(-1, 0), (0, 0), (-1, .5)], 1), ([(0, 0), (1, 0), (1, .5)], 1), ([(-1, .5), (0, 1), (-1, 1)], 2), ([(1, .5), (1, 1), (0, 1)], 2),
      ([(0, 0), (.5, .25), (0, .5), (-.5, .25)], 3), ([(0, .5), (.5, .75), (0, 1), (-.5, .75)], 3), ([(-.5, .25), (0, .5), (-.5, .75), (-1, .5)], 0), ([(.5, .25), (1, .5), (.5, .75), (0, .5)], 0)]
tier("body", .080, .112, .048, .268, SM)
ring("waist", [(0, .266), (.112, .266), (.124, .272), (.124, .280), (.112, .286), (0, .286)])
tier("roof", .108, .052, .286, .356, [([(-1, 0), (1, 0), (0, 1)], 3), ([(-1, 0), (0, 1), (-1, 1)], 0), ([(1, 0), (1, 1), (0, 1)], 0)])
ring("neck", [(0, .354), (.054, .354), (.060, .359), (.060, .365), (.050, .370), (0, .370)])
tier("top", .044, .050, .370, .418, [([(-1, 0), (0, 0), (0, 1), (-1, 1)], 1), ([(0, 0), (1, 0), (1, 1), (0, 1)], 2)])
ring("top_ring", [(0, .416), (.052, .416), (.060, .421), (.060, .427), (.050, .432), (0, .432)])
lathe("dome", [(0, .431), (.050, .431), (.053, .442), (.047, .458), (.032, .472), (.016, .482), (.008, .494), (.010, .500), (.006, .506), (0, .508)], root, br, 36, smooth=50)
prism("crescent", crescent_pts(.030, 60, 28), -.003, .003, root, br, bevel=.0010, loc=(0, 0, .5355), uv=.3)
lathe("light", [(0, .060), (.034, .060), (.052, .160), (.052, .240), (0, .262)], root, lit, 24, smooth=50)
han = [Vector((.137 * math.sin(t), 0, .276 + .336 * math.cos(t))) for t in (math.radians(-90 + 180 * i / 36) for i in range(37))]
tube("handle", han, .0035, root, br, 8)
for s, n in ((-1, "left"), (1, "right")): cyl(f"handle_pin_{n}", .006, .034, (s * .132 - .017, 0, .276), root, br, 14, bev=.001, axis="x")
finish(a, {"02_glass": dict(direction=(-.4, -1, .1), box=((-.10, -.12, .06), (.10, -.05, .27)), lens=70), "03_top": dict(direction=(-.5, -1, .25), box=((-.09, -.07, .34), (.09, .07, .60)), lens=70)}, exposure=-.5, hero=(-.45, -1, .22))
