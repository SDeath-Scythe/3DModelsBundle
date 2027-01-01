"""Painted steel, vents, bolts and cables for the machines on the roof and the things of the front office."""
from hotelkit import *
from play import holed, text, rr, round_, area
import random

def steel(k="grey"): return mat("steel_" + k, dict(grey="#b9bcbc", light="#e4e5e2", dark="#3a3f44", green="#4f6f62", black="#1e2023")[k], .42, metal=.15, coat=.15)
def zinc(): return mat("zinc", "#c9ccce", .38, metal=.9)
def alu(): return mat("aluminium", "#d5d7d9", .32, metal=.9)
def rubber(): return mat("rubber_black", "#17181a", .75)
def glow(k, c, e=3): return mat("glow_" + k, c, .4, emit=c, estr=e)


def louvre(name, w, h, c, root, m, n, d=.030, tilt=35, back=None, turn=0, parent=None):
    """A vent of n sloping strips in a frame, facing the front (-y), on the middle c; a dark sheet lies behind it."""
    M = Matrix.Translation(c) @ Matrix.Rotation(math.radians(turn), 4, "Z"); f = .022; bm = bmesh.new()
    def put(size, at, rx=0):
        b = bmesh.new(); bmesh.ops.create_cube(b, size=1); b.transform(M @ Matrix.Translation(at) @ Matrix.Rotation(math.radians(rx), 4, "X") @ Matrix.Diagonal((*size, 1))); me = bpy.data.meshes.new("t"); b.to_mesh(me); b.free(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    for s in (-1, 1): put((f, d, h), (s * (w - f) / 2, 0, 0)); put((w - 2 * f - .0006, d - .0006, f), (0, 0, s * (h - f) / 2))
    p = (h - 2 * f) / n
    for i in range(n): put((w - 2 * f - .0006, .0030, p * 1.08), (0, .001, -h / 2 + f + p * (i + .5)), -tilt)
    from_bm(name, bm, root, m, smooth=30, parent=parent)
    if back: b = box(name + "_dark", (w - .010, .004, h - .010), (0, 0, 0), root, back, bevel=0, parent=parent); b.matrix_local = M @ Matrix.Translation((0, d / 2 + .0024, 0))


def bolts(name, pts, r, h, root, m, axis="z", parent=None):
    """Hexagon heads on a list of places, as one part. axis is the way they point."""
    bm = bmesh.new(); Q = Matrix.Identity(4) if axis == "z" else Matrix.Rotation(math.pi / 2, 4, "X") if axis == "-y" else Matrix.Rotation(-math.pi / 2, 4, "X") if axis == "y" else Matrix.Rotation((1 if axis == "x" else -1) * math.pi / 2, 4, "Y")
    for p in pts: bmesh.ops.create_cone(bm, cap_ends=True, segments=6, radius1=r, radius2=r * .94, depth=h, matrix=Matrix.Translation(p) @ Q @ Matrix.Translation((0, 0, h / 2)))
    return from_bm(name, bm, root, m, smooth=20, parent=parent)


def coil(name, w, h, c, root, m, turn=0, n=40, parent=None):
    """The thin fins of a cooler: many upright strips on a dark sheet."""
    M = Matrix.Translation(c) @ Matrix.Rotation(math.radians(turn), 4, "Z"); bm = bmesh.new()
    for i in range(n):
        b = bmesh.new(); bmesh.ops.create_cube(b, size=1); b.transform(M @ Matrix.Translation((-w / 2 + w * (i + .5) / n, 0, 0)) @ Matrix.Diagonal((.0040, .012, h, 1))); me = bpy.data.meshes.new("t"); b.to_mesh(me); b.free(); bm.from_mesh(me); bpy.data.meshes.remove(me)
    from_bm(name, bm, root, m, smooth=20, parent=parent); d = box(name + "_dark", (w - .002, .006, h - .004), (0, 0, 0), root, rubber(), bevel=0, parent=parent); d.matrix_local = M @ Matrix.Translation((0, .0062, 0))


def fan(name, R_, c, root, parent=None):
    """A big fan under a round wire guard, seen from above. Its blades turn in a part of their own."""
    lathe(name + "_ring", [(R_, 0), (R_ + .030, 0), (R_ + .030, .060), (R_ + .018, .078), (R_, .078), (R_, 0)], root, steel("dark"), 72, loc=c, parent=parent); lathe(name + "_well", [(0, .0004), (R_ - .002, .0004), (R_ - .002, .0060), (0, .0060)], root, rubber(), 64, loc=c, parent=parent)
    p = empty(name, root if parent is None else parent, (c[0], c[1], c[2] + .038)); bm = bmesh.new()
    for k in range(5):
        G = {}
        for s in (0, 1):
            for i in range(5):
                q = .06 + (R_ - .075) * i / 4; a0 = 2 * math.pi * k / 5 + .12 * i; w = .50 - .030 * i
                for j in range(4): t = a0 + w * (j / 3 - .5); G[s, i, j] = bm.verts.new((q * math.cos(t), q * math.sin(t), .022 * (j / 3 - .5) + .003 * s))
        for i in range(4):
            for j in range(3): bm.faces.new((G[0, i, j], G[0, i, j + 1], G[0, i + 1, j + 1], G[0, i + 1, j])); bm.faces.new((G[1, i, j], G[1, i + 1, j], G[1, i + 1, j + 1], G[1, i, j + 1]))
            for j in (0, 3): bm.faces.new((G[0, i, j], G[0, i + 1, j], G[1, i + 1, j], G[1, i, j]))
        for j in range(3):
            for i in (0, 4): bm.faces.new((G[0, i, j], G[0, i, j + 1], G[1, i, j + 1], G[1, i, j]))
    from_bm(name + "_blades", bm, root, steel("grey"), smooth=50, parent=p); lathe(name + "_hub", [(0, -.020), (.075, -.020), (.075, .016), (.060, .024), (0, .026)], root, steel("dark"), 36, parent=p); g = bmesh.new(); z = c[2] + .0830
    for i in range(7): q = .05 + (R_ - .03) * i / 6 * .98; bm_ring(g, q, (c[0], c[1], z), .0022)
    from_bm(name + "_guard", g, root, steel("black"), smooth=60, parent=parent)
    for i in range(8): t = math.pi / 4 * i + .2; tube(f"{name}_spoke_{i+1}", [(c[0] + .045 * math.cos(t), c[1] + .045 * math.sin(t), z + .0040), (c[0] + (R_ + .012) * math.cos(t), c[1] + (R_ + .012) * math.sin(t), z - .0035)], .0024, root, steel("black"), 6, parent=parent)


def bm_ring(bm, R_, c, r, n=56, k=6):
    V = [[bm.verts.new((c[0] + (R_ + r * math.cos(u)) * math.cos(t), c[1] + (R_ + r * math.cos(u)) * math.sin(t), c[2] + r * math.sin(u))) for u in (2 * math.pi * j / k for j in range(k))] for t in (2 * math.pi * i / n for i in range(n))]
    for a, b in zip(V, V[1:] + V[:1]):
        for j in range(k): bm.faces.new((a[j], b[j], b[(j + 1) % k], a[(j + 1) % k]))


def led_plate(name, rows, w, h, c, root, m, back, size=.03, parent=None):
    box(name, (w, .003, h), c, root, back, bevel=.0008, parent=parent)
    for i, t in enumerate(rows): text(t, size, f"{name}_words_{i+1}", root, m, (c[0], c[1] - .0024, c[2] + h * ((len(rows) - 1) / 2 - i) / len(rows)), depth=.0012, parent=parent)
