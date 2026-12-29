"""Folded linen and small bottles for shelves and carts."""
from hotelkit import *
import random


def bm_fold(bm, w, d, t, x, y, z, rnd, folds=3, mi=0):
    """One folded towel or sheet: soft layers with round folds at the front (-Y), its middle at x, y and its foot at z."""
    e = t / folds; sec = []                                    # outline in y z, bulging a little at each layer
    for k in range(folds):
        for q in range(7): a_ = -math.pi / 2 + math.pi * q / 6; sec.append((-d / 2 - e * .42 * math.cos(a_) + e * .42, e * (k + .5) + e * .485 * math.sin(a_)))
    for k in range(folds - 1, -1, -1):
        for q in range(4): a_ = math.pi / 2 - math.pi * q / 3; sec.append((d / 2 + e * .30 * math.cos(a_) - e * .30, e * (k + .5) + e * .485 * math.sin(a_)))
    ph = rnd.uniform(0, 6); R = []
    for i in range(9):
        u = i / 8 - .5; s = 1 - (.006 if i in (0, 8) else 0)
        R.append([bm.verts.new((x + u * w, y + p * s + .0012 * math.sin(5 * u + ph), z + max(0, q * s + .0010 * math.sin(7 * u + ph) * (q / t)))) for p, q in sec])
    n = len(sec); fs = []
    for a_, b_ in zip(R, R[1:]):
        for i in range(n): fs.append(bm.faces.new([a_[i], a_[(i + 1) % n], b_[(i + 1) % n], b_[i]]))
    half = [(i, n - 1 - i) for i in range(n)]
    for r, sx in ((R[0], -1), (R[-1], 1)):                                    # the ends show the layers
        f = 7 * folds; b = 4 * folds; c = []
        for k in range(folds):
            front = r[7 * k:7 * k + 7]; back = r[f + 4 * (folds - 1 - k):f + 4 * (folds - 1 - k) + 4]
            lp = front + back; cy, cz = sum(v.co.y for v in lp) / 11, sum(v.co.z for v in lp) / 11; my, mz = max(abs(v.co.y - cy) for v in lp), max(abs(v.co.z - cz) for v in lp)
            cap = [bm.verts.new((v.co.x + sx * .003, cy + (v.co.y - cy) * (1 - .002 / my), cz + (v.co.z - cz) * (1 - min(.002, mz * .35) / mz))) for v in lp]
            for i in range(11): fs.append(bm.faces.new([lp[i], lp[(i + 1) % 11], cap[(i + 1) % 11], cap[i]]))
            fs.append(bm.faces.new(cap))
            if k: fs.append(bm.faces.new([r[7 * k - 1], r[7 * k], r[f + 4 * (folds - 1 - k) + 3], r[f + 4 * (folds - k)]]))
    for g in fs: g.material_index = mi


def pile(name, w, d, t, n, x, y, z, root, m, seed=1, folds=3, parent=None):
    rnd = random.Random(seed); bm = bmesh.new()
    for i in range(n): bm_fold(bm, w * rnd.uniform(.98, 1), d * rnd.uniform(.98, 1), t, x + rnd.uniform(-.003, .003), y + rnd.uniform(-.003, .003), z + i * (t + .0004), rnd, folds)
    return from_bm(name, bm, root, m, smooth=60, uv=1.2, parent=parent)


def bottle(name, x, y, z, r, h, root, body, cap, parent=None, spray=False, label=None):
    """A round bottle with a cap, or with a spray head that points to -Y."""
    lathe(name, [(0, 0), (r * .92, 0), (r, r * .10), (r, h * .62), (r * .92, h * .72), (r * .45, h * .82), (r * .34, h * .85), (r * .34, h * .90), (0, h * .90)], root, body, 28, loc=(x, y, z), smooth=50, parent=parent)
    if label: lathe(name + "_label", [(r + .0004, h * .16), (r + .0008, h * .16), (r + .0008, h * .52), (r + .0004, h * .52), (r + .0004, h * .16)], root, label, 28, loc=(x, y, z), parent=parent)
    cyl(name + "_cap", r * .42, h * .10, (x, y, z + h * .86), root, cap, 20, bev=r * .05, parent=parent)
    if spray:
        box(name + "_head", (r * .60, r * 1.9, r * .62), (x, y - r * .35, z + h * .99), root, cap, bevel=r * .12, seg=3, parent=parent)
        prism(name + "_trigger", [(-r * .95, -r * 1.35), (-r * .75, -r * 1.4), (-r * .55, -r * .2), (-r * .95, -r * .2)], -r * .16, r * .16, root, cap, plane="yz", bevel=r * .04, loc=(x, y, z + h * .99), parent=parent)
