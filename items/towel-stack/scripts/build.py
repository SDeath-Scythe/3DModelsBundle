"""Towels: a folded stack of white towels with two rolled ones on top."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "_shared"))
from hotelkit import *
a = args()
root = start("towel-stack")
towel = mat("fabric_towel", "#f4f2ec", .97, tex=None, normal="velvet_n.jpg", nstr=.7, sheen=.5)
band = mat("fabric_band", "#dedacf", .9, normal="linen_n.jpg", nstr=.3)
import random
rnd = random.Random(5)
def cloth(name, rings, P):
    """Skin over the rings of a long folded or rolled strip. Each end is closed along the strip itself, a little rounded, so the layers show."""
    bm = bmesh.new(); R = [[bm.verts.new(p) for p in r] for r in rings]; n = len(R[0]); m = n // 2
    for a_, b_ in zip(R, R[1:]):
        for i in range(n): bm.faces.new([a_[i], a_[(i + 1) % n], b_[(i + 1) % n], b_[i]])
    for r, o in ((R[0], -.0030), (R[-1], .0030)):
        c = [bm.verts.new((r[i].co + r[n - 1 - i].co) / 2 + Vector((o, 0, 0))) for i in range(m)]
        for i in range(m - 1):
            bm.faces.new([r[i], r[i + 1], c[i + 1], c[i]]); bm.faces.new([c[i], c[i + 1], r[n - 2 - i], r[n - 1 - i]])
        bm.faces.new([r[0], c[0], r[n - 1]]); bm.faces.new([r[m - 1], r[m], c[m - 1]])
    from_bm(name, bm, root, towel, smooth=70, uv=3, parent=P)
def folded(name, w, d, t, z, folds, jx=0, ang=0):
    """A towel folded over itself: one strip that goes back and forth. The front shows the round folds, the sides the layers."""
    P = empty(name, root, (jx, 0, z)); P.rotation_euler.z = math.radians(ang)
    e = t / folds; g = e * .06; mid = []                       # centre line in the y z plane
    for k in range(folds):
        zz = e * (k + .5); s = 1 if k % 2 == 0 else -1
        yy = [s * (-d / 2 + e / 2 + (d - e) * i / 14) for i in range(15)]
        mid += [(y, zz + .0012 * math.sin(3 * y / d + k * 2) * min(1, k)) for y in yy]
        if k < folds - 1: mid += [(s * (d / 2 - e / 2) + s * e * .5 * math.sin(q), zz + e / 2 - e / 2 * math.cos(q)) for q in (math.pi / 5 * j for j in range(1, 5))]
    h = (e - g) / 2; up, dn = [], []
    for i, (y, zz) in enumerate(mid):
        a_, b_ = mid[max(0, i - 1)], mid[min(len(mid) - 1, i + 1)]; t_ = Vector((b_[0] - a_[0], b_[1] - a_[1])).normalized(); n_ = Vector((-t_.y, t_.x))
        up.append((y + n_.x * h, zz + n_.y * h)); dn.append((y - n_.x * h, zz - n_.y * h))
    sec = up + dn[::-1]
    xs = [-w / 2, *[-w / 2 + .006 + (w - .012) * i / 14 for i in range(15)], w / 2]
    rings = []
    for i, x in enumerate(xs):
        k = min(i, 16 - i); r = .0025 if k == 0 else 0
        rings.append([Vector((x + (.0010 * math.sin(60 * y + z)), y * (1 + .004 * math.sin(9 * x)), max(z * (1 - (.05 if k == 0 else 0)) + .0009 * math.sin(14 * x + 5 * y) * (z / t), 0))) for y, z in sec])
    cloth(f"{name}_cloth", rings, P)
    # woven band near the front edge of the top layer
    yb = -d / 2 + .055
    loft(f"{name}_band", [[Vector((x, y, t - g / 2 + zz + .0009 * math.sin(14 * x + 5 * y))) for y, zz in ((yb, -.001), (yb + .028, -.001), (yb + .027, .0011), (yb + .001, .0011))] for x in [-w / 2 + .0070 + (w - .0140) * i / 16 for i in range(17)]], root, band, smooth=40, uv=3, parent=P)
    return z + t
z = 0
for i, (w_, d_, t_, f_) in enumerate(((.400, .300, .064, 3), (.396, .296, .062, 3), (.392, .292, .060, 3))): z = folded(f"towel_{i+1}", w_, d_, t_, z, f_, jx=rnd.uniform(-.004, .004), ang=rnd.uniform(-1.6, 1.6)) - .0006
def rolled(name, x, y, z, L, ang, turns=3.4, e=.0105):
    """A small towel rolled up: a spiral pushed along its length."""
    P = empty(name, root, (x, y, z)); P.rotation_euler.z = math.radians(ang)
    N = int(turns * 26); r0 = .0035
    mid = [((r0 + e * th / (2 * math.pi)) * math.cos(-th + 2.0), (r0 + e * th / (2 * math.pi)) * math.sin(-th + 2.0)) for th in [2 * math.pi * turns * i / N for i in range(N + 1)]]
    h = e * .45; up, dn = [], []
    for i, (u, v) in enumerate(mid):
        a_, b_ = mid[max(0, i - 1)], mid[min(N, i + 1)]; t_ = Vector((b_[0] - a_[0], b_[1] - a_[1])).normalized(); n_ = Vector((-t_.y, t_.x))
        up.append((u + n_.x * h, v + n_.y * h)); dn.append((u - n_.x * h, v - n_.y * h))
    sec = up + dn[::-1]; low = min(q[1] for q in sec)
    rings = [[Vector((xx + .0014 * math.sin(40 * u + i), u * k, (v - low) * k)) for u, v in sec] for i, (xx, k) in enumerate(((-L / 2, .985), (-L / 2 + .004, 1), (-L / 4, 1.004), (0, .998), (L / 4, 1.004), (L / 2 - .004, 1), (L / 2, .985)))]
    cloth(f"{name}_cloth", rings, P)
rolled("roll_1", -.004, -.052, z - .0012, .30, 2); rolled("roll_2", .004, .045, z - .0012, .30, -2)
finish(a, {
    "02_closeup_folds": dict(direction=(-1, -.8, .3), box=((-.21, -.16, 0), (-.05, .0, .19)), lens=70),
    "03_closeup_rolls": dict(direction=(-1, -.25, .3), box=((-.17, -.11, .17), (-.10, .10, .28)), lens=70),
}, hero=(-.7, -1, .5))
