"""White terry bath mat with a woven border, laid flat in front of the shower. Lies on z = 0; the long side is along X."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
from mathutils import noise
a = args(); root = start("bath-mat")
towel = mat("fabric_towel", "#f3f1ea", .95, normal="linen_n.jpg", nstr=1.1, sheen=.35); band = mat("fabric_band", "#cdbb9c", .9, normal="linen_n.jpg", nstr=.6)
W, D, T = .750, .480, .011; NX, NY = 75, 48
def h(x, y):                                                # thick in the field, thin in the woven band and at the hem
    e = min(W / 2 - abs(x), D / 2 - abs(y)); k = min(1, max(0, e / .006)); s = lambda a_, b_: max(0, min(1, (e - a_) / b_)); g = s(.040, .004) * (1 - s(.062, .004))
    return .0030 + (T - .0030) * k ** .5 - .0045 * g + .0010 * noise.noise(Vector((x * 60, y * 60, 0))) * k * (1 - g) + .0016 * noise.noise(Vector((x * 7, y * 7, 3))) * k
xs = sorted({round(-W / 2 + W * i / NX, 5) for i in range(NX + 1)}); ys = [-D / 2 + D * j / NY for j in range(NY + 1)]
bm = bmesh.new(); r = .018
def rnd(x, y):
    cx, cy = W / 2 - r, D / 2 - r
    if abs(x) > cx and abs(y) > cy:
        dx, dy = abs(x) - cx, abs(y) - cy; m = max(dx, dy); l = math.hypot(dx, dy) or 1; x, y = math.copysign(cx + dx / l * m, x), math.copysign(cy + dy / l * m, y)
    return x, y
V = [[bm.verts.new((*rnd(x, y), h(x, y))) for y in ys] for x in xs]
for i in range(len(xs) - 1):
    for j in range(NY): f = bm.faces.new((V[i][j], V[i + 1][j], V[i + 1][j + 1], V[i][j + 1])); x, y = (xs[i] + xs[i + 1]) / 2, (ys[j] + ys[j + 1]) / 2; e = min(W / 2 - abs(x), D / 2 - abs(y)); f.material_index = int(.044 < e < .060)
edge = [V[i][0] for i in range(len(xs))] + [V[-1][j] for j in range(1, NY + 1)] + [V[i][NY] for i in range(len(xs) - 2, -1, -1)] + [V[0][j] for j in range(NY - 1, 0, -1)]
low = [bm.verts.new((v.co.x, v.co.y, 0)) for v in edge]; n = len(edge)
for i in range(n): bm.faces.new((edge[i], low[i], low[(i + 1) % n], edge[(i + 1) % n]))
bm.faces.new(low[::-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
from_bm("mat", bm, root, [towel, band], smooth=60, uv=.25)
finish(a, {"02_corner": dict(direction=(-.6, -1, .8), box=((-.38, -.24, 0), (-.18, -.08, .02)), lens=70)}, hero=(-.5, -1, .8))
