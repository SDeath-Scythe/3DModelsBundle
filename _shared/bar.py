"""Glass, bottles and metal for the bar. The bottles and their labels are invented: no brand is shown."""
from hotelkit import *
from food import *


def clear(): return mat("glass_clear", "#f4f9f8", .03, alpha=.12, double=True, coat=.6)
def solid(): return mat("glass_solid", "#e9f1f0", .03, alpha=.34, coat=.6)
def bottle_glass(): return mat("glass_bottle", "#eef4f3", .03, alpha=.10, double=True, coat=.6)
def thin(): return mat("glass_thin", "#dfe9e8", .03, alpha=.075, double=True, coat=.6)                 # round a drink: clear enough to keep its color
def rim(): return mat("glass_rim", "#eef6f5", .03, alpha=.5, coat=.6)
def steel(): return mat("steel_polished", "#cfd2d4", .16, metal=1)
def brushed(): return mat("steel_brushed", "#c6c8c9", .30, metal=1)
def brass(): return mat("brass_polished", "#c9a251", .24, metal=1)
def walnut(): return mat("wood_walnut", "#ffffff", .42, tex="wood_walnut.jpg", normal="wood_walnut_n.jpg", nstr=.3, coat=.15)
def black(): return mat("rubber_black", "#23211f", .75)
def paper(c="#efe6d2"): return mat("label_paper", c, .8)


def circle(r, z, n=64, c=(0, 0)): return [(c[0] + r * math.cos(2 * math.pi * i / n), c[1] + r * math.sin(2 * math.pi * i / n), z) for i in range(n)]


def glassware(name, out, t, root, loc=(0, 0, 0), n=64, base=None, m=None, parent=None):
    """A glass from its outer side, [(radius, height), ...] from the foot to the lip; t = how thick it is, base = how thick its floor is."""
    base = base or t * 2; z0 = out[0][1]
    inn = [(max(r - t, .0012), max(z, z0 + base)) for r, z in out[::-1]]; k = [inn[0]]
    for p in inn[1:]:
        if (p[0] - k[-1][0]) ** 2 + (p[1] - k[-1][1]) ** 2 > 1e-8: k.append(p)
    lathe(name, [(0, z0)] + out + [(out[-1][0] - t / 2, out[-1][1] + t * .4)] + k + [(0, z0 + base)], root, m or clear(), n, loc=loc, smooth=60, parent=parent)


def fill(name, out, t, z1, root, m, loc=(0, 0, 0), n=64, base=None, parent=None):
    """What stands in such a glass, up to the height z1."""
    base = (base or t * 2) + .0004; z0 = out[0][1] + base; P = []
    for (r0, a), (r1, b) in zip(out, out[1:]):
        for z in ([a] if a >= z0 else []) : P.append((r0 - t - .0004, z))
        if a < z0 < b: P.append((r0 + (r1 - r0) * (z0 - a) / (b - a) - t - .0004, z0))
        if a < z1 <= b: P.append((r0 + (r1 - r0) * (z1 - a) / (b - a) - t - .0004, z1)); break
    P = [p for p in P if p[1] <= z1 + 1e-9]
    lathe(name, [(0, z0)] + ([(P[0][0], z0)] if P[0][1] > z0 + 1e-6 else []) + P + [(0, z1)], root, m, n, loc=loc, smooth=50, parent=parent)


def bottle_round(name, prof, root, glass, drink, z1, loc=(0, 0, 0), t=.0016, n=56, parent=None):
    """A round bottle from its outer side, with the drink in it up to z1."""
    glassware(name, prof, t, root, loc, n, base=.004, m=glass, parent=parent)
    if drink: fill(name + "_drink", prof, t, z1, root, drink, loc, n, base=.004, parent=parent)


def band(name, r, z0, z1, root, m, a0=0, a1=360, t=.0005, n=56, loc=(0, 0, 0), parent=None):
    """A label round a bottle, from the angle a0 to a1 (front = 270)."""
    if a1 - a0 >= 360: return lathe(name, [(r + .0002, z0), (r + t, z0), (r + t, z1), (r + .0002, z1), (r + .0002, z0)], root, m, n, loc=loc, parent=parent)
    k = max(6, round(n * (a1 - a0) / 360)); bm = bmesh.new(); A = [math.radians(a0 + (a1 - a0) * i / k) for i in range(k + 1)]
    V = [[bm.verts.new((q * math.cos(x), q * math.sin(x), z)) for x in A] for q, z in ((r + .0002, z0), (r + t, z0), (r + t, z1), (r + .0002, z1))]
    for i in range(k):
        for a in range(4): b = (a + 1) % 4; bm.faces.new((V[a][i], V[a][i + 1], V[b][i + 1], V[b][i]))
    bm.faces.new([V[a][0] for a in range(4)][::-1]); bm.faces.new([V[a][k] for a in range(4)])
    return from_bm(name, bm, root, m, loc=loc, parent=parent)


def ice(bm, c, s, seed):
    """One ice cube with soft edges, turned a little."""
    import random
    r = random.Random(seed); k = bmesh.new(); bm_box(k, (s, s, s), (0, 0, 0), s * .16, 2)
    M = Matrix.Translation(c) @ Matrix.Rotation(r.uniform(0, 6), 4, "Z") @ Matrix.Rotation(r.uniform(-.6, .6), 4, "X") @ Matrix.Rotation(r.uniform(-.6, .6), 4, "Y")
    at = {v: bm.verts.new(M @ v.co) for v in k.verts}
    for f in k.faces: bm.faces.new([at[v] for v in f.verts])
    k.free()
