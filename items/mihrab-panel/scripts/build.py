"""A niche for the front wall of a prayer room, which shows the direction to face: three pointed arches one inside the other, cream plaster and brass lines around blue and white tiles. The back is on y = 0 and the floor is z = 0."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

a = args()
root = start("mihrab-panel")
W, H, D = 1.40, 2.50, .200
pl, br, lat = mat("plaster_cream", "#efe7d6", .75), mat("brass_brushed", "#c8a45c", .28, metal=1), mat("plaster_carved", "#ffffff", .8, tex="plaster_carved.jpg", normal="plaster_carved_n.jpg", nstr=.5)
tile = mat("zellige_wall", "#ffffff", .25, tex="zellige_wall.jpg", normal="zellige_wall_n.jpg", nstr=.3, coat=.4); st = mat("marble_cream", "#ffffff", .28, tex="marble_cream.jpg", coat=.3)
N = 18
def arch(half, spring, rise, foot=.0):
    r = (half ** 2 + rise ** 2) / (2 * half); a1 = math.asin(rise / r) if rise <= r else math.pi - math.asin(rise / r); L = [(-half + r - r * math.cos(a1 * i / N), spring + r * math.sin(a1 * i / N)) for i in range(N + 1)]
    return [(-half, foot)] + L + [(-x, z) for x, z in L[-2::-1]] + [(half, foot)]
def rect_for(p, w, h):
    """The same number of points as the arch p, on the outline of a panel w wide and h high."""
    n = len(p); q = []
    for i, (x, z) in enumerate(p):
        if i in (0, n - 1): q.append((math.copysign(w / 2, x), p[0][1]))
        else:
            c = (0, 1.35); dx, dz = x - c[0], z - c[1]; k = min((w / 2) / abs(dx) if dx else 1e9, (h - c[1]) / dz if dz > 0 else 1e9); q.append((c[0] + dx * k, c[1] + dz * k))
    k = min(range(1, n - 1), key=lambda i: math.hypot(q[i][0] + w / 2, q[i][1] - h)); q[k] = (-w / 2, h); q[n - 1 - k] = (w / 2, h); return q
def ring(name, outer, inner, y0, y1, m, uv=1.0):
    bm = bmesh.new(); n = len(outer); V = [[bm.verts.new((x, y, z)) for x, z in p] for y in (y0, y1) for p in (outer, inner)]
    for i in range(n - 1):
        j = i + 1
        for q in ((V[0][i], V[0][j], V[1][j], V[1][i]), (V[2][i], V[3][i], V[3][j], V[2][j]), (V[0][i], V[2][i], V[2][j], V[0][j]), (V[1][i], V[1][j], V[3][j], V[3][i])): bm.faces.new(q)
    for i in (0, n - 1): bm.faces.new((V[0][i], V[1][i], V[3][i], V[2][i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return from_bm(name, bm, root, m, uv=uv, smooth=30)
B = .10; A1, A2, A3, A4, A5 = arch(.520, 1.52, .66, B), arch(.508, 1.52, .645, B), arch(.440, 1.50, .565, B), arch(.428, 1.50, .55, B), arch(.370, 1.48, .475, B)
ring("front", rect_for(A1, W, H), A1, -D, 0, lat, 1.0); ring("line_1", A1, A2, -D - .008, -.02, br); ring("step_1", A2, A3, -.145, -.02, pl); ring("line_2", A3, A4, -.152, -.02, br); ring("step_2", A4, A5, -.095, -.02, pl)
prism("niche_back", [(x * 1.02, z + (.004 if z > B else 0)) for x, z in A5], -.030, 0, root, tile, uv=.5)
box("base", (W + .03, D + .03, B), (0, -(D + .03) / 2, B / 2), root, st, .004); box("cap", (W + .05, D + .035, .055), (0, -(D + .035) / 2, H + .0275), root, pl, .008, 3); box("cap_line", (W + .012, D + .012, .012), (0, -(D + .012) / 2, H - .006), root, br, .001)
for i, s in enumerate((-1, 1), 1): box(f"side_line_{i}", (.014, .010, H - B - .02), (s * (W / 2 - .045), -D - .003, (H + B) / 2), root, br, .002)
# an eight-pointed star in brass over the arch
def star(r, t=.765, k=8): return [((r if i % 2 == 0 else r * t) * math.sin(math.pi * i / k), 2.335 + (r if i % 2 == 0 else r * t) * math.cos(math.pi * i / k)) for i in range(2 * k)]
prism("star", star(.062), -D - .010, -D + .004, root, br, bevel=.002); prism("star_inner", star(.036), -D - .014, -D - .008, root, pl, bevel=.0015)
finish(a, {"02_arch": dict(direction=(-.45, -1, .05), box=((-.6, -.2, 1.5), (.6, 0, 2.5)), lens=65), "03_steps": dict(direction=(-1, -.9, .1), box=((.1, -.2, .9), (.6, 0, 1.7)), lens=65)}, hero=(-.5, -1, .1))
