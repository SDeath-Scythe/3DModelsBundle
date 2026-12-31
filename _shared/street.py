"""Shared parts for the street: ground pieces that lie flat and repeat, and simple neighbour buildings.

Ground pieces have their walking surface on z = 0 and repeat along x. A neighbour building stands on z = 0 with its front on y = 0, looking towards -Y.
Neighbours are background: windows are thin boxes joined per material, so a whole building stays light.
"""
from facade import *

asphalt = lambda: mat("asphalt", "#ffffff", .92, tex="asphalt.jpg", normal="asphalt_n.jpg", nstr=.7)
paint = lambda: mat("road_paint", "#ffffff", .75, tex="road_paint.jpg", normal="asphalt_n.jpg", nstr=.4)
brick = lambda: mat("paving_brick", "#ffffff", .85, tex="paving_brick.jpg", normal="paving_brick_n.jpg", nstr=.8)
concrete = lambda: mat("concrete_light", "#b3aea5", .9, normal="paint_n.jpg", nstr=.5)
galv = lambda: mat("metal_galvanised", "#a9acad", .42, metal=.9)
charcoal = lambda: mat("metal_charcoal", "#33373a", .45, metal=.6)


def ground(xs, ys, pick, root, mats, thick=.05, z=0):
    """A flat piece cut into cells. pick(x, y) says which material a cell has, so markings lie in the surface and nothing flickers.
    mats = {name: (material, metres per picture)}. The sides are closed with the first material."""
    xs, ys = sorted(set(xs)), sorted(set(ys)); bm = {k: bmesh.new() for k in mats}; first = next(iter(mats))
    for x0, x1 in zip(xs, xs[1:]):
        for y0, y1 in zip(ys, ys[1:]):
            b = bm[pick((x0 + x1) / 2, (y0 + y1) / 2)]
            b.faces.new([b.verts.new(p) for p in ((x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z))])
    b = bm[first]; c = [(xs[0], ys[0]), (xs[-1], ys[0]), (xs[-1], ys[-1]), (xs[0], ys[-1])]
    for p, q in zip(c, c[1:] + c[:1]): b.faces.new([b.verts.new(v) for v in ((*p, z - thick), (*q, z - thick), (*q, z), (*p, z))])
    b.faces.new([b.verts.new((*p, z - thick)) for p in c[::-1]])
    for k, b in bm.items():
        bmesh.ops.remove_doubles(b, verts=b.verts, dist=1e-5); b.normal_update()
        lay_ = b.loops.layers.uv.new("UVMap"); s = mats[k][1]
        for f in b.faces:
            up = abs(f.normal.z) > .5
            for l in f.loops: v = l.vert.co; l[lay_].uv = (v.x / s, v.y / s) if up else ((v.x + v.y) / s, v.z / s)
        me = bpy.data.meshes.new(k); b.to_mesh(me); b.free(); me.materials.append(mats[k][0]); link(bpy.data.objects.new(k, me), root)


class House:
    """A neighbour building: walls with openings on any side, and everything else as boxes joined per material."""
    def __init__(self, w, d, root): self.w, self.d, self.root, self.bm, self.n = w, d, root, {}, 0; self.side("front")

    def side(self, name):
        """What follows is drawn as if you stand in front of this side: x along it, y = 0 its face."""
        a, x, y, self.len = {"front": (0, 0, 0, self.w), "right": (90, self.w / 2, self.d / 2, self.d), "back": (180, 0, self.d, self.w), "left": (-90, -self.w / 2, self.d / 2, self.d)}[name]
        self.name, self.M = name, Matrix.Translation((x, y, 0)) @ Matrix.Rotation(math.radians(a), 4, "Z"); return self

    def wall(self, h, m, holes=(), z0=0, w=None, x=0, y0=0):
        inset = T if self.name in ("left", "right") else 0; w = w or self.len - 2 * inset; self.n += 1
        o = wall(f"wall_{self.name}_{self.n}", w, h, self.root, m, holes, z0=z0, x=x, y0=y0, y1=y0 + T); o.data.transform(self.M); return o

    def add(self, m, draw):
        """Draw something on its own, turn it to this side, then join it to the rest of its material."""
        t = bmesh.new(); draw(t); t.transform(self.M); me = bpy.data.meshes.new("t"); t.to_mesh(me); t.free()
        self.bm.setdefault(m.name, (m, bmesh.new()))[1].from_mesh(me); bpy.data.meshes.remove(me)

    def box(self, m, size, c, bevel=0): self.add(m, lambda b: bm_box(b, size, c, bevel, 1))

    def poly(self, m, pts, d0, d1, plane="xz"): self.add(m, lambda b: bm_prism(b, pts, d0, d1, plane=plane))

    def window(self, x0, x1, z0, z1, nx=2, nz=1, glass=None, metal=None, sill=None, y=.10, b=.06):
        g, m = glass or blue(), metal or dark(); w, h, cx, cz = x1 - x0, z1 - z0, (x0 + x1) / 2, (z0 + z1) / 2
        self.box(g, (w, .02, h), (cx, y + .04, cz))
        for s in (-1, 1): self.box(m, (b, .06, h), (cx + s * (w - b) / 2, y + .01, cz)); self.box(m, (w - 2 * b, .06, b), (cx, y + .01, cz + s * (h - b) / 2))
        for i in range(1, nx): self.box(m, (b * .8, .05, h - 2 * b), (x0 + w * i / nx, y + .01, cz))
        for i in range(1, nz): self.box(m, (w - 2 * b, .045, b * .8), (cx, y + .01, z0 + h * i / nz))
        if sill: self.box(sill, (w + .16, .20, .07), (cx, .02, z0 - .035))

    def lite(self, x0, x1, z0, z1, nx=2, glass=None, metal=None, sill=None):
        """A window laid on the face, for houses that are only seen from far away. No opening is cut."""
        g, m = glass or blue(), metal or dark(); w = x1 - x0; self.box(m, (w, .08, z1 - z0), ((x0 + x1) / 2, -.02, (z0 + z1) / 2)); p = (w - .07 * (nx + 1)) / nx
        for i in range(nx): self.box(g, (p, .02, z1 - z0 - .14), (x0 + .07 + p / 2 + i * (p + .07), -.062, (z0 + z1) / 2))
        if sill: self.box(sill, (w + .2, .16, .09), ((x0 + x1) / 2, -.07, z0 - .045))

    def shell(self, h, m, up=.8, cap=None):
        """The whole body as one plain box with a low wall round the roof, for houses that are only seen from far away."""
        self.side("front"); self.box(m, (self.w, self.d, h), (0, self.d / 2, h / 2))
        for x, y, a, b in ((0, .1, self.w, .2), (0, self.d - .1, self.w, .2), (.1 - self.w / 2, self.d / 2, .2, self.d - .4), (self.w / 2 - .1, self.d / 2, .2, self.d - .4)):
            self.box(m, (a, b, up), (x, y, h + up / 2)); cap and self.box(cap, (a + (.12 if a > b else -.0), b + .12, .10), (x, y, h + up + .05))

    def roof(self, z, m, up=.9, cap=None):
        """A flat roof with a low wall round it."""
        M = self.M; self.side("front"); self.box(m, (self.w - .02, self.d - .02, .2), (0, self.d / 2, z - .1))
        for s in ("front", "right", "back", "left"):
            self.side(s); inset = T if s in ("left", "right") else 0
            if cap: self.box(cap, (self.len - 2 * inset + (.10 if not inset else -.10), T + .10, .08), (0, T / 2, z + up + .04))
        self.M = M

    def done(self):
        for k, (m, b) in self.bm.items(): from_bm(k, b, self.root, m, smooth=0, uv=1.2)


def wheel(name, x, y, r, w, root, rim, rubber, n=28):
    """A plain vehicle wheel. x is the outer face of the tyre, on the left side when it is above 0."""
    s = 1 if x > 0 else -1; o = lathe(f"tyre_{name}", [(r * .62, -w), (r * .93, -w), (r, -w * .86), (r, -w * .14), (r * .93, 0), (r * .64, 0), (r * .60, -.03)], root, rubber, n, loc=(x, y, r), axis="z"); q = lathe(f"rim_{name}", [(0, .015), (r * .16, .015), (r * .20, -.02), (r * .50, -.055), (r * .60, -.03), (r * .63, -.004), (r * .63, -.06), (0, -.08)], root, rim, n, loc=(x, y, r), axis="z")
    for i in (o, q): i.rotation_euler = (0, math.radians(90 * s), 0)
    b = bmesh.new()
    for i in range(8): bm_cyl(b, .018 * r / .5, -.035, -.012, 6, c=(r * .33 * math.cos(i * math.pi / 4), r * .33 * math.sin(i * math.pi / 4), 0))
    from_bm(f"nuts_{name}", b, root, rim, loc=(x, y, r)).rotation_euler = (0, math.radians(90 * s), 0)
