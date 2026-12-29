"""Meeting table, 1.8 x 0.8 m, with a white top and a pleated cloth skirt. The staff side stays open."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *

W, D, H = 1.80, .80, .75

a = args()
root = start("meeting-table")
top = mat("laminate_white", "#f3f2ee", .35, coat=.2)
cloth = mat("cloth_burgundy", "#6b1f2c", .85, normal="linen_n.jpg", nstr=.3, sheen=.25)
steel = mat("metal_silver", "#cfcfce", .22, metal=1)
edge = mat("plastic_grey", "#a5a4a1", .5)
box("top", (W, D, .025), (0, 0, H - .0125), root, top, bevel=.003, seg=3)
for sx, s in ((-1, "left"), (1, "right")):
    for sy, q in ((-1, "front"), (1, "back")): cyl(f"leg_{s}_{q}", .0160, H - .0330, (sx * (W / 2 - .10), sy * (D / 2 - .10), .0070), root, steel, 24)
    for sy, q in ((-1, "front"), (1, "back")): cyl(f"glide_{s}_{q}", .0190, .0068, (sx * (W / 2 - .10), sy * (D / 2 - .10), 0), root, edge, 24, bev=.001)
    box(f"rail_{s}", (.020, D - .236, .035), (sx * (W / 2 - .10), 0, H - .0435), root, steel, bevel=.001)
for sy, q in ((-1, "front"), (1, "back")): box(f"rail_{q}", (W - .236, .020, .035), (0, sy * (D / 2 - .10), H - .0435), root, steel, bevel=.001)
# skirt: one pleated cloth round the front and both sides
x1, y0, y1, r = W / 2 + .0040, -D / 2 - .0040, D / 2 - .02, .03
path, nrm = [], []
def seg(p, q, n, nn):
    for i in range(n): path.append(p.lerp(q, i / n)); nrm.append(nn)
seg(Vector((-x1, y1, 0)), Vector((-x1, y0 + r, 0)), 210, Vector((-1, 0, 0)))
for i in range(12): t = math.pi + math.pi / 2 * i / 12; path.append(Vector((-x1 + r + r * math.cos(t), y0 + r + r * math.sin(t), 0))); nrm.append(Vector((math.cos(t), math.sin(t), 0)))
seg(Vector((-x1 + r, y0, 0)), Vector((x1 - r, y0, 0)), 520, Vector((0, -1, 0)))
for i in range(12): t = -math.pi / 2 + math.pi / 2 * i / 12; path.append(Vector((x1 - r + r * math.cos(t), y0 + r + r * math.sin(t), 0))); nrm.append(Vector((math.cos(t), math.sin(t), 0)))
seg(Vector((x1, y0 + r, 0)), Vector((x1, y1, 0)), 210, Vector((1, 0, 0))); path.append(Vector((x1, y1, 0))); nrm.append(Vector((1, 0, 0)))
L = [0]
for p, q in zip(path, path[1:]): L.append(L[-1] + (q - p).length)
PL = .046                                               # one pleat
def off(s, k):                                          # k = 0 at the bottom, 1 at the top
    u = s / PL + .10 * noise.noise(Vector((s * 3, k * 1.2, 0))) * (1 - k); f = u - math.floor(u)
    saw = f / .80 if f < .80 else (1 - f) / .20
    return (.0030 + .0110 * (1 - k) ** .8) * saw + .004 * (1 - k)
Zs = [.012, .10, .22, .36, .50, .62, .70, H - .010]
bm = bmesh.new(); inn, out_ = [], []
for z in Zs:
    k = (z - Zs[0]) / (Zs[-1] - Zs[0])
    out_.append([bm.verts.new((p + n * (off(s, k) + .0012)).to_tuple()[:2] + (z,)) for p, n, s in zip(path, nrm, L)])
    inn.append([bm.verts.new((p + n * off(s, k)).to_tuple()[:2] + (z,)) for p, n, s in zip(path, nrm, L)])
N = len(path)
for g, fl in ((out_, 0), (inn, 1)):
    for a0, a1 in zip(g, g[1:]):
        for i in range(N - 1): q = (a0[i], a0[i + 1], a1[i + 1], a1[i]); bm.faces.new(q[::-1] if fl else q)
for i in range(N - 1): bm.faces.new((out_[0][i + 1], out_[0][i], inn[0][i], inn[0][i + 1])); bm.faces.new((out_[-1][i], out_[-1][i + 1], inn[-1][i + 1], inn[-1][i]))
for i, fl in ((0, 0), (N - 1, 1)):
    for k in range(len(Zs) - 1): q = (out_[k][i], out_[k + 1][i], inn[k + 1][i], inn[k][i]); bm.faces.new(q[::-1] if fl else q)
from_bm("skirt", bm, root, cloth, uv=.3, smooth=50)
# band that holds the skirt under the edge of the top
B = [p + n * .0085 for p, n in zip(path, nrm)]
bm = bmesh.new(); rows = []
for p, n in zip(path[::3] + [path[-1]], nrm[::3] + [nrm[-1]]):
    rows.append([bm.verts.new((p.x + n.x * o, p.y + n.y * o, z)) for o, z in ((.0048, H - .046), (.0068, H - .046), (.0068, H - .0060), (.0048, H - .0060))])
for a0, a1 in zip(rows, rows[1:]):
    for k in range(4): bm.faces.new((a0[k], a1[k], a1[(k + 1) % 4], a0[(k + 1) % 4]))
bm.faces.new(rows[0]); bm.faces.new(rows[-1][::-1])
from_bm("skirt_band", bm, root, cloth, uv=.3, smooth=30)

finish(a, {
    "02_closeup_pleats": dict(direction=(-.7, -1, .3), box=((-.95, -.45, .45), (-.5, -.2, .76)), lens=65),
    "03_open_side": dict(direction=(.4, 1, .35), box=((-.9, 0, 0), (.9, .4, .75)), lens=55),
}, hero=(-.5, -1, .4))
